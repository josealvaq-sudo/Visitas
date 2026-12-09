#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pipeline Preventa — Servidor Multi-PC LAN + Management (v2.1)
Backend autocontenido con librería estándar de Python + SQLite (modo WAL).
Compatible con Python 3.7 o superior.
"""

import argparse
import hashlib
import hmac
import json
import secrets
import socket
import sqlite3
import sys
import threading
import traceback
import webbrowser
from datetime import datetime, timedelta, timezone
from http import cookies
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Dict, List, Optional
from urllib.parse import parse_qs, urlparse

APP_VERSION = "v2.1"
DEFAULT_PORT = 8080
SESSION_DAYS = 7
PBKDF2_ITERATIONS = 120_000

DB_LOCK = threading.Lock()
DB_PATH = Path(__file__).resolve().parent / "pipeline.db"

VALID_STAGES = {
    "carpeta", "bom", "req_crear", "cotizando",
    "req_act", "docs_oferta", "rev_jefe", "enviada"
}
VALID_PRIORITIES = {"alta", "media", "baja"}
VALID_TYPES = {"proyecto", "entrenamiento"}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        PBKDF2_ITERATIONS,
    )
    return f"{salt}${dk.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, hex_dk = stored_hash.split("$", 1)
        dk = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            PBKDF2_ITERATIONS,
        )
        return hmac.compare_digest(dk.hex(), hex_dk)
    except Exception:
        return False


def get_db() -> sqlite3.Connection:
    conn = sqlite3.connect(str(DB_PATH), timeout=20, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    with DB_LOCK:
        conn = get_db()
        try:
            conn.execute("PRAGMA journal_mode = WAL;")
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE COLLATE NOCASE,
                    display_name TEXT NOT NULL,
                    team TEXT NOT NULL DEFAULT '',
                    role TEXT NOT NULL CHECK(role IN ('admin', 'user')) DEFAULT 'user',
                    password_hash TEXT NOT NULL,
                    active INTEGER NOT NULL DEFAULT 1,
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS sessions (
                    token TEXT PRIMARY KEY,
                    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                    created_at TEXT NOT NULL,
                    expires_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS projects (
                    id TEXT PRIMARY KEY,
                    owner_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                    type TEXT NOT NULL DEFAULT 'proyecto',
                    title TEXT NOT NULL,
                    client TEXT NOT NULL DEFAULT '',
                    stage TEXT NOT NULL DEFAULT 'carpeta',
                    install_type TEXT NOT NULL DEFAULT 'definir',
                    subsystems_json TEXT NOT NULL DEFAULT '{}',
                    due_date TEXT NOT NULL DEFAULT '',
                    priority TEXT NOT NULL DEFAULT 'media',
                    blocked INTEGER NOT NULL DEFAULT 0,
                    blocker_reason TEXT NOT NULL DEFAULT '',
                    logs_json TEXT NOT NULL DEFAULT '[]',
                    updated_at TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );

                CREATE INDEX IF NOT EXISTS idx_projects_owner ON projects(owner_id);
                CREATE INDEX IF NOT EXISTS idx_projects_stage ON projects(stage);
                """
            )

            admin_exists = conn.execute(
                "SELECT id FROM users WHERE role = 'admin' LIMIT 1"
            ).fetchone()
            if not admin_exists:
                conn.execute(
                    """
                    INSERT INTO users (username, display_name, team, role, password_hash, active, created_at)
                    VALUES (?, ?, ?, 'admin', ?, 1, ?)
                    """,
                    ("admin", "Administrador / Jefatura", "Management", hash_password("admin123"), utc_now_iso()),
                )

            conn.commit()
        finally:
            conn.close()


def row_to_user_dict(row: sqlite3.Row) -> Dict:
    return {
        "id": row["id"],
        "username": row["username"],
        "display_name": row["display_name"],
        "team": row["team"],
        "role": row["role"],
        "active": bool(row["active"]),
        "created_at": row["created_at"],
    }


def row_to_project_dict(row: sqlite3.Row) -> Dict:
    try:
        subsystems = json.loads(row["subsystems_json"] or "{}")
        if not isinstance(subsystems, dict):
            subsystems = {}
    except Exception:
        subsystems = {}

    try:
        logs = json.loads(row["logs_json"] or "[]")
        if not isinstance(logs, list):
            logs = []
    except Exception:
        logs = []

    keys = row.keys()
    return {
        "id": row["id"],
        "owner_id": row["owner_id"],
        "owner_name": row["owner_name"] if "owner_name" in keys else "",
        "owner_username": row["owner_username"] if "owner_username" in keys else "",
        "owner_team": row["owner_team"] if "owner_team" in keys else "",
        "type": row["type"] if row["type"] in VALID_TYPES else "proyecto",
        "title": row["title"],
        "client": row["client"],
        "stage": row["stage"] if row["stage"] in VALID_STAGES else "carpeta",
        "installType": row["install_type"],
        "subsystems": subsystems,
        "dueDate": row["due_date"],
        "priority": row["priority"] if row["priority"] in VALID_PRIORITIES else "media",
        "blocked": bool(row["blocked"]),
        "blockerReason": row["blocker_reason"],
        "logs": logs,
        "updatedAt": row["updated_at"],
        "createdAt": row["created_at"],
    }


def get_lan_ips() -> List[str]:
    ips = set()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(0.5)
        s.connect(("8.8.8.8", 80))
        ips.add(s.getsockname()[0])
        s.close()
    except Exception:
        pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if not ip.startswith("127."):
                ips.add(ip)
    except Exception:
        pass
    return sorted(ips)


HTML_APP = r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Pipeline Preventa — Kanban Multi-PC v2.1</title>
  <link id="dynamic-favicon" rel="icon" type="image/png" href="">
  <style>
    :root {
      --bg: #f1f5f9;
      --surface: #ffffff;
      --surface-alt: #f8fafc;
      --header-bg: #0f172a;
      --primary: #2563eb;
      --primary-hover: #1d4ed8;
      --primary-soft: #eff6ff;
      --training: #7c3aed;
      --training-hover: #6d28d9;
      --training-soft: #f5f3ff;
      --training-border: #c4b5fd;
      --text: #0f172a;
      --text-muted: #64748b;
      --border: #e2e8f0;
      --danger: #dc2626;
      --danger-soft: #fef2f2;
      --danger-border: #fecaca;
      --warn: #d97706;
      --warn-soft: #fffbeb;
      --warn-border: #fde68a;
      --success: #059669;
      --success-soft: #ecfdf5;
      --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.07);
      --shadow-md: 0 6px 16px -2px rgba(15, 23, 42, 0.14);
      --radius: 9px;
    }

    * { box-sizing: border-box; }

    html, body {
      margin: 0;
      padding: 0;
      min-height: 100%;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, Helvetica, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      overflow-x: auto;
      overflow-y: auto;
    }

    .hidden { display: none !important; }

    /* Pantalla de Login */
    .login-shell {
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px;
      background: linear-gradient(135deg, #0f172a 0%, #1e293b 55%, #1d4ed8 100%);
    }

    .login-card {
      width: 100%;
      max-width: 400px;
      background: #ffffff;
      border-radius: 14px;
      padding: 26px;
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.45);
    }

    .login-brand {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-bottom: 14px;
    }

    .login-brand h1 {
      margin: 0;
      font-size: 1.15rem;
    }

    .login-sub {
      font-size: 0.83rem;
      color: var(--text-muted);
      margin: 0 0 18px;
      line-height: 1.4;
    }

    .login-error {
      background: var(--danger-soft);
      border: 1px solid var(--danger-border);
      color: var(--danger);
      border-radius: 7px;
      padding: 8px 10px;
      font-size: 0.8rem;
      font-weight: 600;
      margin-bottom: 12px;
      display: none;
    }

    .login-hint {
      margin-top: 14px;
      padding-top: 12px;
      border-top: 1px solid var(--border);
      font-size: 0.75rem;
      color: var(--text-muted);
      line-height: 1.45;
    }

    /* Shell Principal */
    .app-shell {
      display: flex;
      flex-direction: column;
      min-height: 100vh;
      width: 100%;
    }

    .topbar {
      background: var(--header-bg);
      color: #ffffff;
      padding: 8px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      position: sticky;
      top: 0;
      z-index: 20;
      flex-wrap: wrap;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 9px;
    }

    .brand-logo {
      width: 30px;
      height: 30px;
      border-radius: 7px;
      background: linear-gradient(135deg, #3b82f6, #1d4ed8);
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 800;
      font-size: 0.9rem;
      color: #ffffff;
    }

    .brand h1 {
      margin: 0;
      font-size: 0.96rem;
      font-weight: 700;
    }

    .version-badge {
      font-size: 0.68rem;
      font-weight: 700;
      padding: 2px 6px;
      border-radius: 5px;
      background: rgba(255, 255, 255, 0.12);
      color: #cbd5e1;
      border: 1px solid rgba(255, 255, 255, 0.14);
    }

    .nav-tabs {
      display: flex;
      align-items: center;
      gap: 4px;
      background: rgba(255, 255, 255, 0.08);
      padding: 3px;
      border-radius: 8px;
    }

    .nav-tab {
      border: none;
      background: transparent;
      color: #cbd5e1;
      font-family: inherit;
      font-size: 0.76rem;
      font-weight: 700;
      padding: 5px 10px;
      border-radius: 6px;
      cursor: pointer;
      transition: all 0.12s;
    }

    .nav-tab:hover { color: #ffffff; background: rgba(255, 255, 255, 0.08); }
    .nav-tab.active { background: #2563eb; color: #ffffff; }

    .kpi-strip {
      display: flex;
      align-items: center;
      gap: 7px;
      flex-wrap: wrap;
    }

    .kpi-pill {
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.1);
      padding: 4px 9px;
      border-radius: 7px;
      font-size: 0.74rem;
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .kpi-pill.danger { border-color: rgba(248, 113, 113, 0.45); background: rgba(220, 38, 38, 0.22); color: #fecaca; }
    .kpi-pill.warn { border-color: rgba(251, 191, 36, 0.4); background: rgba(217, 119, 6, 0.2); color: #fde68a; }
    .kpi-pill.training { border-color: rgba(167, 139, 250, 0.48); background: rgba(124, 58, 237, 0.28); color: #ddd6fe; }

    .top-actions {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }

    .user-chip {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(255, 255, 255, 0.16);
      padding: 4px 9px;
      border-radius: 7px;
      font-size: 0.76rem;
      font-weight: 600;
      color: #e2e8f0;
    }

    .role-tag {
      font-size: 0.64rem;
      font-weight: 700;
      text-transform: uppercase;
      padding: 1px 5px;
      border-radius: 4px;
      background: rgba(59, 130, 246, 0.35);
      color: #bfdbfe;
    }

    .role-tag.admin {
      background: rgba(245, 158, 11, 0.3);
      color: #fde68a;
    }

    /* Barra de herramientas y filtros */
    .toolbar {
      background: var(--surface);
      padding: 7px 16px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
    }

    .toolbar-group {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }

    .search-box {
      position: relative;
      width: 210px;
    }

    .search-box input {
      width: 100%;
      padding: 5px 10px 5px 28px;
      border: 1px solid var(--border);
      border-radius: 7px;
      font-size: 0.8rem;
      background: var(--surface-alt);
      color: var(--text);
    }

    .search-box input:focus {
      outline: none;
      border-color: var(--primary);
      background: #ffffff;
    }

    .search-box svg {
      position: absolute;
      left: 8px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-muted);
    }

    .owner-filter-select {
      width: auto !important;
      padding: 4px 8px !important;
      font-size: 0.76rem !important;
      font-weight: 600;
      border-radius: 7px;
      background: var(--surface-alt);
    }

    .filter-chip {
      padding: 4px 9px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--text-muted);
      font-size: 0.75rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.12s;
    }

    .filter-chip:hover { background: var(--surface-alt); color: var(--text); }
    .filter-chip.active { background: var(--primary-soft); border-color: #93c5fd; color: var(--primary); }
    .filter-chip.active-danger { background: var(--danger-soft); border-color: var(--danger-border); color: var(--danger); }
    .filter-chip.active-warn { background: var(--warn-soft); border-color: var(--warn-border); color: var(--warn); }
    .filter-chip.active-training { background: var(--training-soft); border-color: var(--training-border); color: var(--training-hover); }

    .divider-v {
      width: 1px;
      height: 18px;
      background: var(--border);
      margin: 0 2px;
    }

    /* Botones */
    .btn {
      padding: 6px 11px;
      border-radius: 7px;
      border: 1px solid transparent;
      font-family: inherit;
      font-size: 0.79rem;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      transition: all 0.12s;
      white-space: nowrap;
    }

    .btn-sm { padding: 4px 8px; font-size: 0.73rem; }
    .btn-primary { background: var(--primary); color: #ffffff; }
    .btn-primary:hover { background: var(--primary-hover); }

    .btn-training { background: var(--training); color: #ffffff; }
    .btn-training:hover { background: var(--training-hover); }

    .btn-success { background: var(--success); color: #ffffff; }
    .btn-success:hover { background: #047857; }

    .btn-dark-ghost {
      background: rgba(255, 255, 255, 0.1);
      color: #ffffff;
      border-color: rgba(255, 255, 255, 0.15);
    }
    .btn-dark-ghost:hover { background: rgba(255, 255, 255, 0.18); }

    .btn-outline {
      background: #ffffff;
      color: var(--text);
      border-color: var(--border);
    }
    .btn-outline:hover { background: var(--surface-alt); }

    .btn-danger {
      background: var(--danger-soft);
      color: var(--danger);
      border-color: var(--danger-border);
    }
    .btn-danger:hover { background: #fee2e2; }

    /* Tablero Kanban */
    .board-wrapper {
      flex: 1;
      padding: 12px;
      overflow-x: auto;
      overflow-y: visible;
    }

    .board {
      display: grid;
      grid-template-columns: repeat(8, minmax(185px, 1fr));
      gap: 9px;
      width: 100%;
      align-items: start;
    }

    .board.hide-sent {
      grid-template-columns: repeat(7, minmax(185px, 1fr));
    }

    .column {
      min-width: 185px;
      background: #e2e8f0;
      border-radius: var(--radius);
      display: flex;
      flex-direction: column;
      min-height: calc(100vh - 130px);
      border: 1px solid #cbd5e1;
      transition: background 0.12s, border-color 0.12s;
    }

    .column.drag-over {
      background: #dbeafe;
      border: 2px dashed var(--primary);
    }

    .col-header {
      padding: 8px 9px;
      background: var(--surface);
      border-bottom: 1px solid var(--border);
      border-radius: var(--radius) var(--radius) 0 0;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 4px;
    }

    .col-title-wrap {
      display: flex;
      align-items: center;
      gap: 5px;
      min-width: 0;
    }

    .col-step {
      width: 18px;
      height: 18px;
      border-radius: 5px;
      background: var(--header-bg);
      color: #ffffff;
      font-size: 0.68rem;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .col-header.done-col .col-step { background: var(--success); }

    .col-title {
      font-size: 0.76rem;
      font-weight: 700;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .col-count {
      background: var(--bg);
      color: var(--text-muted);
      font-size: 0.68rem;
      font-weight: 700;
      padding: 1px 6px;
      border-radius: 999px;
      flex-shrink: 0;
    }

    .col-body {
      padding: 7px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    /* Tarjeta Limpia y Directa */
    .project-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-left: 4px solid var(--primary);
      border-radius: 8px;
      padding: 8px 9px;
      box-shadow: var(--shadow-sm);
      cursor: grab;
      transition: transform 0.1s, box-shadow 0.1s;
      user-select: none;
    }

    .project-card:hover {
      box-shadow: var(--shadow-md);
      transform: translateY(-1px);
    }

    .project-card.dragging {
      opacity: 0.45;
      cursor: grabbing;
    }

    .project-card.prio-alta  { border-left-color: #dc2626; }
    .project-card.prio-media { border-left-color: #f59e0b; }
    .project-card.prio-baja  { border-left-color: #64748b; }

    .project-card.is-blocked {
      background: #fffafa;
      border-color: var(--danger-border);
    }

    .project-card.is-training {
      background: var(--training-soft);
      border-color: var(--training-border);
      border-left-color: var(--training);
    }

    .project-card.is-training.is-blocked {
      background: linear-gradient(180deg, #f5f3ff 0%, #fff1f2 100%);
      border-color: var(--danger-border);
      border-left-color: var(--training);
    }

    .project-card.is-training .subsys-row {
      background: #ede9fe;
      border-color: #ddd6fe;
    }

    .project-card.is-training .last-log-mini {
      background: #ede9fe;
      border-left-color: var(--training);
    }

    .project-card.is-training .card-footer {
      border-top-color: #ddd6fe;
    }

    .card-badges-row {
      display: flex;
      align-items: center;
      gap: 4px;
      flex-wrap: wrap;
      margin-bottom: 4px;
    }

    .training-badge {
      display: inline-flex;
      align-items: center;
      gap: 3px;
      font-size: 0.61rem;
      font-weight: 700;
      padding: 1px 6px;
      border-radius: 4px;
      background: #ede9fe;
      color: var(--training-hover);
      border: 1px solid var(--training-border);
    }

    .owner-badge {
      display: inline-flex;
      align-items: center;
      gap: 3px;
      font-size: 0.61rem;
      font-weight: 700;
      padding: 1px 6px;
      border-radius: 4px;
      background: #e0f2fe;
      color: #0369a1;
      border: 1px solid #bae6fd;
      max-width: 100%;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }

    .card-top-meta {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 4px;
      margin-bottom: 3px;
    }

    .card-client {
      font-size: 0.65rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.02em;
      color: var(--text-muted);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .prio-pill {
      font-size: 0.62rem;
      font-weight: 700;
      padding: 1px 5px;
      border-radius: 4px;
      cursor: pointer;
      white-space: nowrap;
      flex-shrink: 0;
    }
    .prio-pill-alta  { background: #fee2e2; color: #b91c1c; }
    .prio-pill-media { background: #fef3c7; color: #b45309; }
    .prio-pill-baja  { background: #f1f5f9; color: #475569; }

    .card-title {
      font-size: 0.8rem;
      font-weight: 700;
      line-height: 1.25;
      margin: 0 0 6px;
      color: var(--text);
    }

    .subsys-list {
      display: flex;
      flex-direction: column;
      gap: 3px;
      margin-bottom: 6px;
    }

    .subsys-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 0.65rem;
      padding: 2px 5px;
      border-radius: 4px;
      background: var(--surface-alt);
      border: 1px solid #f1f5f9;
    }

    .subsys-name { font-weight: 700; }
    .t-Audio     { color: #7e22ce; }
    .t-BMS       { color: #15803d; }
    .t-CCTV      { color: #1d4ed8; }
    .t-Acceso    { color: #b45309; }
    .t-Incendios { color: #b91c1c; }
    .t-Redes     { color: #0f766e; }

    .subsys-status {
      font-weight: 700;
      font-size: 0.6rem;
      padding: 0 4px;
      border-radius: 3px;
    }
    .st-BOM      { background: #e2e8f0; color: #334155; }
    .st-Cotizando{ background: #fef3c7; color: #b45309; }
    .st-REQ      { background: #dbeafe; color: #1d4ed8; }
    .st-Listo    { background: #dcfce7; color: #15803d; }

    .blocker-mini {
      background: var(--danger-soft);
      border: 1px solid var(--danger-border);
      color: #991b1b;
      border-radius: 4px;
      padding: 3px 5px;
      font-size: 0.65rem;
      font-weight: 700;
      margin-bottom: 5px;
      line-height: 1.25;
    }

    .last-log-mini {
      font-size: 0.66rem;
      color: #334155;
      background: #f8fafc;
      border-left: 2px solid #94a3b8;
      padding: 3px 5px;
      margin-bottom: 6px;
      line-height: 1.25;
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }

    .last-log-date {
      font-weight: 700;
      color: var(--primary);
    }

    .project-card.is-training .last-log-date {
      color: var(--training-hover);
    }

    .card-footer {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 4px;
      padding-top: 5px;
      border-top: 1px solid #f1f5f9;
    }

    .due-badge {
      font-size: 0.65rem;
      font-weight: 700;
      color: var(--text-muted);
    }
    .due-badge.soon { color: #b45309; }
    .due-badge.over { color: var(--danger); }

    .install-mini {
      font-size: 0.62rem;
      font-weight: 600;
      color: #475569;
    }

    .quick-arrows {
      display: flex;
      gap: 2px;
      flex-shrink: 0;
    }

    .arrow-btn {
      width: 20px;
      height: 19px;
      border: 1px solid var(--border);
      background: var(--surface-alt);
      border-radius: 4px;
      font-size: 0.7rem;
      cursor: pointer;
      color: var(--text);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 0;
    }

    .arrow-btn:hover:not(:disabled) {
      background: var(--primary);
      color: #ffffff;
      border-color: var(--primary);
    }
    .arrow-btn:disabled { opacity: 0.3; cursor: not-allowed; }

    /* Vista Management */
    .mgmt-wrapper {
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      max-width: 1500px;
      width: 100%;
      margin: 0 auto;
    }

    .mgmt-section {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px 16px;
      box-shadow: var(--shadow-sm);
    }

    .mgmt-section-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 12px;
      flex-wrap: wrap;
    }

    .mgmt-section-head h2 {
      margin: 0;
      font-size: 0.96rem;
    }

    .team-cards-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
      gap: 10px;
    }

    .member-card {
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 11px 12px;
      background: var(--surface-alt);
      cursor: pointer;
      transition: all 0.12s;
    }

    .member-card:hover {
      border-color: #93c5fd;
      background: #ffffff;
      box-shadow: var(--shadow-sm);
    }

    .member-card-top {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 8px;
      margin-bottom: 8px;
    }

    .member-name { font-weight: 700; font-size: 0.88rem; }
    .member-meta { font-size: 0.72rem; color: var(--text-muted); }

    .member-stats {
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
      font-size: 0.71rem;
      font-weight: 700;
    }

    .m-stat {
      padding: 2px 6px;
      border-radius: 5px;
      background: #ffffff;
      border: 1px solid var(--border);
    }
    .m-stat.danger { background: var(--danger-soft); border-color: var(--danger-border); color: var(--danger); }
    .m-stat.warn { background: var(--warn-soft); border-color: var(--warn-border); color: var(--warn); }
    .m-stat.train { background: var(--training-soft); border-color: var(--training-border); color: var(--training-hover); }

    .mgmt-table-wrap {
      overflow-x: auto;
    }

    .mgmt-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.79rem;
    }

    .mgmt-table th, .mgmt-table td {
      text-align: left;
      padding: 8px 9px;
      border-bottom: 1px solid var(--border);
      vertical-align: top;
    }

    .mgmt-table th {
      background: var(--surface-alt);
      font-size: 0.73rem;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.02em;
    }

    .mgmt-table tr:hover td {
      background: #f8fafc;
    }

    .mgmt-table tr.row-training td:first-child {
      border-left: 3px solid var(--training);
    }

    /* Modales */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.55);
      backdrop-filter: blur(2px);
      z-index: 100;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
      overflow-y: auto;
    }

    .modal-backdrop.open { display: flex; }

    .modal-dialog {
      background: var(--surface);
      width: 100%;
      max-width: 780px;
      max-height: 92vh;
      border-radius: 14px;
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.35);
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }

    .modal-header {
      padding: 12px 18px;
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: var(--surface-alt);
      flex-shrink: 0;
    }

    .modal-header h2 { margin: 0; font-size: 1rem; }

    .modal-body {
      padding: 16px 18px;
      overflow-y: auto;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 18px;
    }

    .modal-body.single-col { grid-template-columns: 1fr; }

    .modal-footer {
      padding: 11px 18px;
      border-top: 1px solid var(--border);
      background: var(--surface-alt);
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      flex-shrink: 0;
    }

    .modal-footer-left {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }

    .form-group { margin-bottom: 11px; }
    .form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }

    label {
      display: block;
      font-size: 0.76rem;
      font-weight: 700;
      color: var(--text);
      margin-bottom: 4px;
    }

    input[type="text"], input[type="password"], input[type="date"], input[type="url"], select {
      width: 100%;
      padding: 7px 9px;
      border: 1px solid var(--border);
      border-radius: 7px;
      font-family: inherit;
      font-size: 0.83rem;
      color: var(--text);
      background: #ffffff;
    }

    input:focus, select:focus {
      outline: none;
      border-color: var(--primary);
    }

    .type-selector {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
    }

    .type-option {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      padding: 6px;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: var(--surface-alt);
      font-size: 0.78rem;
      font-weight: 700;
      cursor: pointer;
      margin: 0;
    }

    .type-option input { display: none; }
    .type-option:has(input[value="proyecto"]:checked) {
      background: var(--primary-soft);
      border-color: #93c5fd;
      color: var(--primary);
    }
    .type-option:has(input[value="entrenamiento"]:checked) {
      background: var(--training-soft);
      border-color: var(--training-border);
      color: var(--training-hover);
    }

    .prio-selector {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 6px;
    }

    .prio-option {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 4px;
      padding: 6px;
      border: 1px solid var(--border);
      border-radius: 7px;
      background: var(--surface-alt);
      font-size: 0.78rem;
      font-weight: 700;
      cursor: pointer;
      margin: 0;
    }

    .prio-option input { display: none; }
    .prio-option:has(input[value="alta"]:checked)  { background: #fee2e2; border-color: #fca5a5; color: #b91c1c; }
    .prio-option:has(input[value="media"]:checked) { background: #fef3c7; border-color: #fcd34d; color: #b45309; }
    .prio-option:has(input[value="baja"]:checked)  { background: #e2e8f0; border-color: #94a3b8; color: #334155; }

    .subsys-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
      background: var(--surface-alt);
      padding: 8px;
      border-radius: 8px;
      border: 1px solid var(--border);
    }

    .subsys-edit-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      background: #ffffff;
      padding: 4px 7px;
      border-radius: 6px;
      border: 1px solid var(--border);
      font-size: 0.78rem;
    }

    .subsys-edit-item label {
      margin: 0;
      display: flex;
      align-items: center;
      gap: 5px;
      cursor: pointer;
    }

    .subsys-edit-item select {
      width: auto;
      padding: 2px 5px;
      font-size: 0.73rem;
      font-weight: 600;
    }

    .alert-box {
      background: var(--surface-alt);
      border: 1px solid var(--border);
      border-radius: 9px;
      padding: 10px;
      margin-bottom: 11px;
    }

    .alert-box.danger-active {
      background: var(--danger-soft);
      border-color: var(--danger-border);
    }

    .switch-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      cursor: pointer;
      font-weight: 700;
      font-size: 0.8rem;
      margin: 0;
    }

    .switch-row input { width: 15px; height: 15px; cursor: pointer; }

    .log-feed {
      border: 1px solid var(--border);
      border-radius: 8px;
      background: var(--surface-alt);
      max-height: 230px;
      overflow-y: auto;
      padding: 6px;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .log-entry {
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 6px;
      padding: 6px 8px;
      font-size: 0.79rem;
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 8px;
    }

    .log-entry-date {
      font-weight: 700;
      color: var(--primary);
      font-size: 0.72rem;
      white-space: nowrap;
    }

    .log-entry-text {
      flex: 1;
      line-height: 1.32;
    }

    .add-inline-row {
      display: flex;
      gap: 6px;
      margin-bottom: 6px;
    }

    .del-mini {
      background: none;
      border: none;
      color: var(--danger);
      cursor: pointer;
      font-size: 0.75rem;
      padding: 0 3px;
    }

    .backup-section-title {
      font-size: 0.78rem;
      font-weight: 700;
      color: var(--text-muted);
      margin: 6px 0 0;
    }

    .toast {
      position: fixed;
      bottom: 16px;
      right: 18px;
      background: #0f172a;
      color: #ffffff;
      padding: 9px 14px;
      border-radius: 8px;
      font-size: 0.82rem;
      font-weight: 600;
      box-shadow: var(--shadow-md);
      opacity: 0;
      transform: translateY(12px);
      pointer-events: none;
      transition: all 0.2s;
      z-index: 200;
    }
    .toast.show { opacity: 1; transform: translateY(0); }

    @media (max-width: 780px) {
      .modal-body { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <!-- Vista Login -->
  <div id="login-view" class="login-shell hidden">
    <div class="login-card">
      <div class="login-brand">
        <div class="brand-logo">PP</div>
        <div>
          <h1>Pipeline Preventa</h1>
          <span style="font-size:0.74rem; color:var(--text-muted); font-weight:700;">Red Local Multi-PC • v2.1</span>
        </div>
      </div>
      <p class="login-sub">Ingresa con tu usuario asignado. Cada usuario visualiza únicamente sus proyectos y entrenamientos; Management tiene acceso global.</p>

      <div id="login-error" class="login-error"></div>

      <form onsubmit="handleLogin(event)">
        <div class="form-group">
          <label for="login-username">Usuario</label>
          <input id="login-username" type="text" required autocomplete="username" placeholder="Ej. admin o tu usuario">
        </div>
        <div class="form-group">
          <label for="login-password">Contraseña</label>
          <input id="login-password" type="password" required autocomplete="current-password" placeholder="••••••••">
        </div>
        <button type="submit" class="btn btn-primary" style="width:100%; justify-content:center; padding:9px;">
          🔐 Iniciar Sesión
        </button>
      </form>

      <div class="login-hint">
        <strong>Primer acceso:</strong> Usuario <code>admin</code> / Contraseña <code>admin123</code>.<br>
        Se recomienda cambiar la contraseña tras iniciar sesión y crear cuentas individuales en <em>👥 Usuarios</em>.
      </div>
    </div>
  </div>

  <!-- Vista Principal -->
  <div id="app-view" class="app-shell hidden">
    <header class="topbar">
      <div class="brand">
        <div class="brand-logo">PP</div>
        <h1>Pipeline Preventa</h1>
        <span class="version-badge">v2.1</span>

        <div class="nav-tabs hidden" id="admin-nav-tabs">
          <button class="nav-tab active" id="tab-board" onclick="switchView('board')">📋 Tablero</button>
          <button class="nav-tab" id="tab-mgmt" onclick="switchView('management')">👔 Management</button>
          <button class="nav-tab" id="tab-users" onclick="openUsersModal()">👥 Usuarios</button>
        </div>
      </div>

      <div class="kpi-strip" id="kpi-strip"></div>

      <div class="top-actions">
        <span class="user-chip" id="user-chip"></span>
        <button class="btn btn-dark-ghost" title="Cambiar mi contraseña" onclick="openPasswordModal()">🔑</button>
        <button class="btn btn-dark-ghost" title="Actualizar datos del servidor" onclick="refreshAll(false)">🔄</button>
        <button class="btn btn-dark-ghost" title="Copiar resumen ejecutivo" onclick="copyStatusSummary()">📤 Resumen</button>
        <button class="btn btn-dark-ghost" onclick="exportCSV()">📊 Excel</button>
        <button class="btn btn-dark-ghost" onclick="openBackupModal()">💾 Respaldo</button>
        <button class="btn btn-training" onclick="openProjectModal(null, 'entrenamiento')">🎓 + Entrenamiento</button>
        <button class="btn btn-primary" onclick="openProjectModal()">+ Nuevo Proyecto</button>
        <button class="btn btn-dark-ghost" title="Cerrar sesión" onclick="handleLogout()">🚪 Salir</button>
      </div>
    </header>

    <!-- Barra de Filtros -->
    <div class="toolbar">
      <div class="toolbar-group">
        <div class="search-box">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
            <circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>
          </svg>
          <input type="text" id="search-input" placeholder="Buscar proyecto, cliente o nota..." oninput="state.search = this.value; renderActiveView();">
        </div>

        <select id="owner-filter-select" class="owner-filter-select hidden" onchange="state.ownerFilter = this.value; renderActiveView();"></select>

        <button class="filter-chip active" id="flt-all" onclick="setFilter('all')">Todos</button>
        <button class="filter-chip" id="flt-alta" onclick="setFilter('alta')">🔥 Alta Prioridad</button>
        <button class="filter-chip" id="flt-due" onclick="setFilter('due')">⏰ Vencen ≤3d</button>
        <button class="filter-chip" id="flt-blocked" onclick="setFilter('blocked')">⛔ Detenidos</button>
        <button class="filter-chip" id="flt-training" onclick="setFilter('training')">🎓 Entrenamientos</button>

        <div class="divider-v"></div>

        <button class="filter-chip" id="tech-flt-Audio" onclick="toggleTechFilter('Audio')">Audio</button>
        <button class="filter-chip" id="tech-flt-BMS" onclick="toggleTechFilter('BMS')">BMS</button>
        <button class="filter-chip" id="tech-flt-CCTV" onclick="toggleTechFilter('CCTV')">CCTV</button>
        <button class="filter-chip" id="tech-flt-Acceso" onclick="toggleTechFilter('Acceso')">Acceso</button>
        <button class="filter-chip" id="tech-flt-Incendios" onclick="toggleTechFilter('Incendios')">Incendios</button>
        <button class="filter-chip" id="tech-flt-Redes" onclick="toggleTechFilter('Redes')">Redes</button>
      </div>

      <div class="toolbar-group">
        <button class="filter-chip" id="toggle-sent-btn" onclick="toggleHideSent()">👁️ Ocultar Enviadas</button>
      </div>
    </div>

    <!-- Tablero Kanban -->
    <div class="board-wrapper" id="board-wrapper">
      <div class="board" id="kanban-board"></div>
    </div>

    <!-- Panel Management (solo Admin) -->
    <div class="mgmt-wrapper hidden" id="management-wrapper"></div>
  </div>

  <!-- Modal Dinámico -->
  <div class="modal-backdrop" id="modal-backdrop" onclick="if(event.target===this) closeModal()">
    <div class="modal-dialog" id="modal-dialog"></div>
  </div>

  <div class="toast" id="toast"></div>

  <script>
    const APP_VERSION = 'v2.1';
    const STORAGE_HIDE_SENT_KEY = 'pipeline_preventa_hide_sent_v1';

    const TECHNOLOGIES = ['Audio', 'BMS', 'CCTV', 'Acceso', 'Incendios', 'Redes'];
    const SUBSYS_STATES = ['BOM', 'Cotizando', 'REQ', 'Listo'];

    const PRIORITY_META = {
      alta:  { label: '🔥 Alta',  cls: 'prio-pill-alta',  rank: 3 },
      media: { label: '🟡 Media', cls: 'prio-pill-media', rank: 2 },
      baja:  { label: '⚪ Baja',  cls: 'prio-pill-baja',  rank: 1 }
    };

    const INSTALL_LABELS = {
      nosotros: '🛠️ Instalamos',
      tercero:  '🤝 Tercero instala',
      no:       '📦 Solo equipo',
      definir:  '❓ Definir inst.'
    };

    const STAGES = [
      { id: 'carpeta',      step: 1, title: 'Carpeta/Docs',   hint: 'Recepción, carpeta y revisión técnica' },
      { id: 'bom',          step: 2, title: 'Diseño y BOM',   hint: 'Levantamiento y lista de materiales' },
      { id: 'req_crear',    step: 3, title: 'Generar REQ',    hint: 'Creación de requisición interna' },
      { id: 'cotizando',    step: 4, title: 'Cotizando',      hint: 'Esperando precios de marcas/proveedores' },
      { id: 'req_act',      step: 5, title: 'Actualiz. REQ',  hint: 'Cargar precios y tiempos en REQ' },
      { id: 'docs_oferta',  step: 6, title: 'Armar Oferta',   hint: 'Propuesta económica, técnica y anexos' },
      { id: 'rev_jefe',     step: 7, title: 'Revisión Jefe',  hint: 'Validación y visto bueno con jefatura' },
      { id: 'enviada',      step: 8, title: 'Enviada',        hint: 'Entregada al cliente / seguimiento' }
    ];

    let state = {
      user: null,
      users: [],
      projects: [],
      activeView: 'board',
      filter: 'all',
      techFilter: '',
      ownerFilter: 'all',
      search: '',
      hideSent: localStorage.getItem(STORAGE_HIDE_SENT_KEY) === '1',
      draggedId: null,
      tempLogs: []
    };

    // --- Favicon dinámico ---
    (function setFavicon() {
      const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
        <rect width="64" height="64" rx="14" fill="#1d4ed8"/>
        <rect x="12" y="14" width="10" height="36" rx="3" fill="#ffffff"/>
        <rect x="27" y="14" width="10" height="26" rx="3" fill="#93c5fd"/>
        <rect x="42" y="14" width="10" height="18" rx="3" fill="#fde68a"/>
      </svg>`;
      const c = document.createElement('canvas');
      c.width = 64; c.height = 64;
      const img = new Image();
      img.onload = () => {
        c.getContext('2d').drawImage(img, 0, 0);
        document.getElementById('dynamic-favicon').href = c.toDataURL('image/png');
      };
      img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
    })();

    // --- API Client ---
    async function api(path, options = {}) {
      const cfg = {
        headers: { 'Content-Type': 'application/json', ...(options.headers || {}) },
        credentials: 'same-origin',
        ...options
      };
      const res = await fetch(path, cfg);
      const data = await res.json().catch(() => ({}));
      if (res.status === 401 && path !== '/api/login') {
        showLoginView();
        throw new Error(data.error || 'Sesión expirada');
      }
      if (!res.ok) {
        throw new Error(data.error || `Error HTTP ${res.status}`);
      }
      return data;
    }

    // --- Helpers ---
    function esc(str) {
      return String(str || '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }

    function showToast(msg) {
      const el = document.getElementById('toast');
      el.textContent = msg;
      el.classList.add('show');
      clearTimeout(el._t);
      el._t = setTimeout(() => el.classList.remove('show'), 2500);
    }

    function offsetDateISO(days) {
      const d = new Date();
      d.setDate(d.getDate() + days);
      const yyyy = d.getFullYear();
      const mm = String(d.getMonth() + 1).padStart(2, '0');
      const dd = String(d.getDate()).padStart(2, '0');
      return `${yyyy}-${mm}-${dd}`;
    }

    function offsetDateShort(days) {
      const d = new Date();
      d.setDate(d.getDate() + days);
      const dayNames = ['Dom', 'Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb'];
      const dd = String(d.getDate()).padStart(2, '0');
      const mm = String(d.getMonth() + 1).padStart(2, '0');
      return `${dayNames[d.getDay()]} ${dd}/${mm}`;
    }

    function formatTodayShort() {
      return offsetDateShort(0);
    }

    function daysUntil(yyyyMmDd) {
      if (!yyyyMmDd) return null;
      const target = new Date(yyyyMmDd + 'T23:59:59');
      const now = new Date();
      return Math.ceil((target - now) / 86400000);
    }

    function formatShortDate(yyyyMmDd) {
      if (!yyyyMmDd) return '';
      const parts = yyyyMmDd.split('-');
      if (parts.length !== 3) return yyyyMmDd;
      return `${parts[2]}/${parts[1]}`;
    }

    function isTrainingItem(p) {
      return (p && p.type === 'entrenamiento');
    }

    function isAdmin() {
      return state.user && state.user.role === 'admin';
    }

    // --- Sesión / Login ---
    function showLoginView() {
      state.user = null;
      state.projects = [];
      state.users = [];
      document.getElementById('app-view').classList.add('hidden');
      document.getElementById('login-view').classList.remove('hidden');
      document.getElementById('login-password').value = '';
    }

    function showAppView() {
      document.getElementById('login-view').classList.add('hidden');
      document.getElementById('app-view').classList.remove('hidden');

      const chip = document.getElementById('user-chip');
      chip.innerHTML = `👤 ${esc(state.user.display_name)} <span class="role-tag ${isAdmin() ? 'admin' : ''}">${isAdmin() ? 'Admin' : 'Usuario'}</span>`;

      document.getElementById('admin-nav-tabs').classList.toggle('hidden', !isAdmin());
      document.getElementById('owner-filter-select').classList.toggle('hidden', !isAdmin());

      if (!isAdmin()) {
        state.activeView = 'board';
        state.ownerFilter = 'all';
      }
    }

    async function handleLogin(e) {
      e.preventDefault();
      const errBox = document.getElementById('login-error');
      errBox.style.display = 'none';

      const username = document.getElementById('login-username').value.trim();
      const password = document.getElementById('login-password').value;

      try {
        const res = await api('/api/login', {
          method: 'POST',
          body: JSON.stringify({ username, password })
        });
        state.user = res.user;
        showAppView();
        await refreshAll(true);
        showToast(`👋 Bienvenido, ${state.user.display_name}`);
      } catch (err) {
        errBox.textContent = err.message;
        errBox.style.display = 'block';
      }
    }

    async function handleLogout() {
      try { await api('/api/logout', { method: 'POST' }); } catch {}
      showLoginView();
    }

    async function bootstrapSession() {
      try {
        const res = await api('/api/me');
        state.user = res.user;
        showAppView();
        await refreshAll(true);
      } catch {
        showLoginView();
      }
    }

    async function refreshAll(silent = false) {
      if (!state.user) return;
      try {
        const jobs = [api('/api/projects')];
        if (isAdmin()) jobs.push(api('/api/users'));
        const results = await Promise.all(jobs);

        state.projects = results[0].projects || [];
        if (isAdmin() && results[1]) {
          state.users = results[1].users || [];
          renderOwnerFilter();
        }
        renderActiveView();
        if (!silent) showToast('🔄 Sincronizado con el servidor');
      } catch (err) {
        if (!silent) showToast(`❌ ${err.message}`);
      }
    }

    function renderOwnerFilter() {
      const sel = document.getElementById('owner-filter-select');
      if (!sel || !isAdmin()) return;
      const cur = state.ownerFilter;
      sel.innerHTML = `<option value="all">👥 Todos los usuarios</option>` +
        state.users.map(u => `<option value="${u.id}" ${String(cur) === String(u.id) ? 'selected' : ''}>👤 ${esc(u.display_name)}${u.team ? ` (${esc(u.team)})` : ''}</option>`).join('');
    }

    function switchView(view) {
      state.activeView = view;
      document.getElementById('tab-board').classList.toggle('active', view === 'board');
      document.getElementById('tab-mgmt').classList.toggle('active', view === 'management');
      document.getElementById('board-wrapper').classList.toggle('hidden', view !== 'board');
      document.getElementById('management-wrapper').classList.toggle('hidden', view !== 'management');
      renderActiveView();
    }

    function filterByOwnerAndShowBoard(ownerId) {
      state.ownerFilter = String(ownerId);
      renderOwnerFilter();
      switchView('board');
    }

    // --- Filtros ---
    function setFilter(f) {
      state.filter = f;
      ['all', 'alta', 'due', 'blocked', 'training'].forEach(k => {
        const el = document.getElementById('flt-' + k);
        if (el) el.classList.remove('active', 'active-danger', 'active-warn', 'active-training');
      });
      const el = document.getElementById('flt-' + f);
      if (el) {
        if (f === 'blocked') el.classList.add('active-danger');
        else if (f === 'due' || f === 'alta') el.classList.add('active-warn');
        else if (f === 'training') el.classList.add('active-training');
        else el.classList.add('active');
      }
      renderActiveView();
    }

    function toggleTechFilter(tech) {
      state.techFilter = (state.techFilter === tech) ? '' : tech;
      TECHNOLOGIES.forEach(t => {
        const el = document.getElementById('tech-flt-' + t);
        if (el) el.classList.toggle('active', state.techFilter === t);
      });
      renderActiveView();
    }

    function toggleHideSent() {
      state.hideSent = !state.hideSent;
      localStorage.setItem(STORAGE_HIDE_SENT_KEY, state.hideSent ? '1' : '0');
      renderActiveView();
    }

    function updateHideSentButton() {
      const btn = document.getElementById('toggle-sent-btn');
      if (!btn) return;
      const sentCount = state.projects.filter(p => p.stage === 'enviada').length;
      btn.classList.toggle('active', state.hideSent);
      btn.textContent = state.hideSent
        ? `👁️ Mostrar Enviadas (${sentCount})`
        : '👁️ Ocultar Enviadas';
    }

    function matchesFilters(p) {
      if (isAdmin() && state.ownerFilter !== 'all' && String(p.owner_id) !== String(state.ownerFilter)) {
        return false;
      }
      if (state.filter === 'alta' && p.priority !== 'alta') return false;
      if (state.filter === 'blocked' && !p.blocked) return false;
      if (state.filter === 'training' && !isTrainingItem(p)) return false;
      if (state.filter === 'due') {
        const d = daysUntil(p.dueDate);
        if (d === null || d > 3) return false;
      }

      if (state.techFilter) {
        const subs = p.subsystems || {};
        if (!subs[state.techFilter]) return false;
      }

      if (state.search.trim()) {
        const q = state.search.trim().toLowerCase();
        const logsText = (p.logs || []).map(l => l.text).join(' ');
        const typeLabel = isTrainingItem(p) ? 'entrenamiento' : 'proyecto';
        const ownerTxt = `${p.owner_name || ''} ${p.owner_team || ''}`;
        const hay = `${typeLabel} ${ownerTxt} ${p.title} ${p.client} ${p.blockerReason} ${logsText} ${Object.keys(p.subsystems || {}).join(' ')}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    }

    // --- Render KPIs, Tablero y Management ---
    function renderKPIs() {
      const scoped = (isAdmin() && state.ownerFilter !== 'all')
        ? state.projects.filter(p => String(p.owner_id) === String(state.ownerFilter))
        : state.projects;

      const active = scoped.filter(p => p.stage !== 'enviada');
      const alta = active.filter(p => p.priority === 'alta');
      const dueSoon = active.filter(p => {
        const d = daysUntil(p.dueDate);
        return d !== null && d <= 3;
      });
      const blocked = active.filter(p => p.blocked);
      const trainings = active.filter(isTrainingItem);

      document.getElementById('kpi-strip').innerHTML = `
        <div class="kpi-pill"><span>Activos:</span> <strong>${active.length}</strong></div>
        <div class="kpi-pill danger"><span>🔥 Alta:</span> <strong>${alta.length}</strong></div>
        <div class="kpi-pill warn"><span>⏰ ≤3d:</span> <strong>${dueSoon.length}</strong></div>
        <div class="kpi-pill"><span>⛔ Detenidos:</span> <strong>${blocked.length}</strong></div>
        <div class="kpi-pill training"><span>🎓 Entren.:</span> <strong>${trainings.length}</strong></div>
      `;
    }

    function renderBoard() {
      const board = document.getElementById('kanban-board');
      const filtered = state.projects.filter(matchesFilters);
      const visibleStages = state.hideSent ? STAGES.filter(s => s.id !== 'enviada') : STAGES;

      board.classList.toggle('hide-sent', state.hideSent);
      updateHideSentButton();

      board.innerHTML = visibleStages.map(st => {
        const realIdx = STAGES.findIndex(s => s.id === st.id);
        const items = filtered
          .filter(p => p.stage === st.id)
          .sort((a, b) => {
            const rA = (PRIORITY_META[a.priority] || PRIORITY_META.media).rank;
            const rB = (PRIORITY_META[b.priority] || PRIORITY_META.media).rank;
            if (rB !== rA) return rB - rA;
            if (a.dueDate && b.dueDate) return a.dueDate.localeCompare(b.dueDate);
            return a.dueDate ? -1 : (b.dueDate ? 1 : 0);
          });

        const cardsHtml = items.map(p => renderCard(p, realIdx)).join('');

        return `
          <section class="column"
                   data-stage="${st.id}"
                   ondragover="handleDragOver(event)"
                   ondragleave="handleDragLeave(event)"
                   ondrop="handleDrop(event, '${st.id}')">
            <div class="col-header ${st.id === 'enviada' ? 'done-col' : ''}" title="${esc(st.hint)}">
              <div class="col-title-wrap">
                <span class="col-step">${st.step}</span>
                <span class="col-title">${esc(st.title)}</span>
              </div>
              <span class="col-count">${items.length}</span>
            </div>
            <div class="col-body">
              ${cardsHtml}
            </div>
          </section>
        `;
      }).join('');
    }

    function renderCard(p, stageIdx) {
      const prioKey = p.priority || 'media';
      const prioObj = PRIORITY_META[prioKey] || PRIORITY_META.media;
      const isTraining = isTrainingItem(p);
      const subs = p.subsystems || {};
      const subKeys = Object.keys(subs);
      const latestLog = (p.logs && p.logs.length > 0) ? p.logs[0] : null;

      const dLeft = daysUntil(p.dueDate);
      let dueText = '';
      let dueClass = '';
      if (dLeft !== null) {
        if (dLeft < 0) { dueText = `Venció (${Math.abs(dLeft)}d)`; dueClass = 'over'; }
        else if (dLeft === 0) { dueText = 'Hoy'; dueClass = 'over'; }
        else if (dLeft <= 3) { dueText = `${dLeft}d (${formatShortDate(p.dueDate)})`; dueClass = 'soon'; }
        else { dueText = formatShortDate(p.dueDate); }
      }

      const showOwnerBadge = isAdmin();

      return `
        <article class="project-card prio-${prioKey} ${p.blocked ? 'is-blocked' : ''} ${isTraining ? 'is-training' : ''}"
                 draggable="true"
                 title="Clic para editar o agregar bitácora"
                 ondragstart="handleDragStart(event, '${p.id}')"
                 ondragend="handleDragEnd(event)"
                 onclick="openProjectModal('${p.id}')">

          <div class="card-top-meta">
            <span class="card-client">${esc(p.client || 'Sin cliente')}</span>
            <span class="prio-pill ${prioObj.cls}" title="Clic para cambiar prioridad rápido" onclick="cyclePriority(event, '${p.id}')">
              ${prioObj.label}
            </span>
          </div>

          ${(isTraining || showOwnerBadge) ? `
            <div class="card-badges-row">
              ${isTraining ? `<span class="training-badge">🎓 Entrenamiento</span>` : ''}
              ${showOwnerBadge ? `<span class="owner-badge" title="Responsable: ${esc(p.owner_name)}">👤 ${esc(p.owner_name || p.owner_username || 'Sin asignar')}</span>` : ''}
            </div>
          ` : ''}

          <div class="card-title">${esc(p.title)}</div>

          ${subKeys.length ? `
            <div class="subsys-list">
              ${subKeys.map(k => `
                <div class="subsys-row">
                  <span class="subsys-name t-${esc(k)}">${esc(k)}</span>
                  <span class="subsys-status st-${esc(subs[k])}">${esc(subs[k])}</span>
                </div>
              `).join('')}
            </div>
          ` : ''}

          ${p.blocked ? `
            <div class="blocker-mini" title="${esc(p.blockerReason)}">
              ⛔ ${esc(p.blockerReason || 'Detenido')}
            </div>
          ` : ''}

          ${latestLog ? `
            <div class="last-log-mini" title="${esc(latestLog.date + ': ' + latestLog.text)}">
              <span class="last-log-date">${esc(latestLog.date)}:</span> ${esc(latestLog.text)}
            </div>
          ` : ''}

          <div class="card-footer" onclick="event.stopPropagation()">
            <div>
              ${dueText
                ? `<span class="due-badge ${dueClass}">📅 ${dueText}</span>`
                : `<span class="install-mini">${INSTALL_LABELS[p.installType] || ''}</span>`
              }
            </div>
            <div class="quick-arrows">
              <button class="arrow-btn" title="Retroceder" ${stageIdx === 0 ? 'disabled' : ''} onclick="stepStage('${p.id}', -1)">←</button>
              <button class="arrow-btn" title="Avanzar" ${stageIdx === STAGES.length - 1 ? 'disabled' : ''} onclick="stepStage('${p.id}', 1)">→</button>
            </div>
          </div>
        </article>
      `;
    }

    function renderManagement() {
      const wrap = document.getElementById('management-wrapper');
      if (!wrap || !isAdmin()) return;

      const filtered = state.projects.filter(matchesFilters);
      const visibleItems = state.hideSent ? filtered.filter(p => p.stage !== 'enviada') : filtered;

      const revJefeItems = state.projects.filter(p => p.stage === 'rev_jefe');

      const memberCardsHtml = state.users.map(u => {
        const uItems = state.projects.filter(p => p.owner_id === u.id);
        const active = uItems.filter(p => p.stage !== 'enviada');
        const alta = active.filter(p => p.priority === 'alta').length;
        const blocked = active.filter(p => p.blocked).length;
        const train = active.filter(isTrainingItem).length;
        const sent = uItems.filter(p => p.stage === 'enviada').length;

        return `
          <div class="member-card" onclick="filterByOwnerAndShowBoard(${u.id})" title="Clic para abrir el tablero de ${esc(u.display_name)}">
            <div class="member-card-top">
              <div>
                <div class="member-name">${esc(u.display_name)} ${!u.active ? '<span style="color:var(--danger);font-size:0.7rem;">(Inactivo)</span>' : ''}</div>
                <div class="member-meta">@${esc(u.username)}${u.team ? ` • ${esc(u.team)}` : ''} • ${u.role === 'admin' ? 'Admin' : 'Usuario'}</div>
              </div>
              <span class="btn btn-outline btn-sm">Ver tablero →</span>
            </div>
            <div class="member-stats">
              <span class="m-stat">Activos: ${active.length}</span>
              ${alta ? `<span class="m-stat danger">🔥 Alta: ${alta}</span>` : ''}
              ${blocked ? `<span class="m-stat danger">⛔ Detenidos: ${blocked}</span>` : ''}
              ${train ? `<span class="m-stat train">🎓 Entren.: ${train}</span>` : ''}
              <span class="m-stat">✅ Enviadas: ${sent}</span>
            </div>
          </div>
        `;
      }).join('');

      const rowsHtml = visibleItems
        .slice()
        .sort((a, b) => {
          const rA = (PRIORITY_META[a.priority] || PRIORITY_META.media).rank;
          const rB = (PRIORITY_META[b.priority] || PRIORITY_META.media).rank;
          if (rB !== rA) return rB - rA;
          return (b.updatedAt || '').localeCompare(a.updatedAt || '');
        })
        .map(p => {
          const stObj = STAGES.find(s => s.id === p.stage);
          const prioObj = PRIORITY_META[p.priority || 'media'] || PRIORITY_META.media;
          const isTr = isTrainingItem(p);
          const lastLog = (p.logs && p.logs[0]) ? `${p.logs[0].date}: ${p.logs[0].text}` : '—';
          return `
            <tr class="${isTr ? 'row-training' : ''}">
              <td><strong>${esc(p.owner_name || p.owner_username)}</strong><div style="font-size:0.7rem;color:var(--text-muted);">${esc(p.owner_team || '')}</div></td>
              <td>${isTr ? '<span class="training-badge">🎓 Entrenamiento</span>' : '<span style="font-size:0.72rem;font-weight:700;color:var(--primary);">📁 Proyecto</span>'}</td>
              <td><strong>${esc(p.client || '—')}</strong><div>${esc(p.title)}</div></td>
              <td>${stObj ? `${stObj.step}. ${esc(stObj.title)}` : esc(p.stage)}</td>
              <td><span class="prio-pill ${prioObj.cls}">${prioObj.label}</span></td>
              <td>${p.dueDate ? formatShortDate(p.dueDate) : '—'}</td>
              <td>${p.blocked ? `<span style="color:var(--danger);font-weight:700;">⛔ ${esc(p.blockerReason || 'Detenido')}</span>` : '<span style="color:var(--success);font-weight:700;">En curso</span>'}</td>
              <td style="max-width:260px;font-size:0.74rem;">${esc(lastLog)}</td>
              <td style="white-space:nowrap;">
                <button class="btn btn-outline btn-sm" onclick="openProjectModal('${p.id}')">✏️ Editar / Reasignar</button>
              </td>
            </tr>
          `;
        }).join('');

      wrap.innerHTML = `
        <section class="mgmt-section">
          <div class="mgmt-section-head">
            <h2>👥 Carga de Trabajo por Usuario / Equipo</h2>
            <button class="btn btn-primary btn-sm" onclick="openUsersModal()">+ Gestionar Usuarios</button>
          </div>
          <div class="team-cards-grid">${memberCardsHtml}</div>
        </section>

        ${revJefeItems.length ? `
          <section class="mgmt-section" style="border-color:#93c5fd; background:#eff6ff;">
            <div class="mgmt-section-head">
              <h2>📌 Pendientes de Revisión Jefe (${revJefeItems.length})</h2>
            </div>
            <div class="mgmt-table-wrap">
              <table class="mgmt-table">
                <thead>
                  <tr>
                    <th>Responsable</th><th>Tipo</th><th>Cliente / Título</th><th>Prioridad</th><th>Última Nota</th><th>Acción Rápida</th>
                  </tr>
                </thead>
                <tbody>
                  ${revJefeItems.map(p => {
                    const prioObj = PRIORITY_META[p.priority || 'media'] || PRIORITY_META.media;
                    const lastLog = (p.logs && p.logs[0]) ? `${p.logs[0].date}: ${p.logs[0].text}` : '—';
                    return `
                      <tr>
                        <td><strong>${esc(p.owner_name)}</strong></td>
                        <td>${isTrainingItem(p) ? '🎓 Entrenamiento' : '📁 Proyecto'}</td>
                        <td><strong>${esc(p.client)}</strong> — ${esc(p.title)}</td>
                        <td><span class="prio-pill ${prioObj.cls}">${prioObj.label}</span></td>
                        <td>${esc(lastLog)}</td>
                        <td style="white-space:nowrap; display:flex; gap:6px;">
                          <button class="btn btn-success btn-sm" onclick="moveProjectToStage('${p.id}', 'enviada')">✅ Aprobar (Enviada)</button>
                          <button class="btn btn-outline btn-sm" onclick="moveProjectToStage('${p.id}', 'docs_oferta')">↩️ Devolver</button>
                          <button class="btn btn-outline btn-sm" onclick="openProjectModal('${p.id}')">✏️</button>
                        </td>
                      </tr>
                    `;
                  }).join('')}
                </tbody>
              </table>
            </div>
          </section>
        ` : ''}

        <section class="mgmt-section">
          <div class="mgmt-section-head">
            <h2>📊 Seguimiento Global en Tiempo Real (${visibleItems.length})</h2>
            <span style="font-size:0.75rem;color:var(--text-muted);">Usa los filtros superiores para acotar por equipo, prioridad, bloqueos o entrenamientos.</span>
          </div>
          <div class="mgmt-table-wrap">
            <table class="mgmt-table">
              <thead>
                <tr>
                  <th>Responsable</th><th>Tipo</th><th>Cliente / Proyecto</th><th>Etapa</th><th>Prioridad</th><th>Límite</th><th>Estado</th><th>Última Bitácora</th><th>Acciones</th>
                </tr>
              </thead>
              <tbody>
                ${rowsHtml || `<tr><td colspan="9" style="text-align:center;color:var(--text-muted);padding:18px;">Sin tarjetas que coincidan con los filtros actuales.</td></tr>`}
              </tbody>
            </table>
          </div>
        </section>
      `;
    }

    function renderActiveView() {
      renderKPIs();
      updateHideSentButton();
      if (state.activeView === 'management' && isAdmin()) {
        renderManagement();
      } else {
        renderBoard();
      }
    }

    // --- Drag & Drop y Acciones Rápidas ---
    function handleDragStart(e, id) {
      state.draggedId = id;
      e.dataTransfer.effectAllowed = 'move';
      e.dataTransfer.setData('text/plain', id);
      setTimeout(() => e.target.classList.add('dragging'), 0);
    }

    function handleDragEnd(e) {
      e.target.classList.remove('dragging');
      document.querySelectorAll('.column').forEach(c => c.classList.remove('drag-over'));
    }

    function handleDragOver(e) {
      e.preventDefault();
      e.dataTransfer.dropEffect = 'move';
      e.currentTarget.classList.add('drag-over');
    }

    function handleDragLeave(e) {
      e.currentTarget.classList.remove('drag-over');
    }

    function handleDrop(e, targetStage) {
      e.preventDefault();
      e.currentTarget.classList.remove('drag-over');
      const id = e.dataTransfer.getData('text/plain') || state.draggedId;
      if (!id) return;
      moveProjectToStage(id, targetStage);
    }

    function stepStage(id, delta) {
      const p = state.projects.find(x => x.id === id);
      if (!p) return;
      const idx = STAGES.findIndex(s => s.id === p.stage);
      const nextIdx = idx + delta;
      if (nextIdx >= 0 && nextIdx < STAGES.length) {
        moveProjectToStage(id, STAGES[nextIdx].id);
      }
    }

    async function moveProjectToStage(id, targetStage) {
      const p = state.projects.find(x => x.id === id);
      if (!p || p.stage === targetStage) return;
      const stObj = STAGES.find(s => s.id === targetStage);
      const logEntry = { date: formatTodayShort(), text: `Pasó a: ${stObj ? stObj.title : targetStage}` };

      try {
        const res = await api(`/api/projects/${encodeURIComponent(id)}/stage`, {
          method: 'PATCH',
          body: JSON.stringify({ stage: targetStage, logEntry })
        });
        const idx = state.projects.findIndex(x => x.id === id);
        if (idx >= 0) state.projects[idx] = res.project;
        const extra = (targetStage === 'enviada' && state.hideSent) ? ' (oculta)' : '';
        showToast(`Movido a: ${stObj ? stObj.title : targetStage}${extra}`);
        renderActiveView();
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    async function cyclePriority(e, id) {
      e.stopPropagation();
      const p = state.projects.find(x => x.id === id);
      if (!p) return;
      const order = ['alta', 'media', 'baja'];
      const next = order[(order.indexOf(p.priority || 'media') + 1) % order.length];

      try {
        const res = await api(`/api/projects/${encodeURIComponent(id)}/priority`, {
          method: 'PATCH',
          body: JSON.stringify({ priority: next })
        });
        const idx = state.projects.findIndex(x => x.id === id);
        if (idx >= 0) state.projects[idx] = res.project;
        renderActiveView();
        showToast(`Prioridad: ${PRIORITY_META[next].label}`);
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    // --- Modal de Proyecto / Entrenamiento ---
    function updateModalTypeUI(type, isEdit) {
      const isTr = type === 'entrenamiento';
      const titleEl = document.getElementById('modal-form-title');
      const clientLbl = document.getElementById('lbl-client');
      const titleLbl = document.getElementById('lbl-title');
      const clientInp = document.getElementById('f-client');
      const titleInp = document.getElementById('f-title');

      if (titleEl) {
        titleEl.textContent = isEdit
          ? (isTr ? '🎓 Editar Entrenamiento' : '✏️ Editar Proyecto')
          : (isTr ? '🎓 Nuevo Entrenamiento' : '✨ Nuevo Proyecto');
      }
      if (clientLbl) clientLbl.textContent = isTr ? 'Cliente / Marca / Área *' : 'Cliente *';
      if (titleLbl) titleLbl.textContent = isTr ? 'Entrenamiento / Tema *' : 'Proyecto *';
      if (clientInp) clientInp.placeholder = isTr ? 'Ej. Marca / Equipo Interno' : 'Ej. Empresa Cliente';
      if (titleInp) titleInp.placeholder = isTr ? 'Ej. Capacitación CCTV IP' : 'Ej. Control de Acceso';
    }

    function openProjectModal(id = null, defaultType = 'proyecto') {
      const isEdit = !!id;
      const p = isEdit
        ? state.projects.find(x => x.id === id)
        : {
            id: 'p_' + Date.now().toString(36),
            owner_id: (isAdmin() && state.ownerFilter !== 'all') ? Number(state.ownerFilter) : state.user.id,
            type: defaultType,
            title: '',
            client: '',
            stage: 'carpeta',
            installType: defaultType === 'entrenamiento' ? 'no' : 'definir',
            subsystems: {},
            dueDate: '',
            priority: 'media',
            blocked: false,
            blockerReason: '',
            logs: []
          };

      if (!p) return;
      state.tempLogs = JSON.parse(JSON.stringify(p.logs || []));
      const subs = p.subsystems || {};
      const curPrio = p.priority || 'media';
      const curType = p.type === 'entrenamiento' ? 'entrenamiento' : 'proyecto';

      const ownerSelectHtml = isAdmin() ? `
        <div class="form-group">
          <label for="f-owner">Responsable asignado (Admin)</label>
          <select id="f-owner">
            ${state.users.map(u => `<option value="${u.id}" ${Number(p.owner_id) === Number(u.id) ? 'selected' : ''}>${esc(u.display_name)}${u.team ? ` (${esc(u.team)})` : ''}</option>`).join('')}
          </select>
        </div>
      ` : '';

      const dialog = document.getElementById('modal-dialog');
      dialog.innerHTML = `
        <div class="modal-header">
          <h2 id="modal-form-title"></h2>
          <button class="btn btn-outline" onclick="closeModal()">✕ Cerrar</button>
        </div>

        <form onsubmit="saveProjectForm(event, ${isEdit ? `'${p.id}'` : 'null'})">
          <div class="modal-body">
            <div>
              <div class="form-group">
                <label>Tipo de tarjeta</label>
                <div class="type-selector">
                  <label class="type-option">
                    <input type="radio" name="f-type" value="proyecto" ${curType === 'proyecto' ? 'checked' : ''} onchange="updateModalTypeUI(this.value, ${isEdit})">
                    📁 Proyecto
                  </label>
                  <label class="type-option">
                    <input type="radio" name="f-type" value="entrenamiento" ${curType === 'entrenamiento' ? 'checked' : ''} onchange="updateModalTypeUI(this.value, ${isEdit})">
                    🎓 Entrenamiento
                  </label>
                </div>
              </div>

              ${ownerSelectHtml}

              <div class="form-row">
                <div class="form-group">
                  <label id="lbl-client" for="f-client">Cliente *</label>
                  <input id="f-client" type="text" required value="${esc(p.client)}" placeholder="Ej. Empresa Cliente">
                </div>
                <div class="form-group">
                  <label id="lbl-title" for="f-title">Proyecto *</label>
                  <input id="f-title" type="text" required value="${esc(p.title)}" placeholder="Ej. Control de Acceso">
                </div>
              </div>

              <div class="form-row">
                <div class="form-group">
                  <label>Prioridad</label>
                  <div class="prio-selector">
                    <label class="prio-option"><input type="radio" name="f-prio" value="alta" ${curPrio === 'alta' ? 'checked' : ''}>🔥 Alta</label>
                    <label class="prio-option"><input type="radio" name="f-prio" value="media" ${curPrio === 'media' ? 'checked' : ''}>🟡 Media</label>
                    <label class="prio-option"><input type="radio" name="f-prio" value="baja" ${curPrio === 'baja' ? 'checked' : ''}>⚪ Baja</label>
                  </div>
                </div>
                <div class="form-group">
                  <label for="f-due">Fecha límite</label>
                  <input id="f-due" type="date" value="${esc(p.dueDate)}">
                </div>
              </div>

              <div class="form-row">
                <div class="form-group">
                  <label for="f-stage">Etapa actual</label>
                  <select id="f-stage">
                    ${STAGES.map(s => `<option value="${s.id}" ${p.stage === s.id ? 'selected' : ''}>${s.step}. ${esc(s.title)}</option>`).join('')}
                  </select>
                </div>
                <div class="form-group">
                  <label for="f-install-type">Instalación</label>
                  <select id="f-install-type">
                    <option value="nosotros" ${p.installType === 'nosotros' ? 'selected' : ''}>🛠️ Instalamos</option>
                    <option value="tercero" ${p.installType === 'tercero' ? 'selected' : ''}>🤝 Tercero instala</option>
                    <option value="no" ${p.installType === 'no' ? 'selected' : ''}>📦 Solo equipo</option>
                    <option value="definir" ${p.installType === 'definir' ? 'selected' : ''}>❓ Por definir</option>
                  </select>
                </div>
              </div>

              <div class="form-group" style="margin-bottom:0;">
                <label>Subsistemas y avance</label>
                <div class="subsys-grid">
                  ${TECHNOLOGIES.map(t => {
                    const active = !!subs[t];
                    const curSt = subs[t] || 'BOM';
                    return `
                      <div class="subsys-edit-item">
                        <label>
                          <input type="checkbox" name="f-sub-chk" value="${t}" ${active ? 'checked' : ''} onchange="document.getElementById('sub-st-${t}').disabled = !this.checked">
                          <span class="t-${t}">${t}</span>
                        </label>
                        <select id="sub-st-${t}" ${active ? '' : 'disabled'}>
                          ${SUBSYS_STATES.map(s => `<option value="${s}" ${curSt === s ? 'selected' : ''}>${s}</option>`).join('')}
                        </select>
                      </div>
                    `;
                  }).join('')}
                </div>
              </div>
            </div>

            <div>
              <div class="alert-box ${p.blocked ? 'danger-active' : ''}" id="blocker-box">
                <label class="switch-row">
                  <span>⛔ ¿Detenido / esperando proveedor?</span>
                  <input type="checkbox" id="f-blocked" ${p.blocked ? 'checked' : ''} onchange="toggleBlocker(this.checked)">
                </label>
                <div id="blocker-fields" style="margin-top:8px; display:${p.blocked ? 'block' : 'none'};">
                  <input id="f-blocker-reason" type="text" value="${esc(p.blockerReason)}" placeholder="Ej. Esperando cotización de proveedor">
                </div>
              </div>

              <div class="form-group" style="margin-bottom:0;">
                <label>📅 Bitácora rápida (Enter para agregar)</label>
                <div class="add-inline-row">
                  <input type="text" id="new-log-date" style="width:88px; flex-shrink:0;" value="${formatTodayShort()}">
                  <input type="text" id="new-log-input" placeholder="¿Qué falta o qué avanzaste hoy?" onkeydown="if(event.key==='Enter'){event.preventDefault(); addTempLog();}">
                  <button type="button" class="btn btn-primary" onclick="addTempLog()">+</button>
                </div>
                <div class="log-feed" id="modal-log-feed"></div>
              </div>
            </div>
          </div>

          <div class="modal-footer">
            <div class="modal-footer-left">
              ${isEdit ? `
                <button type="button" class="btn btn-danger" onclick="deleteProject('${p.id}')">🗑️ Eliminar</button>
                <button type="button" class="btn btn-outline" title="Clonar tarjeta en Carpeta/Docs" onclick="duplicateProject('${p.id}')">📋 Duplicar</button>
              ` : ''}
            </div>
            <div style="display:flex; gap:8px;">
              <button type="button" class="btn btn-outline" onclick="closeModal()">Cancelar</button>
              <button type="submit" class="btn btn-primary">💾 Guardar</button>
            </div>
          </div>
        </form>
      `;

      updateModalTypeUI(curType, isEdit);
      renderModalLogs();
      document.getElementById('modal-backdrop').classList.add('open');
    }

    function toggleBlocker(isOn) {
      document.getElementById('blocker-box').classList.toggle('danger-active', isOn);
      document.getElementById('blocker-fields').style.display = isOn ? 'block' : 'none';
    }

    function renderModalLogs() {
      const feed = document.getElementById('modal-log-feed');
      if (!feed) return;
      if (state.tempLogs.length === 0) {
        feed.innerHTML = `<div style="font-size:0.75rem; color:var(--text-muted); padding:6px;">Sin notas aún.</div>`;
        return;
      }
      feed.innerHTML = state.tempLogs.map((entry, i) => `
        <div class="log-entry">
          <span class="log-entry-date">${esc(entry.date)}</span>
          <span class="log-entry-text">${esc(entry.text)}</span>
          <button type="button" class="del-mini" title="Borrar" onclick="state.tempLogs.splice(${i}, 1); renderModalLogs();">✕</button>
        </div>
      `).join('');
    }

    function addTempLog() {
      const dateInp = document.getElementById('new-log-date');
      const txtInp = document.getElementById('new-log-input');
      const txt = txtInp.value.trim();
      if (!txt) return;
      state.tempLogs.unshift({
        date: dateInp.value.trim() || formatTodayShort(),
        text: txt
      });
      txtInp.value = '';
      renderModalLogs();
    }

    async function saveProjectForm(e, editId) {
      e.preventDefault();
      const blocked = document.getElementById('f-blocked').checked;
      const existing = editId ? state.projects.find(x => x.id === editId) : null;
      const prioRadio = document.querySelector('input[name="f-prio"]:checked');
      const typeRadio = document.querySelector('input[name="f-type"]:checked');
      const itemType = typeRadio ? typeRadio.value : 'proyecto';

      const pendingLog = document.getElementById('new-log-input').value.trim();
      if (pendingLog) {
        const logDate = document.getElementById('new-log-date').value.trim() || formatTodayShort();
        state.tempLogs.unshift({ date: logDate, text: pendingLog });
      }

      const subsystems = {};
      document.querySelectorAll('input[name="f-sub-chk"]:checked').forEach(cb => {
        const tech = cb.value;
        const stEl = document.getElementById('sub-st-' + tech);
        subsystems[tech] = stEl ? stEl.value : 'BOM';
      });

      const ownerEl = document.getElementById('f-owner');
      const ownerId = ownerEl ? Number(ownerEl.value) : state.user.id;

      if (existing && isAdmin() && Number(existing.owner_id) !== ownerId) {
        const newOwner = state.users.find(u => Number(u.id) === ownerId);
        if (newOwner) {
          state.tempLogs.unshift({ date: formatTodayShort(), text: `Reasignado a: ${newOwner.display_name}` });
        }
      }

      const payload = {
        id: editId || ('p_' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5)),
        owner_id: ownerId,
        type: itemType,
        title: document.getElementById('f-title').value.trim(),
        client: document.getElementById('f-client').value.trim(),
        priority: prioRadio ? prioRadio.value : 'media',
        dueDate: document.getElementById('f-due').value,
        stage: document.getElementById('f-stage').value,
        installType: document.getElementById('f-install-type').value,
        subsystems,
        blocked,
        blockerReason: document.getElementById('f-blocker-reason').value.trim(),
        logs: state.tempLogs
      };

      const isTr = itemType === 'entrenamiento';
      try {
        if (existing) {
          const res = await api(`/api/projects/${encodeURIComponent(editId)}`, {
            method: 'PUT',
            body: JSON.stringify(payload)
          });
          const idx = state.projects.findIndex(x => x.id === editId);
          if (idx >= 0) state.projects[idx] = res.project;
          showToast(isTr ? '✅ Entrenamiento actualizado' : '✅ Proyecto actualizado');
        } else {
          const res = await api('/api/projects', {
            method: 'POST',
            body: JSON.stringify(payload)
          });
          state.projects.unshift(res.project);
          showToast(isTr ? '🎓 Entrenamiento agregado' : '🎉 Proyecto agregado');
        }
        closeModal();
        renderActiveView();
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    async function duplicateProject(id) {
      const p = state.projects.find(x => x.id === id);
      if (!p) return;

      const copyPayload = {
        id: 'p_' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5),
        owner_id: p.owner_id,
        type: p.type || 'proyecto',
        title: `${p.title} (Copia)`,
        client: p.client,
        stage: 'carpeta',
        installType: p.installType || 'definir',
        subsystems: JSON.parse(JSON.stringify(p.subsystems || {})),
        dueDate: p.dueDate || '',
        priority: p.priority || 'media',
        blocked: false,
        blockerReason: '',
        logs: [{ date: formatTodayShort(), text: `Duplicado desde: ${p.title}` }]
      };

      try {
        const res = await api('/api/projects', {
          method: 'POST',
          body: JSON.stringify(copyPayload)
        });
        state.projects.unshift(res.project);
        renderActiveView();
        openProjectModal(res.project.id);
        showToast(isTrainingItem(res.project) ? '📋 Entrenamiento duplicado en Carpeta/Docs' : '📋 Proyecto duplicado en Carpeta/Docs');
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    async function deleteProject(id) {
      const target = state.projects.find(p => p.id === id);
      const label = isTrainingItem(target) ? 'este entrenamiento' : 'este proyecto';
      if (!confirm(`¿Eliminar ${label}?`)) return;
      try {
        await api(`/api/projects/${encodeURIComponent(id)}`, { method: 'DELETE' });
        state.projects = state.projects.filter(p => p.id !== id);
        closeModal();
        showToast(isTrainingItem(target) ? 'Entrenamiento eliminado' : 'Proyecto eliminado');
        renderActiveView();
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    function closeModal() {
      document.getElementById('modal-backdrop').classList.remove('open');
    }

    // --- Gestión de Usuarios (Admin) ---
    function openUsersModal() {
      if (!isAdmin()) return;
      const dialog = document.getElementById('modal-dialog');
      dialog.innerHTML = `
        <div class="modal-header">
          <h2>👥 Gestión de Usuarios y Equipos</h2>
          <button class="btn btn-outline" onclick="closeModal()">✕ Cerrar</button>
        </div>
        <div class="modal-body single-col">
          <form onsubmit="createUserForm(event)" style="background:var(--surface-alt);padding:12px;border-radius:10px;border:1px solid var(--border);">
            <div style="font-weight:700;font-size:0.84rem;margin-bottom:8px;">➕ Crear nuevo usuario</div>
            <div class="form-row">
              <div class="form-group">
                <label for="u-username">Usuario (login) *</label>
                <input id="u-username" type="text" required placeholder="Ej. juan.perez">
              </div>
              <div class="form-group">
                <label for="u-display">Nombre completo *</label>
                <input id="u-display" type="text" required placeholder="Ej. Juan Pérez">
              </div>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label for="u-team">Equipo / Área</label>
                <input id="u-team" type="text" placeholder="Ej. Seguridad / BMS">
              </div>
              <div class="form-group">
                <label for="u-role">Rol</label>
                <select id="u-role">
                  <option value="user">Usuario (solo ve sus tarjetas)</option>
                  <option value="admin">Admin / Management (ve todo)</option>
                </select>
              </div>
            </div>
            <div class="form-row" style="align-items:end;">
              <div class="form-group" style="margin-bottom:0;">
                <label for="u-pass">Contraseña inicial *</label>
                <input id="u-pass" type="password" required minlength="4" placeholder="Mínimo 4 caracteres">
              </div>
              <button type="submit" class="btn btn-primary" style="justify-content:center;">Crear Usuario</button>
            </div>
          </form>

          <div class="mgmt-table-wrap">
            <table class="mgmt-table">
              <thead>
                <tr>
                  <th>Usuario</th><th>Nombre / Equipo</th><th>Rol</th><th>Estado</th><th>Acciones</th>
                </tr>
              </thead>
              <tbody>
                ${state.users.map(u => `
                  <tr>
                    <td><strong>@${esc(u.username)}</strong></td>
                    <td>
                      <div>${esc(u.display_name)}</div>
                      <div style="font-size:0.72rem;color:var(--text-muted);">${esc(u.team || 'Sin equipo')}</div>
                    </td>
                    <td>${u.role === 'admin' ? '<span class="role-tag admin" style="color:#92400e;background:#fef3c7;">Admin</span>' : '<span class="role-tag" style="color:#1d4ed8;background:#dbeafe;">Usuario</span>'}</td>
                    <td>${u.active ? '<span style="color:var(--success);font-weight:700;">Activo</span>' : '<span style="color:var(--danger);font-weight:700;">Inactivo</span>'}</td>
                    <td style="white-space:nowrap; display:flex; gap:5px; flex-wrap:wrap;">
                      <button type="button" class="btn btn-outline btn-sm" onclick="promptResetPassword(${u.id}, '${esc(u.username)}')">🔑 Clave</button>
                      ${u.id !== state.user.id ? `
                        <button type="button" class="btn btn-outline btn-sm" onclick="toggleUserRole(${u.id}, '${u.role}')">${u.role === 'admin' ? 'Hacer Usuario' : 'Hacer Admin'}</button>
                        <button type="button" class="btn ${u.active ? 'btn-danger' : 'btn-success'} btn-sm" onclick="toggleUserActive(${u.id}, ${u.active})">${u.active ? 'Desactivar' : 'Activar'}</button>
                      ` : '<span style="font-size:0.72rem;color:var(--text-muted);align-self:center;">(Tu cuenta)</span>'}
                    </td>
                  </tr>
                `).join('')}
              </tbody>
            </table>
          </div>
        </div>
      `;
      document.getElementById('modal-backdrop').classList.add('open');
    }

    async function createUserForm(e) {
      e.preventDefault();
      try {
        await api('/api/users', {
          method: 'POST',
          body: JSON.stringify({
            username: document.getElementById('u-username').value.trim(),
            display_name: document.getElementById('u-display').value.trim(),
            team: document.getElementById('u-team').value.trim(),
            role: document.getElementById('u-role').value,
            password: document.getElementById('u-pass').value
          })
        });
        await refreshAll(true);
        openUsersModal();
        showToast('✅ Usuario creado');
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    async function promptResetPassword(userId, username) {
      const pwd = prompt(`Nueva contraseña para @${username} (mínimo 4 caracteres):`);
      if (!pwd) return;
      if (pwd.length < 4) {
        showToast('❌ Mínimo 4 caracteres');
        return;
      }
      try {
        await api(`/api/users/${userId}`, {
          method: 'PUT',
          body: JSON.stringify({ password: pwd })
        });
        showToast(`🔑 Contraseña actualizada para @${username}`);
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    async function toggleUserRole(userId, curRole) {
      const nextRole = curRole === 'admin' ? 'user' : 'admin';
      try {
        await api(`/api/users/${userId}`, {
          method: 'PUT',
          body: JSON.stringify({ role: nextRole })
        });
        await refreshAll(true);
        openUsersModal();
        showToast('✅ Rol actualizado');
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    async function toggleUserActive(userId, curActive) {
      try {
        await api(`/api/users/${userId}`, {
          method: 'PUT',
          body: JSON.stringify({ active: !curActive })
        });
        await refreshAll(true);
        openUsersModal();
        showToast(curActive ? 'Usuario desactivado' : 'Usuario activado');
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    // --- Cambio de contraseña propio ---
    function openPasswordModal() {
      const dialog = document.getElementById('modal-dialog');
      dialog.innerHTML = `
        <div class="modal-header">
          <h2>🔑 Cambiar mi contraseña</h2>
          <button class="btn btn-outline" onclick="closeModal()">✕ Cerrar</button>
        </div>
        <form onsubmit="changeOwnPassword(event)">
          <div class="modal-body single-col">
            <div class="form-group">
              <label for="pw-cur">Contraseña actual</label>
              <input id="pw-cur" type="password" required>
            </div>
            <div class="form-group" style="margin-bottom:0;">
              <label for="pw-new">Nueva contraseña (mínimo 4 caracteres)</label>
              <input id="pw-new" type="password" required minlength="4">
            </div>
          </div>
          <div class="modal-footer">
            <div></div>
            <div style="display:flex; gap:8px;">
              <button type="button" class="btn btn-outline" onclick="closeModal()">Cancelar</button>
              <button type="submit" class="btn btn-primary">Guardar Contraseña</button>
            </div>
          </div>
        </form>
      `;
      document.getElementById('modal-backdrop').classList.add('open');
    }

    async function changeOwnPassword(e) {
      e.preventDefault();
      try {
        await api('/api/me/password', {
          method: 'POST',
          body: JSON.stringify({
            current_password: document.getElementById('pw-cur').value,
            new_password: document.getElementById('pw-new').value
          })
        });
        closeModal();
        showToast('✅ Contraseña actualizada');
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    // --- Resumen Ejecutivo, CSV y Respaldo JSON ---
    async function copyStatusSummary() {
      const active = state.projects
        .filter(matchesFilters)
        .filter(p => p.stage !== 'enviada')
        .sort((a, b) => {
          const rA = (PRIORITY_META[a.priority] || PRIORITY_META.media).rank;
          const rB = (PRIORITY_META[b.priority] || PRIORITY_META.media).rank;
          if (rB !== rA) return rB - rA;
          if (a.dueDate && b.dueDate) return a.dueDate.localeCompare(b.dueDate);
          return a.dueDate ? -1 : (b.dueDate ? 1 : 0);
        });

      const altaCount = active.filter(p => p.priority === 'alta').length;
      const dueSoonCount = active.filter(p => {
        const d = daysUntil(p.dueDate);
        return d !== null && d <= 3;
      }).length;
      const blockedCount = active.filter(p => p.blocked).length;
      const trainingCount = active.filter(isTrainingItem).length;

      const todayLabel = new Date().toLocaleDateString('es-CR');
      const lines = [
        `📊 RESUMEN PIPELINE PREVENTA (${todayLabel})`,
        `Activos: ${active.length} | 🔥 Alta: ${altaCount} | ⏰ ≤3d: ${dueSoonCount} | ⛔ Detenidos: ${blockedCount} | 🎓 Entrenamientos: ${trainingCount}`,
        ''
      ];

      if (active.length === 0) {
        lines.push('Sin proyectos o entrenamientos activos pendientes.');
      } else {
        active.forEach(p => {
          const stObj = STAGES.find(s => s.id === p.stage);
          const stageTxt = stObj ? `${stObj.step}. ${stObj.title}` : p.stage;
          const prioObj = PRIORITY_META[p.priority || 'media'] || PRIORITY_META.media;
          const subsTxt = Object.entries(p.subsystems || {}).map(([k, v]) => `${k}: ${v}`).join(', ');
          const dueTxt = p.dueDate ? ` | Vence: ${formatShortDate(p.dueDate)}` : '';
          const blockTxt = p.blocked ? ` | ⛔ ${p.blockerReason || 'Detenido'}` : '';
          const typePrefix = isTrainingItem(p) ? '🎓 [Entrenamiento] ' : '';
          const ownerTxt = isAdmin() ? ` (${p.owner_name || p.owner_username})` : '';
          const lastLog = (p.logs && p.logs[0]) ? `   Última nota (${p.logs[0].date}): ${p.logs[0].text}` : '';

          lines.push(`${prioObj.label} | ${typePrefix}${p.client || 'Sin cliente'} — ${p.title}${ownerTxt}`);
          lines.push(`   Etapa: ${stageTxt}${dueTxt}${subsTxt ? ` | Subs: ${subsTxt}` : ''}${blockTxt}`);
          if (lastLog) lines.push(lastLog);
          lines.push('');
        });
      }

      const summaryText = lines.join('\n').trim();

      try {
        if (navigator.clipboard && window.isSecureContext) {
          await navigator.clipboard.writeText(summaryText);
        } else {
          const ta = document.createElement('textarea');
          ta.value = summaryText;
          ta.style.position = 'fixed';
          ta.style.left = '-9999px';
          document.body.appendChild(ta);
          ta.focus();
          ta.select();
          document.execCommand('copy');
          document.body.removeChild(ta);
        }
        showToast('📤 Resumen copiado al portapapeles');
      } catch {
        showToast('❌ No se pudo copiar el resumen');
      }
    }

    function openBackupModal() {
      const dialog = document.getElementById('modal-dialog');
      dialog.innerHTML = `
        <div class="modal-header">
          <h2>💾 Respaldo y Datos (${APP_VERSION})</h2>
          <button class="btn btn-outline" onclick="closeModal()">✕ Cerrar</button>
        </div>
        <div class="modal-body single-col">
          <div class="backup-section-title">Respaldo JSON de tus tarjetas visibles</div>
          <div style="display:flex; gap:10px; flex-wrap:wrap;">
            <button class="btn btn-primary" onclick="downloadJSON()">⬇️ Descargar Respaldo (.json)</button>
            <label class="btn btn-outline" style="margin:0; cursor:pointer;">
              ⬆️ Importar Respaldo (.json)
              <input type="file" accept=".json,application/json" style="display:none;" onchange="uploadJSON(event)">
            </label>
          </div>
          <div class="backup-section-title">Modo demostración / limpieza</div>
          <div style="display:flex; gap:10px; flex-wrap:wrap;">
            <button class="btn btn-outline" onclick="loadDemoData()">🧪 Cargar casos de prueba en mi cuenta</button>
            <button class="btn btn-danger" onclick="clearAllProjects()">🗑️ Vaciar ${isAdmin() && state.ownerFilter === 'all' ? 'todo el tablero' : 'mis tarjetas'}</button>
          </div>
        </div>
      `;
      document.getElementById('modal-backdrop').classList.add('open');
    }

    function generateDemoProjects() {
      const seed = Date.now().toString(36);
      return [
        {
          id: `demo_${seed}_1`,
          type: 'proyecto',
          title: 'Control de Acceso y CCTV IP',
          client: 'Torre Corporativa Horizonte (Demo)',
          stage: 'cotizando',
          installType: 'nosotros',
          subsystems: { Acceso: 'Cotizando', CCTV: 'Listo' },
          dueDate: offsetDateISO(2),
          priority: 'alta',
          blocked: true,
          blockerReason: 'Esperando cotización de lectoras biométricas (Proveedor A)',
          logs: [
            { date: offsetDateShort(0), text: 'Caso de prueba: seguimiento enviado al fabricante para confirmar tiempo de entrega.' },
            { date: offsetDateShort(-2), text: 'Validado listado de cámaras IP y grabador NVR.' }
          ]
        },
        {
          id: `demo_${seed}_2`,
          type: 'proyecto',
          title: 'Detección de Incendios y BMS',
          client: 'Parque Industrial Norte (Demo)',
          stage: 'bom',
          installType: 'tercero',
          subsystems: { Incendios: 'BOM', BMS: 'BOM' },
          dueDate: offsetDateISO(5),
          priority: 'alta',
          blocked: false,
          blockerReason: '',
          logs: [
            { date: offsetDateShort(-1), text: 'Caso de prueba: conteo de sensores en planos arquitectónicos al 80%.' }
          ]
        },
        {
          id: `demo_${seed}_3`,
          type: 'proyecto',
          title: 'Audio Ambiental y Voceo IP',
          client: 'Clínica Santa Elena (Demo)',
          stage: 'docs_oferta',
          installType: 'nosotros',
          subsystems: { Audio: 'Listo', Redes: 'Listo' },
          dueDate: offsetDateISO(1),
          priority: 'media',
          blocked: false,
          blockerReason: '',
          logs: [
            { date: offsetDateShort(0), text: 'Caso de prueba: armando propuesta técnica y cronograma de instalación.' }
          ]
        },
        {
          id: `demo_${seed}_4`,
          type: 'proyecto',
          title: 'Integración BMS Climatización',
          client: 'Centro Comercial Plaza Sol (Demo)',
          stage: 'rev_jefe',
          installType: 'definir',
          subsystems: { BMS: 'Listo', Acceso: 'Listo' },
          dueDate: offsetDateISO(3),
          priority: 'media',
          blocked: false,
          blockerReason: '',
          logs: [
            { date: offsetDateShort(0), text: 'Caso de prueba: oferta lista para revisión de márgenes con jefatura.' }
          ]
        },
        {
          id: `demo_${seed}_5`,
          type: 'entrenamiento',
          title: 'Taller Certificación Controladores BMS',
          client: 'Equipo Interno / Marca (Demo)',
          stage: 'carpeta',
          installType: 'no',
          subsystems: { BMS: 'BOM', Redes: 'BOM' },
          dueDate: offsetDateISO(4),
          priority: 'media',
          blocked: false,
          blockerReason: '',
          logs: [
            { date: offsetDateShort(0), text: 'Caso de prueba (Entrenamiento): preparando temario y laboratorio de pruebas.' }
          ]
        }
      ];
    }

    async function loadDemoData() {
      if (!confirm('¿Agregar casos de prueba a tu cuenta?')) return;
      try {
        await api('/api/projects/import', {
          method: 'POST',
          body: JSON.stringify({ projects: generateDemoProjects(), mode: 'append' })
        });
        closeModal();
        await refreshAll(true);
        showToast('🧪 Casos de prueba agregados');
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    async function clearAllProjects() {
      const scopeMsg = (isAdmin() && state.ownerFilter === 'all')
        ? '¿Eliminar TODAS las tarjetas de TODOS los usuarios?'
        : '¿Eliminar TODAS las tarjetas de esta vista?';
      if (!confirm(scopeMsg)) return;

      const qs = (isAdmin() && state.ownerFilter !== 'all') ? `?owner_id=${encodeURIComponent(state.ownerFilter)}` : '';
      try {
        await api(`/api/projects${qs}`, { method: 'DELETE' });
        closeModal();
        await refreshAll(true);
        showToast('🗑️ Tarjetas eliminadas');
      } catch (err) {
        showToast(`❌ ${err.message}`);
      }
    }

    function downloadJSON() {
      const dataToSave = state.projects.filter(matchesFilters);
      const blob = new Blob([JSON.stringify(dataToSave, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `pipeline-preventa-${new Date().toISOString().slice(0, 10)}.json`;
      a.click();
      URL.revokeObjectURL(url);
      showToast('✅ Respaldo JSON descargado');
    }

    function uploadJSON(e) {
      const file = e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = async (ev) => {
        try {
          const arr = JSON.parse(ev.target.result);
          if (!Array.isArray(arr)) throw new Error('Formato inválido');
          await api('/api/projects/import', {
            method: 'POST',
            body: JSON.stringify({ projects: arr, mode: 'append' })
          });
          await refreshAll(true);
          closeModal();
          showToast('✅ Tarjetas importadas a tu cuenta');
        } catch (err) {
          showToast(`❌ ${err.message || 'Archivo JSON no válido'}`);
        }
      };
      reader.readAsText(file);
    }

    function exportCSV() {
      const items = state.projects.filter(matchesFilters);
      const headers = ['Etapa', 'Prioridad', 'Fecha Limite', 'Cliente', 'Proyecto', 'Subsistemas', 'Instalacion', 'Detenido', 'Motivo', 'Ultima Bitacora', 'Tipo', 'Responsable'];
      const rows = items.map(p => {
        const st = STAGES.find(s => s.id === p.stage);
        const subsStr = Object.entries(p.subsystems || {}).map(([k, v]) => `${k}: ${v}`).join(' | ');
        const lastLog = (p.logs && p.logs[0]) ? `${p.logs[0].date}: ${p.logs[0].text}` : '';
        const itemTypeLabel = isTrainingItem(p) ? 'Entrenamiento' : 'Proyecto';

        return [
          st ? `${st.step}. ${st.title}` : p.stage,
          (p.priority || 'media').toUpperCase(),
          p.dueDate,
          p.client,
          p.title,
          subsStr,
          INSTALL_LABELS[p.installType] || '',
          p.blocked ? 'SI' : 'NO',
          p.blocked ? p.blockerReason : '',
          lastLog,
          itemTypeLabel,
          p.owner_name || p.owner_username || ''
        ].map(v => `"${String(v || '').replace(/"/g, '""')}"`).join(',');
      });

      const csv = '\uFEFF' + [headers.join(','), ...rows].join('\n');
      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `reporte-preventa-${new Date().toISOString().slice(0, 10)}.csv`;
      a.click();
      URL.revokeObjectURL(url);
      showToast('📊 Reporte CSV descargado');
    }

    // --- Sincronización periódica en LAN ---
    setInterval(() => {
      const modalOpen = document.getElementById('modal-backdrop').classList.contains('open');
      if (state.user && !modalOpen) {
        refreshAll(true);
      }
    }, 8000);

    // --- Arranque ---
    bootstrapSession();
  </script>
</body>
</html>
'''


class ReusableThreadingHTTPServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True


class PipelineHandler(BaseHTTPRequestHandler):
    server_version = f"PipelinePreventa/{APP_VERSION}"

    def log_message(self, format: str, *args) -> None:
        if sys.stderr:
            try:
                sys.stderr.write(
                    f"[{datetime.now().strftime('%H:%M:%S')}] {self.address_string()} - {format % args}\n"
                )
            except Exception:
                pass

    def send_json(self, status: int, payload: Dict, extra_headers: Optional[Dict] = None) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        if extra_headers:
            for k, v in extra_headers.items():
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def send_html(self, html_text: str) -> None:
        body = html_text.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_json_body(self) -> Dict:
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if length <= 0 or length > 10 * 1024 * 1024:
            return {}
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def get_session_token(self) -> Optional[str]:
        raw_cookie = self.headers.get("Cookie", "")
        if not raw_cookie:
            return None
        jar = cookies.SimpleCookie()
        try:
            jar.load(raw_cookie)
        except Exception:
            return None
        morsel = jar.get("pp_session")
        return morsel.value if morsel else None

    def get_current_user(self) -> Optional[Dict]:
        token = self.get_session_token()
        if not token:
            return None
        conn = get_db()
        try:
            row = conn.execute(
                """
                SELECT u.*, s.expires_at
                FROM sessions s
                JOIN users u ON u.id = s.user_id
                WHERE s.token = ?
                """,
                (token,),
            ).fetchone()
            if not row:
                return None
            if not row["active"]:
                return None
            if row["expires_at"] < utc_now_iso():
                with DB_LOCK:
                    conn.execute("DELETE FROM sessions WHERE token = ?", (token,))
                    conn.commit()
                return None
            return row_to_user_dict(row)
        finally:
            conn.close()

    def require_user(self) -> Optional[Dict]:
        user = self.get_current_user()
        if not user:
            self.send_json(401, {"error": "No autenticado"})
            return None
        return user

    def require_admin(self) -> Optional[Dict]:
        user = self.require_user()
        if not user:
            return None
        if user["role"] != "admin":
            self.send_json(403, {"error": "Acceso restringido a administradores"})
            return None
        return user

    def fetch_project_by_id(self, conn: sqlite3.Connection, project_id: str) -> Optional[sqlite3.Row]:
        return conn.execute(
            """
            SELECT p.*, u.display_name AS owner_name, u.username AS owner_username, u.team AS owner_team
            FROM projects p
            JOIN users u ON u.id = p.owner_id
            WHERE p.id = ?
            """,
            (project_id,),
        ).fetchone()

    # --- Routing HTTP ---
    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path in ("/", "/index.html"):
            self.send_html(HTML_APP)
            return

        if path == "/api/me":
            user = self.require_user()
            if user:
                self.send_json(200, {"user": user})
            return

        if path == "/api/projects":
            user = self.require_user()
            if not user:
                return
            conn = get_db()
            try:
                if user["role"] == "admin":
                    rows = conn.execute(
                        """
                        SELECT p.*, u.display_name AS owner_name, u.username AS owner_username, u.team AS owner_team
                        FROM projects p
                        JOIN users u ON u.id = p.owner_id
                        ORDER BY p.updated_at DESC
                        """
                    ).fetchall()
                else:
                    rows = conn.execute(
                        """
                        SELECT p.*, u.display_name AS owner_name, u.username AS owner_username, u.team AS owner_team
                        FROM projects p
                        JOIN users u ON u.id = p.owner_id
                        WHERE p.owner_id = ?
                        ORDER BY p.updated_at DESC
                        """,
                        (user["id"],),
                    ).fetchall()
                self.send_json(200, {"projects": [row_to_project_dict(r) for r in rows]})
            finally:
                conn.close()
            return

        if path == "/api/users":
            if not self.require_admin():
                return
            conn = get_db()
            try:
                rows = conn.execute(
                    "SELECT * FROM users ORDER BY role ASC, display_name ASC"
                ).fetchall()
                self.send_json(200, {"users": [row_to_user_dict(r) for r in rows]})
            finally:
                conn.close()
            return

        self.send_json(404, {"error": "Ruta no encontrada"})

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            body = self.read_json_body()
        except Exception:
            self.send_json(400, {"error": "JSON inválido"})
            return

        if path == "/api/login":
            username = str(body.get("username", "")).strip()
            password = str(body.get("password", ""))
            if not username or not password:
                self.send_json(400, {"error": "Ingresa usuario y contraseña"})
                return

            conn = get_db()
            try:
                row = conn.execute(
                    "SELECT * FROM users WHERE username = ?",
                    (username,),
                ).fetchone()
                if not row or not verify_password(password, row["password_hash"]):
                    self.send_json(401, {"error": "Usuario o contraseña incorrectos"})
                    return
                if not row["active"]:
                    self.send_json(403, {"error": "Usuario desactivado. Contacta al administrador."})
                    return

                token = secrets.token_urlsafe(32)
                now = datetime.now(timezone.utc)
                expires = now + timedelta(days=SESSION_DAYS)

                with DB_LOCK:
                    conn.execute("DELETE FROM sessions WHERE expires_at < ?", (now.isoformat(),))
                    conn.execute(
                        "INSERT INTO sessions (token, user_id, created_at, expires_at) VALUES (?, ?, ?, ?)",
                        (token, row["id"], now.isoformat(), expires.isoformat()),
                    )
                    conn.commit()

                cookie_val = f"pp_session={token}; HttpOnly; SameSite=Lax; Path=/; Max-Age={SESSION_DAYS * 86400}"
                self.send_json(
                    200,
                    {"user": row_to_user_dict(row)},
                    extra_headers={"Set-Cookie": cookie_val},
                )
            finally:
                conn.close()
            return

        if path == "/api/logout":
            token = self.get_session_token()
            if token:
                with DB_LOCK:
                    conn = get_db()
                    try:
                        conn.execute("DELETE FROM sessions WHERE token = ?", (token,))
                        conn.commit()
                    finally:
                        conn.close()
            self.send_json(
                200,
                {"ok": True},
                extra_headers={"Set-Cookie": "pp_session=; HttpOnly; SameSite=Lax; Path=/; Max-Age=0"},
            )
            return

        if path == "/api/me/password":
            user = self.require_user()
            if not user:
                return
            cur_pw = str(body.get("current_password", ""))
            new_pw = str(body.get("new_password", ""))
            if len(new_pw) < 4:
                self.send_json(400, {"error": "La nueva contraseña debe tener al menos 4 caracteres"})
                return

            with DB_LOCK:
                conn = get_db()
                try:
                    row = conn.execute("SELECT password_hash FROM users WHERE id = ?", (user["id"],)).fetchone()
                    if not row or not verify_password(cur_pw, row["password_hash"]):
                        self.send_json(400, {"error": "La contraseña actual es incorrecta"})
                        return
                    conn.execute(
                        "UPDATE users SET password_hash = ? WHERE id = ?",
                        (hash_password(new_pw), user["id"]),
                    )
                    conn.commit()
                finally:
                    conn.close()
            self.send_json(200, {"ok": True})
            return

        if path == "/api/projects":
            user = self.require_user()
            if not user:
                return
            title = str(body.get("title", "")).strip()
            if not title:
                self.send_json(400, {"error": "El título es obligatorio"})
                return

            owner_id = user["id"]
            if user["role"] == "admin" and body.get("owner_id") is not None:
                try:
                    owner_id = int(body["owner_id"])
                except (TypeError, ValueError):
                    owner_id = user["id"]

            item_id = str(body.get("id") or f"p_{secrets.token_hex(6)}")
            item_type = body.get("type") if body.get("type") in VALID_TYPES else "proyecto"
            stage = body.get("stage") if body.get("stage") in VALID_STAGES else "carpeta"
            priority = body.get("priority") if body.get("priority") in VALID_PRIORITIES else "media"
            subsystems = body.get("subsystems") if isinstance(body.get("subsystems"), dict) else {}
            logs = body.get("logs") if isinstance(body.get("logs"), list) else []
            now_iso = utc_now_iso()

            with DB_LOCK:
                conn = get_db()
                try:
                    owner_exists = conn.execute("SELECT id FROM users WHERE id = ?", (owner_id,)).fetchone()
                    if not owner_exists:
                        self.send_json(400, {"error": "Responsable no válido"})
                        return

                    conn.execute(
                        """
                        INSERT INTO projects (
                            id, owner_id, type, title, client, stage, install_type,
                            subsystems_json, due_date, priority, blocked, blocker_reason,
                            logs_json, updated_at, created_at
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            item_id,
                            owner_id,
                            item_type,
                            title,
                            str(body.get("client", "")).strip(),
                            stage,
                            str(body.get("installType", "definir")),
                            json.dumps(subsystems, ensure_ascii=False),
                            str(body.get("dueDate", "")),
                            priority,
                            1 if body.get("blocked") else 0,
                            str(body.get("blockerReason", "")).strip(),
                            json.dumps(logs, ensure_ascii=False),
                            now_iso,
                            now_iso,
                        ),
                    )
                    conn.commit()
                    created = self.fetch_project_by_id(conn, item_id)
                finally:
                    conn.close()
            self.send_json(201, {"project": row_to_project_dict(created)})
            return

        if path == "/api/projects/import":
            user = self.require_user()
            if not user:
                return
            items = body.get("projects")
            if not isinstance(items, list):
                self.send_json(400, {"error": "Se esperaba una lista de proyectos"})
                return

            now_iso = utc_now_iso()
            imported_count = 0
            with DB_LOCK:
                conn = get_db()
                try:
                    for item in items:
                        if not isinstance(item, dict) or not str(item.get("title", "")).strip():
                            continue
                        owner_id = user["id"]
                        if user["role"] == "admin" and item.get("owner_id") is not None:
                            try:
                                cand = int(item["owner_id"])
                                if conn.execute("SELECT 1 FROM users WHERE id = ?", (cand,)).fetchone():
                                    owner_id = cand
                            except (TypeError, ValueError):
                                pass

                        raw_id = str(item.get("id") or f"imp_{secrets.token_hex(6)}")
                        if conn.execute("SELECT 1 FROM projects WHERE id = ?", (raw_id,)).fetchone():
                            raw_id = f"{raw_id}_{secrets.token_hex(3)}"

                        item_type = item.get("type") if item.get("type") in VALID_TYPES else "proyecto"
                        stage = item.get("stage") if item.get("stage") in VALID_STAGES else "carpeta"
                        priority = item.get("priority") if item.get("priority") in VALID_PRIORITIES else "media"
                        subsystems = item.get("subsystems") if isinstance(item.get("subsystems"), dict) else {}
                        logs = item.get("logs") if isinstance(item.get("logs"), list) else []

                        conn.execute(
                            """
                            INSERT INTO projects (
                                id, owner_id, type, title, client, stage, install_type,
                                subsystems_json, due_date, priority, blocked, blocker_reason,
                                logs_json, updated_at, created_at
                            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                            """,
                            (
                                raw_id,
                                owner_id,
                                item_type,
                                str(item.get("title", "")).strip(),
                                str(item.get("client", "")).strip(),
                                stage,
                                str(item.get("installType", "definir")),
                                json.dumps(subsystems, ensure_ascii=False),
                                str(item.get("dueDate", "")),
                                priority,
                                1 if item.get("blocked") else 0,
                                str(item.get("blockerReason", "")).strip(),
                                json.dumps(logs, ensure_ascii=False),
                                now_iso,
                                now_iso,
                            ),
                        )
                        imported_count += 1
                    conn.commit()
                finally:
                    conn.close()
            self.send_json(200, {"imported": imported_count})
            return

        if path == "/api/users":
            if not self.require_admin():
                return
            username = str(body.get("username", "")).strip()
            display_name = str(body.get("display_name", "")).strip()
            team = str(body.get("team", "")).strip()
            role = body.get("role") if body.get("role") in ("admin", "user") else "user"
            password = str(body.get("password", ""))

            if not username or not display_name or len(password) < 4:
                self.send_json(400, {"error": "Completa usuario, nombre y contraseña (mínimo 4 caracteres)"})
                return

            with DB_LOCK:
                conn = get_db()
                try:
                    exists = conn.execute("SELECT 1 FROM users WHERE username = ?", (username,)).fetchone()
                    if exists:
                        self.send_json(409, {"error": "Ese nombre de usuario ya existe"})
                        return
                    cur = conn.execute(
                        """
                        INSERT INTO users (username, display_name, team, role, password_hash, active, created_at)
                        VALUES (?, ?, ?, ?, ?, 1, ?)
                        """,
                        (username, display_name, team, role, hash_password(password), utc_now_iso()),
                    )
                    conn.commit()
                    created = conn.execute("SELECT * FROM users WHERE id = ?", (cur.lastrowid,)).fetchone()
                finally:
                    conn.close()
            self.send_json(201, {"user": row_to_user_dict(created)})
            return

        self.send_json(404, {"error": "Ruta no encontrada"})

    def do_PUT(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            body = self.read_json_body()
        except Exception:
            self.send_json(400, {"error": "JSON inválido"})
            return

        if path.startswith("/api/projects/"):
            user = self.require_user()
            if not user:
                return
            project_id = path[len("/api/projects/"):]
            if not project_id or "/" in project_id:
                self.send_json(404, {"error": "Proyecto no encontrado"})
                return

            title = str(body.get("title", "")).strip()
            if not title:
                self.send_json(400, {"error": "El título es obligatorio"})
                return

            with DB_LOCK:
                conn = get_db()
                try:
                    existing = conn.execute("SELECT * FROM projects WHERE id = ?", (project_id,)).fetchone()
                    if not existing:
                        self.send_json(404, {"error": "Tarjeta no encontrada"})
                        return
                    if user["role"] != "admin" and existing["owner_id"] != user["id"]:
                        self.send_json(403, {"error": "No tienes permiso para modificar esta tarjeta"})
                        return

                    owner_id = existing["owner_id"]
                    if user["role"] == "admin" and body.get("owner_id") is not None:
                        try:
                            cand = int(body["owner_id"])
                            if conn.execute("SELECT 1 FROM users WHERE id = ?", (cand,)).fetchone():
                                owner_id = cand
                        except (TypeError, ValueError):
                            pass

                    item_type = body.get("type") if body.get("type") in VALID_TYPES else "proyecto"
                    stage = body.get("stage") if body.get("stage") in VALID_STAGES else existing["stage"]
                    priority = body.get("priority") if body.get("priority") in VALID_PRIORITIES else "media"
                    subsystems = body.get("subsystems") if isinstance(body.get("subsystems"), dict) else {}
                    logs = body.get("logs") if isinstance(body.get("logs"), list) else []

                    conn.execute(
                        """
                        UPDATE projects
                        SET owner_id = ?, type = ?, title = ?, client = ?, stage = ?,
                            install_type = ?, subsystems_json = ?, due_date = ?,
                            priority = ?, blocked = ?, blocker_reason = ?, logs_json = ?, updated_at = ?
                        WHERE id = ?
                        """,
                        (
                            owner_id,
                            item_type,
                            title,
                            str(body.get("client", "")).strip(),
                            stage,
                            str(body.get("installType", "definir")),
                            json.dumps(subsystems, ensure_ascii=False),
                            str(body.get("dueDate", "")),
                            priority,
                            1 if body.get("blocked") else 0,
                            str(body.get("blockerReason", "")).strip(),
                            json.dumps(logs, ensure_ascii=False),
                            utc_now_iso(),
                            project_id,
                        ),
                    )
                    conn.commit()
                    updated = self.fetch_project_by_id(conn, project_id)
                finally:
                    conn.close()
            self.send_json(200, {"project": row_to_project_dict(updated)})
            return

        if path.startswith("/api/users/"):
            admin_user = self.require_admin()
            if not admin_user:
                return
            try:
                target_id = int(path[len("/api/users/"):])
            except ValueError:
                self.send_json(400, {"error": "ID de usuario inválido"})
                return

            with DB_LOCK:
                conn = get_db()
                try:
                    target = conn.execute("SELECT * FROM users WHERE id = ?", (target_id,)).fetchone()
                    if not target:
                        self.send_json(404, {"error": "Usuario no encontrado"})
                        return

                    if target_id == admin_user["id"]:
                        if body.get("active") is False:
                            self.send_json(400, {"error": "No puedes desactivar tu propia cuenta"})
                            return
                        if body.get("role") == "user":
                            self.send_json(400, {"error": "No puedes quitarte el rol Admin a ti mismo"})
                            return

                    new_display = str(body.get("display_name", target["display_name"])).strip() or target["display_name"]
                    new_team = str(body.get("team", target["team"])).strip()
                    new_role = body.get("role") if body.get("role") in ("admin", "user") else target["role"]
                    new_active = target["active"] if body.get("active") is None else (1 if body.get("active") else 0)
                    new_hash = target["password_hash"]

                    if body.get("password"):
                        pw = str(body["password"])
                        if len(pw) < 4:
                            self.send_json(400, {"error": "La contraseña debe tener al menos 4 caracteres"})
                            return
                        new_hash = hash_password(pw)

                    conn.execute(
                        """
                        UPDATE users
                        SET display_name = ?, team = ?, role = ?, active = ?, password_hash = ?
                        WHERE id = ?
                        """,
                        (new_display, new_team, new_role, new_active, new_hash, target_id),
                    )
                    if not new_active:
                        conn.execute("DELETE FROM sessions WHERE user_id = ?", (target_id,))
                    conn.commit()
                    updated = conn.execute("SELECT * FROM users WHERE id = ?", (target_id,)).fetchone()
                finally:
                    conn.close()
            self.send_json(200, {"user": row_to_user_dict(updated)})
            return

        self.send_json(404, {"error": "Ruta no encontrada"})

    def do_PATCH(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            body = self.read_json_body()
        except Exception:
            self.send_json(400, {"error": "JSON inválido"})
            return

        user = self.require_user()
        if not user:
            return

        if path.startswith("/api/projects/") and path.endswith("/stage"):
            project_id = path[len("/api/projects/"):-len("/stage")]
            stage = body.get("stage")
            if stage not in VALID_STAGES:
                self.send_json(400, {"error": "Etapa no válida"})
                return

            with DB_LOCK:
                conn = get_db()
                try:
                    existing = conn.execute("SELECT * FROM projects WHERE id = ?", (project_id,)).fetchone()
                    if not existing:
                        self.send_json(404, {"error": "Tarjeta no encontrada"})
                        return
                    if user["role"] != "admin" and existing["owner_id"] != user["id"]:
                        self.send_json(403, {"error": "No tienes permiso para mover esta tarjeta"})
                        return

                    logs = json.loads(existing["logs_json"] or "[]")
                    if isinstance(body.get("logEntry"), dict) and body["logEntry"].get("text"):
                        logs.insert(0, {
                            "date": str(body["logEntry"].get("date", "")),
                            "text": str(body["logEntry"].get("text", "")),
                        })

                    conn.execute(
                        "UPDATE projects SET stage = ?, logs_json = ?, updated_at = ? WHERE id = ?",
                        (stage, json.dumps(logs, ensure_ascii=False), utc_now_iso(), project_id),
                    )
                    conn.commit()
                    updated = self.fetch_project_by_id(conn, project_id)
                finally:
                    conn.close()
            self.send_json(200, {"project": row_to_project_dict(updated)})
            return

        if path.startswith("/api/projects/") and path.endswith("/priority"):
            project_id = path[len("/api/projects/"):-len("/priority")]
            priority = body.get("priority")
            if priority not in VALID_PRIORITIES:
                self.send_json(400, {"error": "Prioridad no válida"})
                return

            with DB_LOCK:
                conn = get_db()
                try:
                    existing = conn.execute("SELECT * FROM projects WHERE id = ?", (project_id,)).fetchone()
                    if not existing:
                        self.send_json(404, {"error": "Tarjeta no encontrada"})
                        return
                    if user["role"] != "admin" and existing["owner_id"] != user["id"]:
                        self.send_json(403, {"error": "No tienes permiso para editar esta tarjeta"})
                        return

                    conn.execute(
                        "UPDATE projects SET priority = ?, updated_at = ? WHERE id = ?",
                        (priority, utc_now_iso(), project_id),
                    )
                    conn.commit()
                    updated = self.fetch_project_by_id(conn, project_id)
                finally:
                    conn.close()
            self.send_json(200, {"project": row_to_project_dict(updated)})
            return

        self.send_json(404, {"error": "Ruta no encontrada"})

    def do_DELETE(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path
        user = self.require_user()
        if not user:
            return

        if path == "/api/projects":
            qs = parse_qs(parsed.query)
            with DB_LOCK:
                conn = get_db()
                try:
                    if user["role"] == "admin":
                        owner_filter = qs.get("owner_id", [None])[0]
                        if owner_filter:
                            conn.execute("DELETE FROM projects WHERE owner_id = ?", (int(owner_filter),))
                        else:
                            conn.execute("DELETE FROM projects")
                    else:
                        conn.execute("DELETE FROM projects WHERE owner_id = ?", (user["id"],))
                    conn.commit()
                finally:
                    conn.close()
            self.send_json(200, {"ok": True})
            return

        if path.startswith("/api/projects/"):
            project_id = path[len("/api/projects/"):]
            with DB_LOCK:
                conn = get_db()
                try:
                    existing = conn.execute("SELECT owner_id FROM projects WHERE id = ?", (project_id,)).fetchone()
                    if not existing:
                        self.send_json(404, {"error": "Tarjeta no encontrada"})
                        return
                    if user["role"] != "admin" and existing["owner_id"] != user["id"]:
                        self.send_json(403, {"error": "No tienes permiso para eliminar esta tarjeta"})
                        return
                    conn.execute("DELETE FROM projects WHERE id = ?", (project_id,))
                    conn.commit()
                finally:
                    conn.close()
            self.send_json(200, {"ok": True})
            return

        self.send_json(404, {"error": "Ruta no encontrada"})


def pause_on_error() -> None:
    if sys.stdin and sys.stdin.isatty():
        try:
            input("\nPresiona Enter para cerrar esta ventana...")
        except Exception:
            pass
    elif sys.platform.startswith("win"):
        try:
            input("\nPresiona Enter para cerrar esta ventana...")
        except Exception:
            pass


def main() -> None:
    if sys.stdout and hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    if sys.stderr and hasattr(sys.stderr, "reconfigure"):
        try:
            sys.stderr.reconfigure(encoding="utf-8")
        except Exception:
            pass

    parser = argparse.ArgumentParser(description=f"Pipeline Preventa Multi-PC LAN ({APP_VERSION})")
    parser.add_argument("--host", default="0.0.0.0", help="IP de escucha (por defecto 0.0.0.0)")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help=f"Puerto HTTP (por defecto {DEFAULT_PORT})")
    parser.add_argument("--db", default="", help="Ruta personalizada para pipeline.db")
    parser.add_argument("--no-browser", action="store_true", help="No abrir el navegador automáticamente")
    parser.add_argument("--version", action="store_true", help="Mostrar versión y salir")
    args = parser.parse_args()

    if args.version:
        print(f"Pipeline Preventa Server {APP_VERSION}")
        return

    global DB_PATH
    if args.db:
        DB_PATH = Path(args.db).resolve()
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    init_db()

    try:
        server = ReusableThreadingHTTPServer((args.host, args.port), PipelineHandler)
    except OSError as exc:
        print("\n" + "!" * 64)
        print(f"  ERROR AL INICIAR EL SERVIDOR EN EL PUERTO {args.port}")
        print(f"  Detalle: {exc}")
        print("  Posible causa: Ya hay otro programa (o otra ventana de server.py)")
        print(f"  usando el puerto {args.port}.")
        print(f"  Solución: Cierra la otra instancia o ejecuta: python server.py --port 8081")
        print("!" * 64)
        pause_on_error()
        sys.exit(1)

    lan_ips = get_lan_ips()
    local_url = f"http://127.0.0.1:{args.port}"

    print("=" * 64)
    print(f"  Pipeline Preventa — Servidor Multi-PC LAN ({APP_VERSION})")
    print("=" * 64)
    print(f"  Python        : {sys.version.split()[0]}")
    print(f"  Base de datos : {DB_PATH}")
    print(f"  Acceso local  : {local_url}")
    for ip in lan_ips:
        print(f"  Acceso en red : http://{ip}:{args.port}")
    print("-" * 64)
    print("  Usuario inicial : admin")
    print("  Contraseña      : admin123  (cámbiala al iniciar sesión)")
    print("  NO cierres esta ventana mientras el equipo esté usando el tablero.")
    print("  Presiona Ctrl+C para detener el servidor.")
    print("=" * 64)

    if not args.no_browser:
        threading.Timer(0.8, lambda: webbrowser.open(local_url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDeteniendo servidor...")
        server.shutdown()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("\n" + "!" * 64)
        print("  ERROR INESPERADO AL EJECUTAR server.py")
        print("!" * 64)
        traceback.print_exc()
        pause_on_error()
        sys.exit(1)