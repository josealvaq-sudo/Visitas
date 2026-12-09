<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover" />
  <meta name="theme-color" content="#0f172a" />
  <meta name="mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <meta name="apple-mobile-web-app-title" content="Reporte Campo" />
  <title>Reporte de Visita en Campo</title>
  <link rel="manifest" href="./manifest.json" />

  <!-- Generación dinámica de ícono PWA (Plano arquitectónico azul/blanco con lápiz técnico) -->
  <script>
    (function setupPWAIcons() {
      function createBlueprintIcon(size) {
        const c = document.createElement('canvas');
        c.width = size;
        c.height = size;
        const ctx = c.getContext('2d');

        if (!ctx.roundRect) {
          ctx.roundRect = function (x, y, w, h, r) {
            const rad = Array.isArray(r) ? r[0] : (r || 0);
            this.beginPath();
            this.moveTo(x + rad, y);
            this.lineTo(x + w - rad, y);
            this.quadraticCurveTo(x + w, y, x + w, y + rad);
            this.lineTo(x + w, y + h - rad);
            this.quadraticCurveTo(x + w, y + h, x + w - rad, y + h);
            this.lineTo(x + rad, y + h);
            this.quadraticCurveTo(x, y + h, x, y + h - rad);
            this.lineTo(x, y + rad);
            this.quadraticCurveTo(x, y, x + rad, y);
            this.closePath();
          };
        }

        // Fondo azul blueprint profundo
        const bgGrad = ctx.createLinearGradient(0, 0, size, size);
        bgGrad.addColorStop(0, '#0f172a');
        bgGrad.addColorStop(0.55, '#1e3a8a');
        bgGrad.addColorStop(1, '#1d4ed8');
        ctx.fillStyle = bgGrad;
        ctx.fillRect(0, 0, size, size);

        const s = size / 512;
        ctx.save();
        ctx.scale(s, s);

        // Cuadrícula técnica sutil de fondo
        ctx.strokeStyle = 'rgba(147, 197, 253, 0.14)';
        ctx.lineWidth = 2;
        for (let step = 48; step < 512; step += 48) {
          ctx.beginPath();
          ctx.moveTo(step, 0);
          ctx.lineTo(step, 512);
          ctx.stroke();

          ctx.beginPath();
          ctx.moveTo(0, step);
          ctx.lineTo(512, step);
          ctx.stroke();
        }

        // Lámina de plano blanco/celeste con esquina doblada
        ctx.save();
        ctx.shadowColor = 'rgba(2, 6, 23, 0.45)';
        ctx.shadowBlur = 24;
        ctx.shadowOffsetY = 10;

        ctx.fillStyle = '#f8fafc';
        ctx.beginPath();
        ctx.moveTo(96, 86);
        ctx.lineTo(356, 86);
        ctx.lineTo(416, 146);
        ctx.lineTo(416, 426);
        ctx.quadraticCurveTo(416, 438, 404, 438);
        ctx.lineTo(96, 438);
        ctx.quadraticCurveTo(84, 438, 84, 426);
        ctx.lineTo(84, 98);
        ctx.quadraticCurveTo(84, 86, 96, 86);
        ctx.closePath();
        ctx.fill();
        ctx.restore();

        // Doblez superior derecho del plano
        ctx.fillStyle = '#cbd5e1';
        ctx.beginPath();
        ctx.moveTo(356, 86);
        ctx.lineTo(356, 146);
        ctx.lineTo(416, 146);
        ctx.closePath();
        ctx.fill();

        // Marco interior azul blueprint
        ctx.strokeStyle = '#1e40af';
        ctx.lineWidth = 7;
        ctx.strokeRect(114, 118, 272, 290);

        // Muros y divisiones de planta arquitectónica
        ctx.strokeStyle = '#1d4ed8';
        ctx.lineWidth = 8;
        ctx.lineCap = 'square';

        ctx.beginPath();
        ctx.moveTo(114, 240);
        ctx.lineTo(226, 240);
        ctx.moveTo(256, 118);
        ctx.lineTo(256, 210);
        ctx.stroke();

        // Arco de abatimiento de puerta
        ctx.strokeStyle = '#3b82f6';
        ctx.lineWidth = 4;
        ctx.setLineDash([6, 5]);
        ctx.beginPath();
        ctx.arc(226, 240, 32, -Math.PI / 2, 0);
        ctx.stroke();
        ctx.setLineDash([]);

        // Hoja de puerta
        ctx.strokeStyle = '#1d4ed8';
        ctx.lineWidth = 5;
        ctx.beginPath();
        ctx.moveTo(226, 240);
        ctx.lineTo(226, 208);
        ctx.stroke();

        // Muro inferior y cajetín técnico
        ctx.lineWidth = 8;
        ctx.beginPath();
        ctx.moveTo(114, 336);
        ctx.lineTo(235, 336);
        ctx.stroke();

        ctx.strokeStyle = '#60a5fa';
        ctx.lineWidth = 4;
        ctx.strokeRect(272, 344, 100, 50);

        // Líneas de acotación decorativas
        ctx.strokeStyle = '#0284c7';
        ctx.lineWidth = 3.5;
        ctx.beginPath();
        ctx.moveTo(132, 148);
        ctx.lineTo(236, 148);
        ctx.moveTo(132, 140);
        ctx.lineTo(132, 156);
        ctx.moveTo(236, 140);
        ctx.lineTo(236, 156);
        ctx.stroke();

        // Lápiz técnico amarillo/naranja en diagonal
        ctx.save();
        ctx.translate(316, 268);
        ctx.rotate((38 * Math.PI) / 180);

        ctx.shadowColor = 'rgba(15, 23, 42, 0.42)';
        ctx.shadowBlur = 16;
        ctx.shadowOffsetX = -4;
        ctx.shadowOffsetY = 8;

        ctx.fillStyle = '#ea580c';
        ctx.beginPath();
        ctx.roundRect(-22, -148, 44, 34, [10, 10, 0, 0]);
        ctx.fill();

        ctx.fillStyle = '#e2e8f0';
        ctx.fillRect(-22, -116, 44, 18);

        const pencilGrad = ctx.createLinearGradient(-22, 0, 22, 0);
        pencilGrad.addColorStop(0, '#f59e0b');
        pencilGrad.addColorStop(0.5, '#fbbf24');
        pencilGrad.addColorStop(1, '#d97706');
        ctx.fillStyle = pencilGrad;
        ctx.fillRect(-22, -98, 44, 186);

        ctx.strokeStyle = 'rgba(146, 64, 14, 0.35)';
        ctx.lineWidth = 2.5;
        ctx.beginPath();
        ctx.moveTo(-7, -98);
        ctx.lineTo(-7, 88);
        ctx.moveTo(7, -98);
        ctx.lineTo(7, 88);
        ctx.stroke();

        ctx.fillStyle = '#fed7aa';
        ctx.beginPath();
        ctx.moveTo(-22, 88);
        ctx.lineTo(22, 88);
        ctx.lineTo(0, 146);
        ctx.closePath();
        ctx.fill();

        ctx.fillStyle = '#0f172a';
        ctx.beginPath();
        ctx.moveTo(-8, 124);
        ctx.lineTo(8, 124);
        ctx.lineTo(0, 146);
        ctx.closePath();
        ctx.fill();

        ctx.restore();
        ctx.restore();
        return c.toDataURL('image/png');
      }

      try {
        const icon180 = createBlueprintIcon(180);
        const icon192 = createBlueprintIcon(192);

        const appleLink = document.createElement('link');
        appleLink.rel = 'apple-touch-icon';
        appleLink.sizes = '180x180';
        appleLink.href = icon180;
        document.head.appendChild(appleLink);

        const favLink = document.createElement('link');
        favLink.rel = 'icon';
        favLink.type = 'image/png';
        favLink.sizes = '192x192';
        favLink.href = icon192;
        document.head.appendChild(favLink);
      } catch (e) {}
    })();
  </script>

  <style>
    :root {
      --bg: #f1f5f9;
      --surface: #ffffff;
      --primary: #0f172a;
      --accent: #2563eb;
      --accent-dark: #1d4ed8;
      --emerald: #059669;
      --amber: #d97706;
      --danger: #dc2626;
      --text: #0f172a;
      --muted: #475569;
      --border: #cbd5e1;
      --radius: 16px;
    }

    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background-color: var(--bg);
      color: var(--text);
      padding-bottom: calc(112px + env(safe-area-inset-bottom));
      line-height: 1.4;
      overflow-x: hidden;
    }

    /* ===================================================================== */
    /* CABECERA                                                              */
    /* ===================================================================== */
    header {
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
      color: #ffffff;
      padding: calc(14px + env(safe-area-inset-top)) 16px 16px;
      border-bottom-left-radius: 22px;
      border-bottom-right-radius: 22px;
      box-shadow: 0 4px 16px rgba(15, 23, 42, 0.25);
      position: sticky;
      top: 0;
      z-index: 30;
    }

    .header-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      max-width: 1120px;
      margin: 0 auto;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 11px;
      min-width: 0;
    }

    .brand-badge {
      width: 42px;
      height: 42px;
      border-radius: 13px;
      background: rgba(255, 255, 255, 0.14);
      border: 1px solid rgba(255, 255, 255, 0.25);
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .brand h1 {
      margin: 0;
      font-size: 1.02rem;
      font-weight: 800;
      letter-spacing: -0.01em;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .brand-sub {
      margin: 2px 0 0;
      font-size: 0.74rem;
      color: #cbd5e1;
      font-weight: 600;
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }

    .net-pill {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 2px 8px;
      border-radius: 999px;
      font-size: 0.68rem;
      font-weight: 800;
      cursor: pointer;
      border: 1px solid rgba(255, 255, 255, 0.25);
      background: rgba(16, 185, 129, 0.22);
      color: #a7f3d0;
    }

    .net-pill.offline {
      background: rgba(245, 158, 11, 0.28);
      color: #fde68a;
      border-color: rgba(251, 191, 36, 0.5);
    }

    .net-dot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: #34d399;
    }

    .net-pill.offline .net-dot {
      background: #fbbf24;
    }

    .header-actions {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-shrink: 0;
    }

    .btn-header-install {
      background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
      color: #ffffff;
      border: 1px solid rgba(255, 255, 255, 0.35);
      border-radius: 11px;
      padding: 8px 10px;
      min-height: 40px;
      font-size: 0.76rem;
      font-weight: 800;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      box-shadow: 0 3px 10px rgba(217, 119, 6, 0.35);
    }

    .btn-header-reset {
      background: rgba(255, 255, 255, 0.14);
      color: #ffffff;
      border: 1px solid rgba(255, 255, 255, 0.28);
      border-radius: 11px;
      padding: 8px 10px;
      min-height: 40px;
      font-size: 0.76rem;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }

    @media (max-width: 420px) {
      .btn-header-install span {
        display: none;
      }
    }

    /* ===================================================================== */
    /* PESTAÑAS DE NAVEGACIÓN (REPORTE ACTUAL / HISTORIAL)                   */
    /* ===================================================================== */
    .tabs-bar {
      max-width: 1120px;
      margin: 12px auto 0;
      padding: 0 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      flex-wrap: wrap;
    }

    .tabs-pill {
      display: grid;
      grid-template-columns: 1fr 1fr;
      background: #e2e8f0;
      padding: 4px;
      border-radius: 14px;
      gap: 4px;
      flex: 1;
      max-width: 440px;
    }

    .tab-btn {
      border: none;
      background: transparent;
      color: #475569;
      font-weight: 800;
      font-size: 0.85rem;
      min-height: 42px;
      padding: 8px 12px;
      border-radius: 11px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: all 0.15s;
    }

    .tab-btn.active {
      background: #ffffff;
      color: #0f172a;
      box-shadow: 0 2px 6px rgba(15, 23, 42, 0.08);
    }

    .btn-backup-pill {
      border: 1.5px solid #cbd5e1;
      background: #ffffff;
      color: #1e293b;
      font-weight: 700;
      font-size: 0.8rem;
      min-height: 42px;
      padding: 8px 12px;
      border-radius: 12px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    /* ===================================================================== */
    /* LAYOUT PRINCIPAL RESPONSIVE (MÓVIL 1 COLUMNA / TABLET 2 COLUMNAS)     */
    /* ===================================================================== */
    main {
      max-width: 1120px;
      margin: 0 auto;
      padding: 14px;
    }

    .workspace-grid {
      display: grid;
      grid-template-columns: 1fr;
      gap: 14px;
      align-items: start;
    }

    @media (min-width: 768px) {
      .workspace-grid {
        grid-template-columns: 380px 1fr;
        gap: 18px;
      }

      .sidebar-panel {
        position: sticky;
        top: calc(88px + env(safe-area-inset-top));
      }
    }

    @media (min-width: 1024px) {
      .workspace-grid {
        grid-template-columns: 410px 1fr;
        gap: 22px;
      }
    }

    .card {
      background: var(--surface);
      border-radius: var(--radius);
      padding: 16px;
      border: 1.5px solid #e2e8f0;
      box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
      margin-bottom: 14px;
    }

    .section-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 12px;
      gap: 8px;
    }

    .section-title {
      font-size: 0.9rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: #1e293b;
      margin: 0;
      display: flex;
      align-items: center;
      gap: 7px;
    }

    .date-pill {
      background: #eff6ff;
      color: #1d4ed8;
      border: 1px solid #bfdbfe;
      font-size: 0.76rem;
      font-weight: 700;
      padding: 4px 10px;
      border-radius: 999px;
      white-space: nowrap;
    }

    .field {
      margin-bottom: 12px;
    }

    .field:last-child {
      margin-bottom: 0;
    }

    label {
      display: block;
      font-size: 0.82rem;
      font-weight: 700;
      color: #334155;
      margin-bottom: 5px;
    }

    .input-row {
      display: flex;
      gap: 8px;
      align-items: stretch;
    }

    input[type="text"],
    input[type="email"],
    input[type="date"],
    select,
    textarea {
      width: 100%;
      min-height: 44px;
      padding: 10px 13px;
      border: 2px solid var(--border);
      border-radius: 12px;
      font-size: 16px;
      font-weight: 600;
      color: var(--text);
      background: #f8fafc;
      font-family: inherit;
      transition: border-color 0.15s, background 0.15s;
    }

    input[type="date"] {
      display: block;
      -webkit-appearance: none;
      appearance: none;
      background-color: #eff6ff;
      border-color: #bfdbfe;
      color: #0f172a;
      font-weight: 700;
    }

    input:focus,
    select:focus,
    textarea:focus {
      outline: none;
      border-color: var(--accent);
      background: #ffffff;
    }

    input[readonly] {
      background: #eef2ff;
      border-color: #c7d2fe;
      color: #1e3a8a;
      font-weight: 700;
    }

    .btn-inline {
      min-height: 44px;
      padding: 0 14px;
      border-radius: 12px;
      border: 2px solid var(--border);
      background: #ffffff;
      color: var(--text);
      font-weight: 700;
      font-size: 0.84rem;
      cursor: pointer;
      white-space: nowrap;
      flex-shrink: 0;
    }

    /* Botones principales de captura en campo */
    .capture-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
      margin-bottom: 14px;
      position: relative;
    }

    .file-input-accessible {
      position: absolute;
      width: 1px;
      height: 1px;
      padding: 0;
      margin: -1px;
      overflow: hidden;
      clip: rect(0, 0, 0, 0);
      white-space: nowrap;
      border: 0;
      opacity: 0;
      pointer-events: none;
    }

    .btn-capture {
      border: none;
      border-radius: 16px;
      padding: 14px 8px;
      font-size: 0.84rem;
      font-weight: 800;
      color: #ffffff;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 7px;
      text-align: center;
      box-shadow: 0 4px 12px rgba(15, 23, 42, 0.14);
      transition: transform 0.1s;
      min-height: 92px;
      margin-bottom: 0;
      user-select: none;
    }

    .btn-capture:active {
      transform: scale(0.97);
    }

    .btn-photo {
      background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
    }

    .btn-gallery {
      background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%);
    }

    .btn-note {
      background: linear-gradient(135deg, #0f172a 0%, #334155 100%);
    }

    /* Timeline / Hilo cronológico del reporte */
    .timeline-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin: 2px 2px 12px;
    }

    .count-badge {
      background: #0f172a;
      color: #ffffff;
      font-size: 0.78rem;
      font-weight: 800;
      padding: 4px 11px;
      border-radius: 999px;
    }

    .timeline-list {
      display: grid;
      grid-template-columns: 1fr;
      gap: 12px;
    }

    @media (min-width: 960px) {
      .timeline-list {
        grid-template-columns: repeat(2, 1fr);
        gap: 14px;
      }
    }

    .empty-state {
      grid-column: 1 / -1;
      background: #ffffff;
      border: 2px dashed #cbd5e1;
      border-radius: 18px;
      padding: 36px 20px;
      text-align: center;
      color: var(--muted);
    }

    .empty-state p {
      margin: 8px 0 0;
      font-size: 0.9rem;
      font-weight: 600;
    }

    .entry-card {
      background: #ffffff;
      border-radius: 16px;
      border: 1.5px solid #cbd5e1;
      padding: 14px;
      box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    .entry-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 10px;
      flex-wrap: wrap;
    }

    .entry-meta {
      display: flex;
      align-items: center;
      gap: 7px;
      flex-wrap: wrap;
    }

    .entry-num {
      width: 28px;
      height: 28px;
      border-radius: 9px;
      background: #0f172a;
      color: #ffffff;
      font-size: 0.85rem;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .entry-type {
      font-size: 0.74rem;
      font-weight: 800;
      text-transform: uppercase;
      padding: 3px 8px;
      border-radius: 7px;
    }

    .type-photo {
      background: #dbeafe;
      color: #1e40af;
    }

    .type-note {
      background: #fef3c7;
      color: #92400e;
    }

    .entry-time {
      font-size: 0.76rem;
      font-weight: 700;
      color: #64748b;
    }

    .entry-actions {
      display: flex;
      gap: 6px;
    }

    .btn-icon-sm {
      border: 1.5px solid #cbd5e1;
      background: #f8fafc;
      color: #1e293b;
      border-radius: 10px;
      min-height: 36px;
      padding: 6px 10px;
      font-size: 0.78rem;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }

    .btn-icon-danger {
      border-color: #fecaca;
      background: #fef2f2;
      color: #b91c1c;
    }

    .tags-row {
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
      margin-bottom: 9px;
    }

    .tag-chip {
      font-size: 0.72rem;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 6px;
      background: #f1f5f9;
      color: #334155;
      border: 1px solid #cbd5e1;
    }

    .tag-chip.system {
      background: #e0e7ff;
      color: #1e3a8a;
      border-color: #c7d2fe;
    }

    .tag-chip.req {
      background: #fef3c7;
      color: #92400e;
      border-color: #fde68a;
    }

    .entry-img-wrap {
      border-radius: 12px;
      overflow: hidden;
      border: 1.5px solid #e2e8f0;
      background: #0f172a;
      margin-bottom: 10px;
    }

    .entry-img-wrap img {
      width: 100%;
      max-height: 290px;
      object-fit: contain;
      display: block;
      margin: 0 auto;
    }

    .entry-text {
      font-size: 0.95rem;
      font-weight: 500;
      color: #0f172a;
      background: #f8fafc;
      padding: 10px 12px;
      border-radius: 11px;
      border-left: 4px solid var(--accent);
      white-space: pre-wrap;
      word-break: break-word;
    }

    .entry-text.empty-caption {
      color: #64748b;
      font-style: italic;
      border-left-color: #cbd5e1;
    }

    /* ===================================================================== */
    /* HISTORIAL DE VISITAS                                                  */
    /* ===================================================================== */
    .history-grid {
      display: grid;
      grid-template-columns: 1fr;
      gap: 12px;
    }

    @media (min-width: 768px) {
      .history-grid {
        grid-template-columns: repeat(2, 1fr);
        gap: 14px;
      }
    }

    .history-card {
      background: #ffffff;
      border: 1.5px solid #cbd5e1;
      border-radius: 16px;
      padding: 15px;
      box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 12px;
    }

    .history-actions {
      display: grid;
      grid-template-columns: 1fr 1fr auto;
      gap: 7px;
    }

    .app-footer {
      text-align: center;
      font-size: 0.74rem;
      color: #64748b;
      padding: 18px 14px 6px;
      font-weight: 600;
    }

    /* ===================================================================== */
    /* BARRA INFERIOR FIJA DE GENERACIÓN WORD                                */
    /* ===================================================================== */
    .bottom-bar {
      position: fixed;
      bottom: 0;
      left: 0;
      right: 0;
      background: #ffffff;
      border-top: 2px solid #e2e8f0;
      padding: 10px 14px calc(10px + env(safe-area-inset-bottom));
      z-index: 35;
      box-shadow: 0 -4px 16px rgba(15, 23, 42, 0.08);
    }

    .bottom-bar-inner {
      max-width: 1120px;
      margin: 0 auto;
      display: grid;
      grid-template-columns: 1fr auto;
      gap: 10px;
    }

    @media (min-width: 768px) {
      .bottom-bar-inner {
        max-width: 740px;
      }
    }

    .btn-send-word {
      background: linear-gradient(135deg, #1d4ed8 0%, #1e3a8a 100%);
      color: #ffffff;
      border: none;
      border-radius: 14px;
      min-height: 48px;
      padding: 12px 16px;
      font-size: 0.96rem;
      font-weight: 800;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 9px;
      box-shadow: 0 4px 12px rgba(29, 78, 216, 0.3);
    }

    .btn-send-word:active {
      transform: scale(0.98);
    }

    .btn-archive {
      background: #f1f5f9;
      color: #0f172a;
      border: 2px solid #cbd5e1;
      border-radius: 14px;
      min-height: 48px;
      padding: 0 14px;
      font-size: 0.82rem;
      font-weight: 800;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 2px;
    }

    /* ===================================================================== */
    /* EDITOR TÁCTIL DE PANTALLA COMPLETA (MÓVIL + SPLIT-VIEW TABLET)        */
    /* ===================================================================== */
    .editor-overlay {
      position: fixed;
      inset: 0;
      background: #090d16;
      color: #ffffff;
      z-index: 100;
      display: none;
      flex-direction: column;
      height: 100dvh;
      overflow: hidden;
    }

    .editor-overlay.open {
      display: flex;
    }

    .editor-topbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: calc(10px + env(safe-area-inset-top)) 14px 10px;
      background: #0f172a;
      border-bottom: 1px solid #1e293b;
      gap: 8px;
      flex-shrink: 0;
    }

    .editor-topbar-actions {
      display: flex;
      gap: 6px;
    }

    .ed-btn {
      border: 1px solid #334155;
      background: #1e293b;
      color: #ffffff;
      border-radius: 10px;
      min-height: 40px;
      padding: 8px 12px;
      font-size: 0.82rem;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }

    .ed-btn-cancel {
      background: #3f1d1d;
      border-color: #7f1d1d;
      color: #fecaca;
    }

    .editor-workspace {
      flex: 1;
      display: flex;
      flex-direction: column;
      overflow: hidden;
      min-height: 0;
    }

    @media (min-width: 768px) {
      .editor-workspace {
        flex-direction: row;
      }
    }

    .canvas-stage {
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
      overflow: hidden;
      background: #000000;
      touch-action: none;
      padding: 8px;
      min-height: 0;
    }

    #drawCanvas {
      max-width: 100%;
      max-height: 100%;
      touch-action: none;
      border-radius: 8px;
      box-shadow: 0 0 0 1px rgba(255, 255, 255, 0.15);
    }

    .editor-controls {
      background: #0f172a;
      border-top: 1px solid #1e293b;
      padding: 10px 12px calc(10px + env(safe-area-inset-bottom));
      display: flex;
      flex-direction: column;
      gap: 9px;
      flex-shrink: 0;
      overflow-y: auto;
      max-height: 52dvh;
    }

    @media (min-width: 768px) {
      .editor-controls {
        width: 350px;
        max-height: none;
        border-top: none;
        border-left: 1px solid #1e293b;
        padding: 14px;
        justify-content: space-between;
      }
    }

    .tools-row {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 6px;
    }

    .tool-btn {
      background: #1e293b;
      border: 2px solid transparent;
      color: #cbd5e1;
      border-radius: 11px;
      padding: 8px 4px;
      min-height: 44px;
      font-size: 0.74rem;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 3px;
    }

    .tool-btn.active {
      background: #1d4ed8;
      border-color: #93c5fd;
      color: #ffffff;
    }

    .style-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .color-palette {
      display: flex;
      gap: 8px;
      align-items: center;
    }

    .color-dot {
      width: 30px;
      height: 30px;
      border-radius: 50%;
      border: 3px solid transparent;
      cursor: pointer;
      padding: 0;
    }

    .color-dot.active {
      border-color: #ffffff;
      transform: scale(1.12);
      box-shadow: 0 0 0 2px #0f172a, 0 0 0 4px #38bdf8;
    }

    .stroke-sizes {
      display: flex;
      gap: 6px;
      align-items: center;
    }

    .size-btn {
      width: 34px;
      height: 32px;
      border-radius: 9px;
      border: 1.5px solid #334155;
      background: #1e293b;
      color: #ffffff;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
    }

    .size-btn.active {
      border-color: #38bdf8;
      background: #0284c7;
    }

    .dark-select {
      background: #1e293b !important;
      border: 1.5px solid #334155 !important;
      color: #ffffff !important;
      padding: 9px 11px !important;
      font-size: 16px !important;
      border-radius: 10px !important;
    }

    .req-chips {
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
    }

    .req-chip-btn {
      background: #1e293b;
      border: 1px solid #334155;
      color: #cbd5e1;
      border-radius: 8px;
      padding: 6px 9px;
      font-size: 0.74rem;
      font-weight: 700;
      cursor: pointer;
    }

    .req-chip-btn.selected {
      background: #d97706;
      border-color: #fbbf24;
      color: #ffffff;
    }

    .voice-input-group {
      display: flex;
      gap: 6px;
      align-items: stretch;
    }

    .voice-input-group input {
      background: #1e293b;
      border: 1.5px solid #334155;
      color: #ffffff;
      padding: 10px 12px;
      font-size: 16px;
      border-radius: 11px;
    }

    .voice-input-group input::placeholder {
      color: #94a3b8;
    }

    .btn-mic {
      width: 46px;
      min-height: 44px;
      border-radius: 11px;
      border: 1.5px solid #334155;
      background: #1e293b;
      color: #38bdf8;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      flex-shrink: 0;
    }

    .btn-mic.light {
      background: #eff6ff;
      border-color: #bfdbfe;
      color: #1d4ed8;
      width: 48px;
    }

    .btn-mic.listening {
      background: #dc2626 !important;
      border-color: #fca5a5 !important;
      color: #ffffff !important;
      animation: pulseMic 1s infinite;
    }

    @keyframes pulseMic {
      0%, 100% { transform: scale(1); }
      50% { transform: scale(1.06); }
    }

    .btn-save-photo {
      width: 100%;
      min-height: 48px;
      background: #10b981;
      color: #064e3b;
      border: none;
      border-radius: 12px;
      padding: 13px 16px;
      font-size: 0.96rem;
      font-weight: 800;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
    }

    /* ===================================================================== */
    /* MODALES AUXILIARES                                                    */
    /* ===================================================================== */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.72);
      display: none;
      align-items: flex-end;
      justify-content: center;
      z-index: 120;
      padding: 12px;
    }

    @media (min-width: 560px) {
      .modal-backdrop {
        align-items: center;
      }
    }

    .modal-backdrop.open {
      display: flex;
    }

    .modal-card {
      background: #ffffff;
      color: var(--text);
      width: 100%;
      max-width: 540px;
      border-radius: 20px;
      padding: 18px;
      box-shadow: 0 20px 35px rgba(0, 0, 0, 0.35);
      max-height: 90dvh;
      overflow-y: auto;
    }

    .modal-card h3 {
      margin: 0 0 10px;
      font-size: 1.05rem;
      font-weight: 800;
    }

    .modal-actions {
      display: flex;
      gap: 8px;
      margin-top: 14px;
    }

    .modal-actions button {
      flex: 1;
      min-height: 46px;
      padding: 12px;
      border-radius: 12px;
      font-size: 0.94rem;
      font-weight: 700;
      cursor: pointer;
      border: none;
    }

    .btn-modal-cancel {
      background: #e2e8f0;
      color: #334155;
    }

    .btn-modal-ok {
      background: var(--accent);
      color: #ffffff;
    }

    .btn-modal-danger {
      background: var(--danger);
      color: #ffffff;
    }

    .install-steps {
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin: 12px 0 4px;
    }

    .install-step {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      background: #f8fafc;
      border: 1.5px solid #e2e8f0;
      border-radius: 12px;
      padding: 11px 12px;
      font-size: 0.88rem;
      color: #1e293b;
    }

    .install-step-num {
      width: 24px;
      height: 24px;
      border-radius: 50%;
      background: #1d4ed8;
      color: #ffffff;
      font-size: 0.8rem;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .status-box {
      background: #f8fafc;
      border: 1.5px solid #cbd5e1;
      border-radius: 12px;
      padding: 12px;
      margin-bottom: 12px;
      font-size: 0.86rem;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .toast {
      position: fixed;
      top: calc(82px + env(safe-area-inset-top));
      left: 50%;
      transform: translateX(-50%) translateY(-12px);
      background: #0f172a;
      color: #ffffff;
      border: 1px solid #334155;
      padding: 10px 18px;
      border-radius: 999px;
      font-size: 0.84rem;
      font-weight: 700;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.2s, transform 0.2s;
      z-index: 200;
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.25);
      max-width: 90vw;
      text-align: center;
    }

    .toast.show {
      opacity: 1;
      transform: translateX(-50%) translateY(0);
    }

    .hidden {
      display: none !important;
    }
  </style>
</head>
<body>

  <!-- CABECERA -->
  <header>
    <div class="header-row">
      <div class="brand">
        <div class="brand-badge" aria-hidden="true">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9l-6-6z"/>
            <path d="M14 3v6h6"/>
            <path d="M8 10h3M8 14h2"/>
            <path d="M13.5 19.5l5.8-5.8a1.4 1.4 0 0 1 2 2l-5.8 5.8-2.8.8.8-2.8z" fill="#fbbf24" stroke="#ffffff" stroke-width="1.6"/>
          </svg>
        </div>
        <div style="min-width:0;">
          <h1>Reporte de Visita en Campo</h1>
          <div class="brand-sub">
            <span>Word offline</span>
            <button type="button" class="net-pill" id="btnNetStatusPill" title="Ver estado offline y respaldos">
              <span class="net-dot"></span>
              <span id="netStatusLabel">En línea</span>
            </button>
          </div>
        </div>
      </div>
      <div class="header-actions">
        <button type="button" class="btn-header-install" id="btnInstallApp" title="Instalar aplicación">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>
            <polyline points="7 10 12 15 17 10"/>
            <line x1="12" y1="15" x2="12" y2="3"/>
          </svg>
          <span>Instalar</span>
        </button>
        <button type="button" class="btn-header-reset" id="btnNewReport" title="Limpiar reporte actual">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4">
            <path d="M12 5v14M5 12h14"/>
          </svg>
          <span>Nuevo</span>
        </button>
      </div>
    </div>
  </header>

  <!-- NAVEGACIÓN DE PESTAÑAS -->
  <div class="tabs-bar">
    <div class="tabs-pill">
      <button type="button" class="tab-btn active" id="tabBtnCurrent">
        <span>Reporte Actual</span>
      </button>
      <button type="button" class="tab-btn" id="tabBtnHistory">
        <span>Historial</span>
        <span id="historyBadgeCount" style="background:#cbd5e1;color:#0f172a;padding:1px 7px;border-radius:999px;font-size:0.74rem;">0</span>
      </button>
    </div>
    <button type="button" class="btn-backup-pill" id="btnOpenOfflineModal" title="Estado Offline y Respaldo JSON">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/>
        <polyline points="17 21 17 13 7 13 7 21"/>
        <polyline points="7 3 7 8 15 8"/>
      </svg>
      <span>Offline / Respaldo</span>
    </button>
  </div>

  <!-- VISTA 1: REPORTE ACTUAL -->
  <main id="viewCurrent">
    <div class="workspace-grid">
      <!-- Columna izquierda: Datos + Botones de captura -->
      <div class="sidebar-panel">
        <section class="card">
          <div class="section-header">
            <h2 class="section-title">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#2563eb" stroke-width="2.3">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                <polyline points="14 2 14 8 20 8"/>
              </svg>
              Datos del Reporte
            </h2>
          </div>

          <div class="field">
            <label for="inputReportDate">Fecha de la visita</label>
            <input type="date" id="inputReportDate" />
          </div>

          <div class="field">
            <label for="inputEmail">Correo Destino (se guarda automáticamente)</label>
            <div class="input-row">
              <input type="email" id="inputEmail" placeholder="ingenieria@empresa.com" autocomplete="email" />
              <button type="button" class="btn-inline hidden" id="btnToggleEditEmail">Editar</button>
            </div>
          </div>

          <div class="field">
            <label for="inputSiteTitle">Título / Cliente / Sitio de la visita</label>
            <input type="text" id="inputSiteTitle" placeholder="Ej. Planta Alajuela - Levantamiento CCTV" />
          </div>

          <div class="field">
            <label for="inputAuthor">Responsable del levantamiento</label>
            <input type="text" id="inputAuthor" placeholder="Ej. Ing. Carlos Méndez" />
          </div>
        </section>

        <section class="capture-grid">
          <label for="inputCamera" class="btn-capture btn-photo" role="button" tabindex="0">
            <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/>
              <circle cx="12" cy="13" r="4"/>
            </svg>
            <span>Tomar Foto</span>
          </label>
          <input type="file" id="inputCamera" accept="image/*" capture="environment" class="file-input-accessible" />

          <label for="inputGallery" class="btn-capture btn-gallery" role="button" tabindex="0">
            <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <rect x="3" y="3" width="18" height="18" rx="3"/>
              <circle cx="8.5" cy="8.5" r="1.5"/>
              <polyline points="21 15 16 10 5 21"/>
            </svg>
            <span>Galería</span>
          </label>
          <input type="file" id="inputGallery" accept="image/*" class="file-input-accessible" />

          <button type="button" class="btn-capture btn-note" id="btnAddTextNote">
            <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/>
              <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/>
            </svg>
            <span>Nota Texto</span>
          </button>
        </section>
      </div>

      <!-- Columna derecha: Secuencia cronológica de hallazgos -->
      <div>
        <div class="timeline-header">
          <h2 class="section-title">Secuencia del Reporte</h2>
          <span class="count-badge" id="itemsCounter">0 registros</span>
        </div>

        <div class="timeline-list" id="timelineContainer"></div>
      </div>
    </div>

    <div class="app-footer">
      Reporte de Visita en Campo • v2.2 (PWA Offline + IndexedDB)
    </div>
  </main>

  <!-- VISTA 2: HISTORIAL DE VISITAS GUARDADAS -->
  <main id="viewHistory" class="hidden">
    <div class="timeline-header">
      <h2 class="section-title">Visitas Guardadas en el Dispositivo</h2>
      <span class="count-badge" id="historyTotalLabel">0 visitas</span>
    </div>
    <div class="history-grid" id="historyContainer"></div>
    <div class="app-footer">
      Reporte de Visita en Campo • v2.2 (PWA Offline + IndexedDB)
    </div>
  </main>

  <!-- BARRA INFERIOR FIJA DE GENERACIÓN WORD Y ARCHIVO -->
  <div class="bottom-bar" id="bottomBarCurrent">
    <div class="bottom-bar-inner">
      <button type="button" class="btn-send-word" id="btnGenerateWord">
        <svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
          <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
          <polyline points="14 2 14 8 20 8"/>
          <line x1="16" y1="13" x2="8" y2="13"/>
          <line x1="16" y1="17" x2="8" y2="17"/>
        </svg>
        <span>Generar Word (.docx)</span>
      </button>

      <button type="button" class="btn-archive" id="btnArchiveCurrent" title="Guardar visita en historial">
        <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <polyline points="21 8 21 21 3 21 3 8"/>
          <rect x="1" y="3" width="22" height="5"/>
          <line x1="10" y1="12" x2="14" y2="12"/>
        </svg>
        <span>Guardar</span>
      </button>
    </div>
  </div>

  <!-- ========================================================= -->
  <!-- EDITOR TÁCTIL LIMPIO SOBRE CANVAS (MÓVIL + SPLIT TABLET)  -->
  <!-- ========================================================= -->
  <div class="editor-overlay" id="photoEditorModal">
    <div class="editor-topbar">
      <button type="button" class="ed-btn ed-btn-cancel" id="btnEditorCancel">
        ✕ Cancelar
      </button>
      <div class="editor-topbar-actions">
        <button type="button" class="ed-btn" id="btnEditorUndo">
          ↩ Deshacer
        </button>
        <button type="button" class="ed-btn" id="btnEditorClear">
          🗑 Limpiar
        </button>
      </div>
    </div>

    <div class="editor-workspace">
      <div class="canvas-stage" id="canvasStage">
        <canvas id="drawCanvas"></canvas>
      </div>

      <div class="editor-controls">
        <div style="display:flex;flex-direction:column;gap:9px;">
          <div class="tools-row" id="toolSelector">
            <button type="button" class="tool-btn active" data-tool="pen">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M12 19l7-7 3 3-7 7-3-3z"/><path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z"/></svg>
              <span>Lápiz</span>
            </button>
            <button type="button" class="tool-btn" data-tool="arrow">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><line x1="5" y1="19" x2="19" y2="5"/><polyline points="9 5 19 5 19 15"/></svg>
              <span>Flecha</span>
            </button>
            <button type="button" class="tool-btn" data-tool="circle">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="12" r="9"/></svg>
              <span>Círculo</span>
            </button>
            <button type="button" class="tool-btn" data-tool="rect">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="4" y="4" width="16" height="16" rx="2"/></svg>
              <span>Cuadro</span>
            </button>
          </div>

          <div class="style-row">
            <div class="color-palette" id="colorPalette">
              <button type="button" class="color-dot active" data-color="#ef4444" style="background:#ef4444;" aria-label="Rojo"></button>
              <button type="button" class="color-dot" data-color="#facc15" style="background:#facc15;" aria-label="Amarillo"></button>
              <button type="button" class="color-dot" data-color="#22c55e" style="background:#22c55e;" aria-label="Verde neón"></button>
              <button type="button" class="color-dot" data-color="#38bdf8" style="background:#38bdf8;" aria-label="Azul"></button>
              <button type="button" class="color-dot" data-color="#ffffff" style="background:#ffffff;" aria-label="Blanco"></button>
            </div>

            <div class="stroke-sizes" id="strokeSelector">
              <button type="button" class="size-btn" data-size="4" title="Trazo fino">
                <span style="width:6px;height:6px;border-radius:50%;background:#fff;display:block;"></span>
              </button>
              <button type="button" class="size-btn active" data-size="8" title="Trazo medio">
                <span style="width:11px;height:11px;border-radius:50%;background:#fff;display:block;"></span>
              </button>
              <button type="button" class="size-btn" data-size="14" title="Trazo grueso">
                <span style="width:16px;height:16px;border-radius:50%;background:#fff;display:block;"></span>
              </button>
            </div>
          </div>

          <div>
            <select id="photoSystemSelect" class="dark-select" aria-label="Especialidad">
              <option value="">Especialidad (Opcional)...</option>
              <option value="CCTV">CCTV / Videovigilancia</option>
              <option value="Control de Acceso">Control de Acceso</option>
              <option value="Detección de Incendio">Detección de Incendio</option>
              <option value="Intrusión">Intrusión / Alarmas</option>
              <option value="BMS / HVAC">BMS / Automatización</option>
              <option value="Canalización / Red">Canalización / Red / Eléctrico</option>
            </select>
          </div>

          <div class="req-chips" id="photoReqChips">
            <button type="button" class="req-chip-btn" data-req="Punto nuevo">Punto nuevo</button>
            <button type="button" class="req-chip-btn" data-req="Reemplazo">Reemplazo</button>
            <button type="button" class="req-chip-btn" data-req="Requiere ducto/tubería">Requiere ducto</button>
            <button type="button" class="req-chip-btn" data-req="Requiere punto eléctrico">Punto eléctrico</button>
            <button type="button" class="req-chip-btn" data-req="Altura > 3.5m">Altura &gt; 3.5m</button>
          </div>
        </div>

        <div style="display:flex;flex-direction:column;gap:9px;">
          <div class="voice-input-group">
            <input type="text" id="photoCaptionInput" placeholder="Nota o descripción de esta foto..." />
            <button type="button" class="btn-mic" id="btnMicPhoto" title="Dictar por voz">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/>
                <path d="M19 10v2a7 7 0 0 1-14 0v-2"/>
                <line x1="12" y1="19" x2="12" y2="23"/>
                <line x1="8" y1="23" x2="16" y2="23"/>
              </svg>
            </button>
          </div>

          <button type="button" class="btn-save-photo" id="btnEditorSave">
            ✓ Guardar Foto en Reporte
          </button>
        </div>
      </div>
    </div>
  </div>

  <!-- ========================================================= -->
  <!-- MODALES AUXILIARES                                        -->
  <!-- ========================================================= -->
  <div class="modal-backdrop" id="noteModal">
    <div class="modal-card">
      <h3 id="noteModalTitle">Agregar Nota de Texto</h3>

      <div class="field">
        <label for="noteSystemSelect">Especialidad</label>
        <select id="noteSystemSelect">
          <option value="">General / Sin especificar</option>
          <option value="CCTV">CCTV / Videovigilancia</option>
          <option value="Control de Acceso">Control de Acceso</option>
          <option value="Detección de Incendio">Detección de Incendio</option>
          <option value="Intrusión">Intrusión / Alarmas</option>
          <option value="BMS / HVAC">BMS / Automatización</option>
          <option value="Canalización / Red">Canalización / Red / Eléctrico</option>
        </select>
      </div>

      <div class="field">
        <label>Requerimientos</label>
        <div class="req-chips" id="noteReqChips">
          <button type="button" class="req-chip-btn" style="background:#f1f5f9;color:#334155;border-color:#cbd5e1;" data-req="Punto nuevo">Punto nuevo</button>
          <button type="button" class="req-chip-btn" style="background:#f1f5f9;color:#334155;border-color:#cbd5e1;" data-req="Reemplazo">Reemplazo</button>
          <button type="button" class="req-chip-btn" style="background:#f1f5f9;color:#334155;border-color:#cbd5e1;" data-req="Requiere ducto/tubería">Requiere ducto</button>
          <button type="button" class="req-chip-btn" style="background:#f1f5f9;color:#334155;border-color:#cbd5e1;" data-req="Requiere punto eléctrico">Punto eléctrico</button>
          <button type="button" class="req-chip-btn" style="background:#f1f5f9;color:#334155;border-color:#cbd5e1;" data-req="Altura > 3.5m">Altura &gt; 3.5m</button>
        </div>
      </div>

      <div class="field">
        <label for="noteModalTextarea">Observación / Nota</label>
        <div style="display:flex;gap:8px;align-items:stretch;">
          <textarea id="noteModalTextarea" rows="4" placeholder="Escribe o dicta con el micrófono la observación..."></textarea>
          <button type="button" class="btn-mic light" id="btnMicNote" title="Dictar por voz">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/>
              <path d="M19 10v2a7 7 0 0 1-14 0v-2"/>
              <line x1="12" y1="19" x2="12" y2="23"/>
              <line x1="8" y1="23" x2="16" y2="23"/>
            </svg>
          </button>
        </div>
      </div>

      <div class="modal-actions">
        <button type="button" class="btn-modal-cancel" id="btnNoteModalCancel">Cancelar</button>
        <button type="button" class="btn-modal-ok" id="btnNoteModalSave">Guardar</button>
      </div>
    </div>
  </div>

  <!-- Modal: Confirmación -->
  <div class="modal-backdrop" id="confirmModal">
    <div class="modal-card">
      <h3 id="confirmModalTitle">Confirmar</h3>
      <p id="confirmModalMessage" style="margin:0;color:#475569;font-size:0.94rem;"></p>
      <div class="modal-actions">
        <button type="button" class="btn-modal-cancel" id="btnConfirmCancel">Cancelar</button>
        <button type="button" class="btn-modal-danger" id="btnConfirmOk">Confirmar</button>
      </div>
    </div>
  </div>

  <!-- Modal: Respaldo si Web Share con archivo .docx no está disponible o sin internet -->
  <div class="modal-backdrop" id="wordFallbackModal">
    <div class="modal-card">
      <h3>Archivo Word (.docx) Guardado</h3>
      <p id="wordFallbackMessage" style="margin:0 0 12px;color:#334155;font-size:0.92rem;line-height:1.45;">
        Archivo guardado en Descargas. Adjúntalo con el ícono del clip en tu correo.
      </p>
      <div style="display:flex;flex-direction:column;gap:9px;">
        <button type="button" id="btnFallbackDownloadDoc" style="min-height:46px;padding:12px;border-radius:12px;border:none;background:#1d4ed8;color:#fff;font-weight:800;font-size:0.95rem;cursor:pointer;">
          Volver a descargar (.docx)
        </button>
        <button type="button" id="btnFallbackMailto" style="min-height:46px;padding:12px;border-radius:12px;border:none;background:#059669;color:#fff;font-weight:800;font-size:0.95rem;cursor:pointer;">
          Abrir App de Correo (mailto)
        </button>
        <button type="button" class="btn-modal-cancel" id="btnFallbackClose" style="min-height:44px;padding:12px;border-radius:12px;border:none;font-weight:700;cursor:pointer;">
          Cerrar
        </button>
      </div>
    </div>
  </div>

  <!-- Modal: Instrucciones de instalación manual -->
  <div class="modal-backdrop" id="installHelpModal">
    <div class="modal-card">
      <h3>Instalar "Reporte Campo"</h3>
      <p style="margin:0;color:#475569;font-size:0.88rem;">
        Instala esta aplicación en tu teléfono Android o iPhone para abrirla como app independiente con su propio ícono:
      </p>
      <div class="install-steps">
        <div class="install-step">
          <span class="install-step-num">1</span>
          <div>
            En <strong>Android (Chrome)</strong>: abre el menú <strong>(⋮)</strong> arriba a la derecha y selecciona <strong>"Instalar aplicación"</strong> o <strong>"Agregar a pantalla principal"</strong>.
          </div>
        </div>
        <div class="install-step">
          <span class="install-step-num">2</span>
          <div>
            En <strong>iPhone / iPad (Safari)</strong>: toca el ícono <strong>Compartir (□↑)</strong> y elige <strong>"Agregar a inicio"</strong>.
          </div>
        </div>
      </div>
      <div class="modal-actions">
        <button type="button" class="btn-modal-ok" id="btnInstallHelpClose">Entendido</button>
      </div>
    </div>
  </div>

  <!-- Modal: Estado Offline PWA y Respaldo JSON -->
  <div class="modal-backdrop" id="pwaOfflineModal">
    <div class="modal-card">
      <h3>Estado Offline y Respaldo</h3>
      <div class="status-box">
        <div><strong>Conexión actual:</strong> <span id="pwaNetStatusText">Verificando...</span></div>
        <div><strong>Motor Offline (Service Worker):</strong> <span id="pwaSwStatusText">Verificando...</span></div>
        <div><strong>Almacenamiento local:</strong> <span id="pwaStorageStatusText">IndexedDB Activo</span></div>
      </div>

      <div id="pwaSwDownloadRow" class="status-box hidden" style="background:#fffbeb;border-color:#fde68a;">
        <div style="color:#92400e;font-weight:700;">
          Para abrir la app en Android completamente sin internet desde la pantalla de inicio, sube el archivo <code>sw.js</code> en la misma carpeta que <code>index.html</code> en GitHub Pages:
        </div>
        <button type="button" id="btnDownloadSwFile" style="min-height:44px;border-radius:10px;border:none;background:#d97706;color:#fff;font-weight:800;font-size:0.88rem;cursor:pointer;">
          Descargar sw.js para GitHub
        </button>
      </div>

      <div style="display:flex;flex-direction:column;gap:8px;">
        <button type="button" id="btnExportJson" style="min-height:46px;border-radius:12px;border:none;background:#0f172a;color:#fff;font-weight:800;font-size:0.92rem;cursor:pointer;">
          Exportar Respaldo Completo (.json)
        </button>
        <label for="inputImportJson" style="min-height:46px;border-radius:12px;border:2px solid #cbd5e1;background:#f8fafc;color:#0f172a;font-weight:800;font-size:0.92rem;cursor:pointer;display:flex;align-items:center;justify-content:center;margin:0;">
          Restaurar Respaldo (.json)
        </label>
        <input type="file" id="inputImportJson" accept=".json,application/json" class="file-input-accessible" />
      </div>

      <div class="modal-actions">
        <button type="button" class="btn-modal-cancel" id="btnPwaOfflineClose">Cerrar</button>
      </div>
    </div>
  </div>

  <div class="toast" id="toast"></div>

  <script>
    /* ===================================================================== */
    /* CONSTANTES, ALMACENAMIENTO INDEXEDDB + MIGRACIÓN DESDE LOCALSTORAGE   */
    /* ===================================================================== */
    const KEYS = {
      EMAIL: 'field_report_target_email_v2',
      AUTHOR: 'field_report_author_v2',
      REPORT: 'field_report_current_v2',
      HISTORY: 'field_report_history_v2'
    };

    const IDB_NAME = 'field_report_db_v1';
    const IDB_STORE = 'kv';
    let idbInstance = null;

    function openIDB() {
      return new Promise((resolve, reject) => {
        if (idbInstance) return resolve(idbInstance);
        if (!window.indexedDB) return reject(new Error('IndexedDB no disponible'));
        const req = indexedDB.open(IDB_NAME, 1);
        req.onupgradeneeded = (e) => {
          const db = e.target.result;
          if (!db.objectStoreNames.contains(IDB_STORE)) {
            db.createObjectStore(IDB_STORE);
          }
        };
        req.onsuccess = (e) => {
          idbInstance = e.target.result;
          resolve(idbInstance);
        };
        req.onerror = () => reject(req.error);
      });
    }

    async function idbGet(key) {
      const db = await openIDB();
      return new Promise((resolve, reject) => {
        const tx = db.transaction(IDB_STORE, 'readonly');
        const req = tx.objectStore(IDB_STORE).get(key);
        req.onsuccess = () => resolve(req.result);
        req.onerror = () => reject(req.error);
      });
    }

    async function idbSet(key, val) {
      const db = await openIDB();
      return new Promise((resolve, reject) => {
        const tx = db.transaction(IDB_STORE, 'readwrite');
        const req = tx.objectStore(IDB_STORE).put(val, key);
        req.onsuccess = () => resolve(true);
        req.onerror = () => reject(req.error);
      });
    }

    let reportState = {
      id: 'rep_' + Date.now(),
      siteTitle: '',
      author: '',
      dateIso: getLocalISODate(new Date()),
      dateStr: formatFullDate(new Date()),
      items: []
    };

    let historyList = [];

    let editorState = {
      editingItemId: null,
      baseImgObj: null,
      strokes: [],
      currentStroke: null,
      isDrawing: false,
      tool: 'pen',
      color: '#ef4444',
      lineWidth: 8
    };

    let editingNoteId = null;
    let confirmCallback = null;
    let deferredInstallPrompt = null;
    let lastGeneratedDoc = null;
    let swRegistrationState = 'Verificando...';
    let swReadyOffline = false;

    /* ===================================================================== */
    /* SERVICE WORKER, ESTADO DE RED Y RESPALDO OFFLINE                      */
    /* ===================================================================== */
    const SW_SCRIPT_SOURCE = `const CACHE_NAME = 'reporte-campo-v2.2';
const ASSETS = [
  './',
  './index.html',
  './manifest.json'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS))
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;

  if (event.request.mode === 'navigate') {
    event.respondWith(
      fetch(event.request)
        .then((res) => {
          if (res && res.status === 200) {
            const copy = res.clone();
            caches.open(CACHE_NAME).then((cache) => {
              cache.put(self.registration.scope, copy.clone());
              cache.put('./index.html', copy);
            });
          }
          return res;
        })
        .catch(async () => {
          const cache = await caches.open(CACHE_NAME);
          return (
            (await cache.match(event.request, { ignoreSearch: true })) ||
            (await cache.match(self.registration.scope)) ||
            (await cache.match('./index.html')) ||
            (await cache.match('./'))
          );
        })
    );
    return;
  }

  event.respondWith(
    caches.match(event.request, { ignoreSearch: true }).then((cached) => {
      return (
        cached ||
        fetch(event.request).then((res) => {
          if (res && res.status === 200 && res.type === 'basic') {
            const copy = res.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));
          }
          return res;
        })
      );
    })
  );
});
`;

    (function setupOfflineAndSW() {
      const pill = document.getElementById('btnNetStatusPill');
      const pillLabel = document.getElementById('netStatusLabel');
      const netText = document.getElementById('pwaNetStatusText');
      const swText = document.getElementById('pwaSwStatusText');
      const swDownloadRow = document.getElementById('pwaSwDownloadRow');

      function refreshNetworkUI() {
        const online = navigator.onLine;
        pill.classList.toggle('offline', !online);
        pillLabel.textContent = online ? 'En línea' : 'Sin internet';
        netText.textContent = online ? 'En línea (con conexión)' : 'Sin internet (trabajando offline)';
      }

      window.addEventListener('online', () => {
        refreshNetworkUI();
        showToast('Conexión restaurada');
      });
      window.addEventListener('offline', () => {
        refreshNetworkUI();
        showToast('Modo sin internet: tus fotos y reportes siguen guardándose');
      });
      refreshNetworkUI();

      if ('serviceWorker' in navigator && (window.location.protocol === 'https:' || window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1')) {
        navigator.serviceWorker.register('./sw.js', { scope: './' })
          .then((reg) => {
            swReadyOffline = true;
            swRegistrationState = reg.active ? 'Activo (listo sin internet)' : 'Instalado (recarga una vez para activar caché)';
            swText.textContent = swRegistrationState;
            swDownloadRow.classList.add('hidden');
          })
          .catch(() => {
            swReadyOffline = false;
            swRegistrationState = 'No detectado (falta subir sw.js junto a index.html)';
            swText.textContent = swRegistrationState;
            swDownloadRow.classList.remove('hidden');
          });
      } else {
        swReadyOffline = false;
        swRegistrationState = 'Requiere HTTPS (GitHub Pages) + archivo sw.js';
        swText.textContent = swRegistrationState;
        swDownloadRow.classList.remove('hidden');
      }

      if (navigator.storage && navigator.storage.persist) {
        navigator.storage.persist().catch(() => {});
      }

      function openOfflineModal() {
        refreshNetworkUI();
        swText.textContent = swRegistrationState;
        if (!swReadyOffline) swDownloadRow.classList.remove('hidden');
        document.getElementById('pwaOfflineModal').classList.add('open');
      }

      pill.addEventListener('click', openOfflineModal);
      document.getElementById('btnOpenOfflineModal').addEventListener('click', openOfflineModal);
      document.getElementById('btnPwaOfflineClose').addEventListener('click', () => {
        document.getElementById('pwaOfflineModal').classList.remove('open');
      });

      document.getElementById('btnDownloadSwFile').addEventListener('click', () => {
        const blob = new Blob([SW_SCRIPT_SOURCE], { type: 'application/javascript' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'sw.js';
        a.click();
        URL.revokeObjectURL(url);
        showToast('Archivo sw.js descargado. Súbelo junto a index.html en GitHub.');
      });

      document.getElementById('btnExportJson').addEventListener('click', () => {
        const payload = {
          version: '2.2',
          exportedAt: new Date().toISOString(),
          email: localStorage.getItem(KEYS.EMAIL) || '',
          author: localStorage.getItem(KEYS.AUTHOR) || '',
          currentReport: reportState,
          history: historyList
        };
        const blob = new Blob([JSON.stringify(payload)], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `Respaldo_Reporte_Campo_${getLocalISODate(new Date())}.json`;
        a.click();
        URL.revokeObjectURL(url);
        showToast('Respaldo JSON exportado');
      });

      document.getElementById('inputImportJson').addEventListener('change', (e) => {
        const file = e.target.files && e.target.files[0];
        e.target.value = '';
        if (!file) return;
        const reader = new FileReader();
        reader.onload = async (ev) => {
          try {
            const parsed = JSON.parse(ev.target.result);
            if (!parsed || (!parsed.currentReport && !Array.isArray(parsed.history))) {
              showToast('Archivo de respaldo no válido');
              return;
            }
            if (parsed.email) {
              localStorage.setItem(KEYS.EMAIL, parsed.email);
              document.getElementById('inputEmail').value = parsed.email;
              document.getElementById('inputEmail').readOnly = true;
              document.getElementById('btnToggleEditEmail').classList.remove('hidden');
            }
            if (parsed.author) {
              localStorage.setItem(KEYS.AUTHOR, parsed.author);
              document.getElementById('inputAuthor').value = parsed.author;
            }
            if (parsed.currentReport && Array.isArray(parsed.currentReport.items)) {
              reportState = parsed.currentReport;
              await saveReportToStorage();
              document.getElementById('inputSiteTitle').value = reportState.siteTitle || '';
              if (reportState.dateIso) document.getElementById('inputReportDate').value = reportState.dateIso;
              renderTimeline();
            }
            if (Array.isArray(parsed.history)) {
              historyList = parsed.history;
              await saveHistoryToStorage();
              renderHistory();
            }
            document.getElementById('pwaOfflineModal').classList.remove('open');
            showToast('Respaldo restaurado correctamente');
          } catch (err) {
            showToast('No se pudo leer el archivo JSON');
          }
        };
        reader.readAsText(file);
      });
    })();

    /* ===================================================================== */
    /* INSTALACIÓN PWA                                                       */
    /* ===================================================================== */
    (function setupInstallButton() {
      const btnInstall = document.getElementById('btnInstallApp');
      const installHelpModal = document.getElementById('installHelpModal');

      function isStandalone() {
        return window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true;
      }

      if (isStandalone()) btnInstall.classList.add('hidden');

      window.addEventListener('beforeinstallprompt', (e) => {
        e.preventDefault();
        deferredInstallPrompt = e;
        if (!isStandalone()) btnInstall.classList.remove('hidden');
      });

      window.addEventListener('appinstalled', () => {
        deferredInstallPrompt = null;
        btnInstall.classList.add('hidden');
        showToast('Aplicación instalada correctamente');
      });

      btnInstall.addEventListener('click', async () => {
        if (deferredInstallPrompt) {
          deferredInstallPrompt.prompt();
          const { outcome } = await deferredInstallPrompt.userChoice;
          if (outcome === 'accepted') btnInstall.classList.add('hidden');
          deferredInstallPrompt = null;
        } else {
          installHelpModal.classList.add('open');
        }
      });

      document.getElementById('btnInstallHelpClose').addEventListener('click', () => {
        installHelpModal.classList.remove('open');
      });
    })();

    /* ===================================================================== */
    /* DICTADO POR VOZ NATIVO (WEB SPEECH API EN ESPAÑOL)                    */
    /* ===================================================================== */
    function setupVoiceDictation(buttonId, targetInputId) {
      const btn = document.getElementById(buttonId);
      const input = document.getElementById(targetInputId);
      const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

      if (!SpeechRecognition) {
        btn.addEventListener('click', () => {
          showToast('Dictado web no soportado aquí; usa el micrófono de tu teclado');
        });
        return;
      }

      let recognition = null;
      let isListening = false;

      btn.addEventListener('click', () => {
        if (isListening && recognition) {
          recognition.stop();
          return;
        }

        recognition = new SpeechRecognition();
        recognition.lang = 'es-ES';
        recognition.interimResults = false;
        recognition.maxAlternatives = 1;

        recognition.onstart = () => {
          isListening = true;
          btn.classList.add('listening');
          showToast('Escuchando... habla ahora');
        };

        recognition.onresult = (event) => {
          const transcript = event.results[0][0].transcript.trim();
          if (transcript) {
            const current = input.value.trim();
            input.value = current ? `${current} ${transcript}` : transcript;
            input.dispatchEvent(new Event('input'));
          }
        };

        recognition.onerror = (event) => {
          if (event.error === 'network') {
            showToast('Sin internet: escribe o usa el dictado del teclado');
          } else if (event.error !== 'aborted') {
            showToast('No se pudo reconocer voz. Verifica permisos de micrófono.');
          }
        };

        recognition.onend = () => {
          isListening = false;
          btn.classList.remove('listening');
        };

        try {
          recognition.start();
        } catch (err) {
          isListening = false;
          btn.classList.remove('listening');
        }
      });
    }

    setupVoiceDictation('btnMicPhoto', 'photoCaptionInput');
    setupVoiceDictation('btnMicNote', 'noteModalTextarea');

    function showToast(msg) {
      const el = document.getElementById('toast');
      el.textContent = msg;
      el.classList.add('show');
      clearTimeout(el._timer);
      el._timer = setTimeout(() => el.classList.remove('show'), 2800);
    }

    function getLocalISODate(d = new Date()) {
      const year = d.getFullYear();
      const month = String(d.getMonth() + 1).padStart(2, '0');
      const day = String(d.getDate()).padStart(2, '0');
      return `${year}-${month}-${day}`;
    }

    function isoToDisplayDate(isoStr) {
      if (!isoStr || !/^\d{4}-\d{2}-\d{2}$/.test(isoStr)) return formatFullDate(new Date());
      const [y, m, d] = isoStr.split('-');
      return `${d}/${m}/${y}`;
    }

    function formatFullDate(d) {
      return d.toLocaleDateString('es-CR', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric'
      });
    }

    function formatTime(d) {
      return d.toLocaleTimeString('es-CR', {
        hour: '2-digit',
        minute: '2-digit'
      });
    }

    function escapeHtml(str) {
      return String(str || '').replace(/[&<>"']/g, m => ({
        '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
      }[m]));
    }

    function openConfirmModal(title, message, onConfirm) {
      document.getElementById('confirmModalTitle').textContent = title;
      document.getElementById('confirmModalMessage').textContent = message;
      confirmCallback = onConfirm;
      document.getElementById('confirmModal').classList.add('open');
    }

    document.getElementById('btnConfirmCancel').addEventListener('click', () => {
      document.getElementById('confirmModal').classList.remove('open');
      confirmCallback = null;
    });

    document.getElementById('btnConfirmOk').addEventListener('click', () => {
      document.getElementById('confirmModal').classList.remove('open');
      if (typeof confirmCallback === 'function') confirmCallback();
      confirmCallback = null;
    });

    async function saveReportToStorage() {
      try {
        await idbSet(KEYS.REPORT, reportState);
        return true;
      } catch (err) {
        try {
          localStorage.setItem(KEYS.REPORT, JSON.stringify(reportState));
          return true;
        } catch (lsErr) {
          showToast('Espacio de almacenamiento insuficiente en el dispositivo');
          return false;
        }
      }
    }

    async function saveHistoryToStorage() {
      try {
        await idbSet(KEYS.HISTORY, historyList);
        updateHistoryBadge();
        return true;
      } catch (err) {
        try {
          localStorage.setItem(KEYS.HISTORY, JSON.stringify(historyList));
          updateHistoryBadge();
          return true;
        } catch (lsErr) {
          showToast('Almacenamiento lleno: elimina visitas antiguas o exporta un respaldo JSON');
          return false;
        }
      }
    }

    function updateHistoryBadge() {
      document.getElementById('historyBadgeCount').textContent = historyList.length;
      document.getElementById('historyTotalLabel').textContent = `${historyList.length} ${historyList.length === 1 ? 'visita' : 'visitas'}`;
    }

    async function loadInitialState() {
      const savedEmail = localStorage.getItem(KEYS.EMAIL) || '';
      const emailInput = document.getElementById('inputEmail');
      const editBtn = document.getElementById('btnToggleEditEmail');

      if (savedEmail) {
        emailInput.value = savedEmail;
        emailInput.readOnly = true;
        editBtn.classList.remove('hidden');
      }

      const savedAuthor = localStorage.getItem(KEYS.AUTHOR) || '';
      reportState.author = savedAuthor;

      let loadedReport = null;
      let loadedHistory = null;

      try {
        loadedReport = await idbGet(KEYS.REPORT);
        loadedHistory = await idbGet(KEYS.HISTORY);
      } catch (e) {
        document.getElementById('pwaStorageStatusText').textContent = 'LocalStorage (Modo Respaldo)';
      }

      if (!loadedReport) {
        const lsReport = localStorage.getItem(KEYS.REPORT);
        if (lsReport) {
          try {
            const parsed = JSON.parse(lsReport);
            if (parsed && Array.isArray(parsed.items)) {
              loadedReport = parsed;
              try {
                await idbSet(KEYS.REPORT, parsed);
                localStorage.removeItem(KEYS.REPORT);
              } catch (e) {}
            }
          } catch (e) {}
        }
      }

      if (!loadedHistory) {
        const lsHist = localStorage.getItem(KEYS.HISTORY);
        if (lsHist) {
          try {
            const parsedHist = JSON.parse(lsHist);
            if (Array.isArray(parsedHist)) {
              loadedHistory = parsedHist;
              try {
                await idbSet(KEYS.HISTORY, parsedHist);
                localStorage.removeItem(KEYS.HISTORY);
              } catch (e) {}
            }
          } catch (e) {}
        }
      }

      if (loadedReport && Array.isArray(loadedReport.items)) {
        reportState = loadedReport;
      }

      if (Array.isArray(loadedHistory)) {
        historyList = loadedHistory;
      }

      if (!reportState.dateIso || !/^\d{4}-\d{2}-\d{2}$/.test(reportState.dateIso)) {
        reportState.dateIso = getLocalISODate(new Date());
      }
      reportState.dateStr = isoToDisplayDate(reportState.dateIso);

      document.getElementById('inputReportDate').value = reportState.dateIso;
      document.getElementById('inputSiteTitle').value = reportState.siteTitle || '';
      document.getElementById('inputAuthor').value = reportState.author || savedAuthor;
      updateHistoryBadge();
      renderTimeline();
      renderHistory();
    }

    /* ===================================================================== */
    /* NAVEGACIÓN DE PESTAÑAS Y DATOS GENERALES                              */
    /* ===================================================================== */
    const tabBtnCurrent = document.getElementById('tabBtnCurrent');
    const tabBtnHistory = document.getElementById('tabBtnHistory');
    const viewCurrent = document.getElementById('viewCurrent');
    const viewHistory = document.getElementById('viewHistory');
    const bottomBarCurrent = document.getElementById('bottomBarCurrent');

    tabBtnCurrent.addEventListener('click', () => {
      tabBtnCurrent.classList.add('active');
      tabBtnHistory.classList.remove('active');
      viewCurrent.classList.remove('hidden');
      viewHistory.classList.add('hidden');
      bottomBarCurrent.classList.remove('hidden');
    });

    tabBtnHistory.addEventListener('click', () => {
      tabBtnHistory.classList.add('active');
      tabBtnCurrent.classList.remove('active');
      viewHistory.classList.remove('hidden');
      viewCurrent.classList.add('hidden');
      bottomBarCurrent.classList.add('hidden');
      renderHistory();
    });

    const inputEmailEl = document.getElementById('inputEmail');
    const btnToggleEditEmail = document.getElementById('btnToggleEditEmail');

    inputEmailEl.addEventListener('change', () => {
      const val = inputEmailEl.value.trim();
      if (val) {
        localStorage.setItem(KEYS.EMAIL, val);
        inputEmailEl.readOnly = true;
        btnToggleEditEmail.classList.remove('hidden');
        showToast('Correo destino guardado');
      }
    });

    btnToggleEditEmail.addEventListener('click', () => {
      inputEmailEl.readOnly = false;
      inputEmailEl.focus();
      btnToggleEditEmail.classList.add('hidden');
    });

    document.getElementById('inputReportDate').addEventListener('change', (e) => {
      const val = e.target.value || getLocalISODate(new Date());
      e.target.value = val;
      reportState.dateIso = val;
      reportState.dateStr = isoToDisplayDate(val);
      saveReportToStorage();
    });

    document.getElementById('inputSiteTitle').addEventListener('input', (e) => {
      reportState.siteTitle = e.target.value;
      saveReportToStorage();
    });

    document.getElementById('inputAuthor').addEventListener('input', (e) => {
      reportState.author = e.target.value;
      localStorage.setItem(KEYS.AUTHOR, e.target.value.trim());
      saveReportToStorage();
    });

    document.getElementById('btnNewReport').addEventListener('click', () => {
      if (reportState.items.length === 0 && !reportState.siteTitle.trim()) {
        const todayIso = getLocalISODate(new Date());
        reportState.dateIso = todayIso;
        reportState.dateStr = isoToDisplayDate(todayIso);
        document.getElementById('inputReportDate').value = todayIso;
        saveReportToStorage();
        showToast('Reporte listo');
        return;
      }
      openConfirmModal(
        'Iniciar nuevo reporte',
        'Se limpiarán las fotos y notas del reporte actual para iniciar uno nuevo (si deseas conservarlo primero, usa el botón "Guardar" en la barra inferior).',
        async () => {
          await resetCurrentReport();
          showToast('Nuevo reporte iniciado');
        }
      );
    });

    async function resetCurrentReport() {
      const author = localStorage.getItem(KEYS.AUTHOR) || document.getElementById('inputAuthor').value.trim();
      const todayIso = getLocalISODate(new Date());
      reportState = {
        id: 'rep_' + Date.now(),
        siteTitle: '',
        author,
        dateIso: todayIso,
        dateStr: isoToDisplayDate(todayIso),
        items: []
      };
      document.getElementById('inputSiteTitle').value = '';
      document.getElementById('inputReportDate').value = todayIso;
      await saveReportToStorage();
      renderTimeline();
    }

    /* ===================================================================== */
    /* CHIPS DE REQUERIMIENTOS                                               */
    /* ===================================================================== */
    document.querySelectorAll('#photoReqChips .req-chip-btn, #noteReqChips .req-chip-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        btn.classList.toggle('selected');
        if (btn.closest('#noteReqChips')) {
          if (btn.classList.contains('selected')) {
            btn.style.background = '#d97706';
            btn.style.color = '#ffffff';
            btn.style.borderColor = '#fbbf24';
          } else {
            btn.style.background = '#f1f5f9';
            btn.style.color = '#334155';
            btn.style.borderColor = '#cbd5e1';
          }
        }
      });
    });

    function getSelectedReqs(containerId) {
      return Array.from(document.querySelectorAll(`#${containerId} .req-chip-btn.selected`))
        .map(b => b.dataset.req);
    }

    function setSelectedReqs(containerId, reqs = []) {
      const isNote = containerId === 'noteReqChips';
      document.querySelectorAll(`#${containerId} .req-chip-btn`).forEach(btn => {
        const active = reqs.includes(btn.dataset.req);
        btn.classList.toggle('selected', active);
        if (isNote) {
          btn.style.background = active ? '#d97706' : '#f1f5f9';
          btn.style.color = active ? '#ffffff' : '#334155';
          btn.style.borderColor = active ? '#fbbf24' : '#cbd5e1';
        }
      });
    }

    /* ===================================================================== */
    /* NOTAS DE TEXTO Y EDICIÓN DE FICHA                                     */
    /* ===================================================================== */
    const noteModal = document.getElementById('noteModal');
    const noteModalTitle = document.getElementById('noteModalTitle');
    const noteModalTextarea = document.getElementById('noteModalTextarea');
    const noteSystemSelect = document.getElementById('noteSystemSelect');

    document.getElementById('btnAddTextNote').addEventListener('click', () => {
      editingNoteId = null;
      noteModalTitle.textContent = 'Agregar Nota de Texto';
      noteModalTextarea.value = '';
      noteSystemSelect.value = '';
      setSelectedReqs('noteReqChips', []);
      noteModal.classList.add('open');
      setTimeout(() => noteModalTextarea.focus(), 100);
    });

    document.getElementById('btnNoteModalCancel').addEventListener('click', () => {
      noteModal.classList.remove('open');
    });

    document.getElementById('btnNoteModalSave').addEventListener('click', async () => {
      const text = noteModalTextarea.value.trim();
      const system = noteSystemSelect.value;
      const reqs = getSelectedReqs('noteReqChips');

      if (editingNoteId) {
        const item = reportState.items.find(x => x.id === editingNoteId);
        if (item) {
          if (item.type === 'note' && !text) {
            showToast('La nota de texto no puede quedar vacía');
            return;
          }
          item.text = text;
          item.system = system;
          item.reqs = reqs;
          await saveReportToStorage();
          renderTimeline();
          showToast('Registro actualizado');
        }
      } else {
        if (!text) {
          showToast('Escribe o dicta una observación antes de guardar');
          return;
        }
        const now = new Date();
        reportState.items.push({
          id: 'item_' + Date.now() + '_' + Math.random().toString(36).slice(2, 6),
          type: 'note',
          timestamp: now.toISOString(),
          timeStr: formatTime(now),
          system,
          reqs,
          text
        });
        await saveReportToStorage();
        renderTimeline();
        showToast('Nota agregada al reporte');
      }

      noteModal.classList.remove('open');
    });

    function openEditItemText(id) {
      const item = reportState.items.find(x => x.id === id);
      if (!item) return;
      editingNoteId = id;
      noteModalTitle.textContent = item.type === 'photo' ? 'Editar nota y etiquetas de foto' : 'Editar nota de texto';
      noteModalTextarea.value = item.text || '';
      noteSystemSelect.value = item.system || '';
      setSelectedReqs('noteReqChips', item.reqs || []);
      noteModal.classList.add('open');
      setTimeout(() => noteModalTextarea.focus(), 100);
    }

    /* ===================================================================== */
    /* CAPTURA DE FOTO Y EDITOR TÁCTIL LIMPIO                                */
    /* ===================================================================== */
    const inputCamera = document.getElementById('inputCamera');
    const inputGallery = document.getElementById('inputGallery');
    const photoEditorModal = document.getElementById('photoEditorModal');
    const drawCanvas = document.getElementById('drawCanvas');
    const ctx = drawCanvas.getContext('2d');

    function handleImageFileSelection(e) {
      const file = e.target && e.target.files ? e.target.files[0] : null;
      if (e.target) e.target.value = '';
      if (!file) return;

      try {
        const reader = new FileReader();
        reader.onerror = () => {
          showToast('No se pudo leer la imagen seleccionada. Intenta de nuevo.');
        };
        reader.onload = (ev) => {
          try {
            const img = new Image();
            img.onerror = () => {
              showToast('Formato de imagen no compatible o archivo dañado.');
            };
            img.onload = () => {
              try {
                const maxDim = 1024;
                const scale = Math.min(1, maxDim / Math.max(img.width, img.height));
                const offscreen = document.createElement('canvas');
                offscreen.width = Math.max(1, Math.round(img.width * scale));
                offscreen.height = Math.max(1, Math.round(img.height * scale));
                const offCtx = offscreen.getContext('2d');
                if (!offCtx) {
                  showToast('Error al inicializar el lienzo de imagen.');
                  return;
                }
                offCtx.drawImage(img, 0, 0, offscreen.width, offscreen.height);

                const resizedDataUrl = offscreen.toDataURL('image/jpeg', 0.84);
                const cleanImg = new Image();
                cleanImg.onerror = () => {
                  showToast('No se pudo procesar la fotografía.');
                };
                cleanImg.onload = () => {
                  openPhotoEditor(cleanImg, null, '', '', []);
                };
                cleanImg.src = resizedDataUrl;
              } catch (resizeErr) {
                showToast('La imagen es demasiado pesada para procesarla en memoria.');
              }
            };
            img.src = ev.target.result;
          } catch (imgErr) {
            showToast('Error inesperado al cargar la fotografía.');
          }
        };
        reader.readAsDataURL(file);
      } catch (readErr) {
        showToast('No se pudo acceder al archivo de imagen.');
      }
    }

    inputCamera.addEventListener('change', handleImageFileSelection);
    inputGallery.addEventListener('change', handleImageFileSelection);

    function openPhotoEditor(imgObj, editingItemId, caption, system, reqs) {
      editorState.editingItemId = editingItemId;
      editorState.baseImgObj = imgObj;
      editorState.strokes = [];
      editorState.currentStroke = null;
      editorState.isDrawing = false;

      drawCanvas.width = imgObj.width;
      drawCanvas.height = imgObj.height;

      document.getElementById('photoCaptionInput').value = caption || '';
      document.getElementById('photoSystemSelect').value = system || '';
      setSelectedReqs('photoReqChips', reqs || []);

      photoEditorModal.classList.add('open');
      redrawCanvas();
    }

    function reEditPhotoItem(id) {
      const item = reportState.items.find(x => x.id === id);
      if (!item || item.type !== 'photo') return;
      const sourceUrl = item.baseImage || item.finalImage;
      const img = new Image();
      img.onload = () => {
        openPhotoEditor(img, item.id, item.text || '', item.system || '', item.reqs || []);
      };
      img.src = sourceUrl;
    }

    document.querySelectorAll('#toolSelector .tool-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('#toolSelector .tool-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        editorState.tool = btn.dataset.tool;
      });
    });

    document.querySelectorAll('#colorPalette .color-dot').forEach(dot => {
      dot.addEventListener('click', () => {
        document.querySelectorAll('#colorPalette .color-dot').forEach(d => d.classList.remove('active'));
        dot.classList.add('active');
        editorState.color = dot.dataset.color;
      });
    });

    document.querySelectorAll('#strokeSelector .size-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('#strokeSelector .size-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        editorState.lineWidth = Number(btn.dataset.size);
      });
    });

    document.getElementById('btnEditorUndo').addEventListener('click', () => {
      if (editorState.strokes.length > 0) {
        editorState.strokes.pop();
        redrawCanvas();
      }
    });

    document.getElementById('btnEditorClear').addEventListener('click', () => {
      editorState.strokes = [];
      redrawCanvas();
    });

    document.getElementById('btnEditorCancel').addEventListener('click', () => {
      photoEditorModal.classList.remove('open');
    });

    function getCanvasCoords(clientX, clientY) {
      const rect = drawCanvas.getBoundingClientRect();
      const scaleX = drawCanvas.width / rect.width;
      const scaleY = drawCanvas.height / rect.height;
      return {
        x: (clientX - rect.left) * scaleX,
        y: (clientY - rect.top) * scaleY
      };
    }

    function handlePointerDown(clientX, clientY) {
      const pos = getCanvasCoords(clientX, clientY);
      editorState.isDrawing = true;
      editorState.currentStroke = {
        tool: editorState.tool,
        color: editorState.color,
        lineWidth: editorState.lineWidth,
        points: [pos],
        start: pos,
        end: pos
      };
      redrawCanvas();
    }

    function handlePointerMove(clientX, clientY) {
      if (!editorState.isDrawing || !editorState.currentStroke) return;
      const pos = getCanvasCoords(clientX, clientY);
      if (editorState.currentStroke.tool === 'pen') {
        editorState.currentStroke.points.push(pos);
      } else {
        editorState.currentStroke.end = pos;
      }
      redrawCanvas();
    }

    function handlePointerUp() {
      if (!editorState.isDrawing || !editorState.currentStroke) return;
      editorState.isDrawing = false;
      editorState.strokes.push(editorState.currentStroke);
      editorState.currentStroke = null;
      redrawCanvas();
    }

    drawCanvas.addEventListener('touchstart', (e) => {
      if (e.touches.length === 1) {
        e.preventDefault();
        handlePointerDown(e.touches[0].clientX, e.touches[0].clientY);
      }
    }, { passive: false });

    drawCanvas.addEventListener('touchmove', (e) => {
      if (e.touches.length === 1) {
        e.preventDefault();
        handlePointerMove(e.touches[0].clientX, e.touches[0].clientY);
      }
    }, { passive: false });

    drawCanvas.addEventListener('touchend', (e) => {
      e.preventDefault();
      handlePointerUp();
    }, { passive: false });

    drawCanvas.addEventListener('mousedown', (e) => handlePointerDown(e.clientX, e.clientY));
    window.addEventListener('mousemove', (e) => handlePointerMove(e.clientX, e.clientY));
    window.addEventListener('mouseup', () => handlePointerUp());

    function redrawCanvas() {
      if (!editorState.baseImgObj) return;
      ctx.clearRect(0, 0, drawCanvas.width, drawCanvas.height);
      ctx.drawImage(editorState.baseImgObj, 0, 0, drawCanvas.width, drawCanvas.height);

      const allStrokes = [...editorState.strokes];
      if (editorState.currentStroke) allStrokes.push(editorState.currentStroke);

      const scaleFactor = Math.max(drawCanvas.width, drawCanvas.height) / 800;

      allStrokes.forEach(s => {
        ctx.save();
        ctx.strokeStyle = s.color;
        ctx.fillStyle = s.color;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        const lw = Math.max(3, s.lineWidth * scaleFactor);
        ctx.lineWidth = lw;

        if (s.tool === 'pen') {
          if (s.points.length === 1) {
            ctx.beginPath();
            ctx.arc(s.points[0].x, s.points[0].y, lw / 2, 0, Math.PI * 2);
            ctx.fill();
          } else if (s.points.length > 1) {
            ctx.beginPath();
            ctx.moveTo(s.points[0].x, s.points[0].y);
            for (let i = 1; i < s.points.length; i++) {
              ctx.lineTo(s.points[i].x, s.points[i].y);
            }
            ctx.stroke();
          }
        } else if (s.tool === 'rect') {
          ctx.strokeRect(s.start.x, s.start.y, s.end.x - s.start.x, s.end.y - s.start.y);
        } else if (s.tool === 'circle') {
          const rx = Math.abs(s.end.x - s.start.x) / 2;
          const ry = Math.abs(s.end.y - s.start.y) / 2;
          const cx = (s.start.x + s.end.x) / 2;
          const cy = (s.start.y + s.end.y) / 2;
          ctx.beginPath();
          ctx.ellipse(cx, cy, Math.max(2, rx), Math.max(2, ry), 0, 0, Math.PI * 2);
          ctx.stroke();
        } else if (s.tool === 'arrow') {
          drawArrow(ctx, s.start.x, s.start.y, s.end.x, s.end.y, lw);
        }

        ctx.restore();
      });
    }

    function drawArrow(context, fromX, fromY, toX, toY, lineWidth) {
      const headLen = Math.max(18, lineWidth * 3.6);
      const dx = toX - fromX;
      const dy = toY - fromY;
      const angle = Math.atan2(dy, dx);

      context.beginPath();
      context.moveTo(fromX, fromY);
      context.lineTo(toX, toY);
      context.stroke();

      context.beginPath();
      context.moveTo(toX, toY);
      context.lineTo(toX - headLen * Math.cos(angle - Math.PI / 6), toY - headLen * Math.sin(angle - Math.PI / 6));
      context.lineTo(toX - headLen * Math.cos(angle + Math.PI / 6), toY - headLen * Math.sin(angle + Math.PI / 6));
      context.closePath();
      context.fill();
    }

    document.getElementById('btnEditorSave').addEventListener('click', async () => {
      redrawCanvas();
      const finalMergedJpeg = drawCanvas.toDataURL('image/jpeg', 0.78);
      const caption = document.getElementById('photoCaptionInput').value.trim();
      const system = document.getElementById('photoSystemSelect').value;
      const reqs = getSelectedReqs('photoReqChips');

      if (editorState.editingItemId) {
        const item = reportState.items.find(x => x.id === editorState.editingItemId);
        if (item) {
          item.finalImage = finalMergedJpeg;
          item.text = caption;
          item.system = system;
          item.reqs = reqs;
        }
      } else {
        const now = new Date();
        const baseCanvas = document.createElement('canvas');
        baseCanvas.width = editorState.baseImgObj.width;
        baseCanvas.height = editorState.baseImgObj.height;
        baseCanvas.getContext('2d').drawImage(editorState.baseImgObj, 0, 0);
        const baseJpeg = baseCanvas.toDataURL('image/jpeg', 0.75);

        reportState.items.push({
          id: 'item_' + Date.now() + '_' + Math.random().toString(36).slice(2, 6),
          type: 'photo',
          timestamp: now.toISOString(),
          timeStr: formatTime(now),
          system,
          reqs,
          text: caption,
          baseImage: baseJpeg,
          finalImage: finalMergedJpeg
        });
      }

      if (await saveReportToStorage()) {
        photoEditorModal.classList.remove('open');
        renderTimeline();
        showToast('Fotografía guardada en el reporte');
      }
    });

    /* ===================================================================== */
    /* RENDERIZADO DE LA SECUENCIA CRONOLÓGICA                               */
    /* ===================================================================== */
    function renderTimeline() {
      const container = document.getElementById('timelineContainer');
      const counter = document.getElementById('itemsCounter');
      const total = reportState.items.length;

      counter.textContent = `${total} ${total === 1 ? 'registro' : 'registros'}`;

      if (total === 0) {
        container.innerHTML = `
          <div class="empty-state">
            <svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#94a3b8" stroke-width="1.8">
              <rect x="3" y="3" width="18" height="18" rx="3"/>
              <circle cx="8.5" cy="8.5" r="1.5"/>
              <polyline points="21 15 16 10 5 21"/>
            </svg>
            <p>Aún no hay fotos ni notas en este reporte.<br>Toma fotos, ráyalas o escribe notas incluso sin internet.</p>
          </div>
        `;
        return;
      }

      container.innerHTML = reportState.items.map((item, idx) => {
        const num = idx + 1;
        const isPhoto = item.type === 'photo';
        const badgeClass = isPhoto ? 'type-photo' : 'type-note';
        const badgeLabel = isPhoto ? 'Foto' : 'Nota';

        const tags = [];
        if (item.system) tags.push(`<span class="tag-chip system">${escapeHtml(item.system)}</span>`);
        if (Array.isArray(item.reqs)) {
          item.reqs.forEach(r => tags.push(`<span class="tag-chip req">${escapeHtml(r)}</span>`));
        }
        const tagsHtml = tags.length ? `<div class="tags-row">${tags.join('')}</div>` : '';

        const photoBlock = isPhoto ? `
          <div class="entry-img-wrap">
            <img src="${item.finalImage}" alt="Evidencia ${num}" loading="lazy" />
          </div>
        ` : '';

        const textContent = item.text
          ? `<div class="entry-text">${escapeHtml(item.text)}</div>`
          : `<div class="entry-text empty-caption">Sin descripción</div>`;

        const redrawButton = isPhoto ? `
          <button type="button" class="btn-icon-sm" onclick="reEditPhotoItem('${item.id}')" title="Volver a rayar">
            ✏ Rayar
          </button>
        ` : '';

        return `
          <article class="entry-card">
            <div>
              <div class="entry-top">
                <div class="entry-meta">
                  <span class="entry-num">${num}</span>
                  <span class="entry-type ${badgeClass}">${badgeLabel}</span>
                  <span class="entry-time">${escapeHtml(item.timeStr)}</span>
                </div>
                <div class="entry-actions">
                  ${redrawButton}
                  <button type="button" class="btn-icon-sm" onclick="openEditItemText('${item.id}')" title="Editar nota">
                    Editar
                  </button>
                  <button type="button" class="btn-icon-sm btn-icon-danger" onclick="deleteItem('${item.id}')" title="Eliminar">
                    ✕
                  </button>
                </div>
              </div>
              ${tagsHtml}
              ${photoBlock}
            </div>
            ${textContent}
          </article>
        `;
      }).join('');
    }

    function deleteItem(id) {
      openConfirmModal(
        'Eliminar registro',
        '¿Deseas eliminar este elemento del reporte?',
        async () => {
          reportState.items = reportState.items.filter(x => x.id !== id);
          await saveReportToStorage();
          renderTimeline();
          showToast('Registro eliminado');
        }
      );
    }

    /* ===================================================================== */
    /* HISTORIAL DE VISITAS GUARDADAS                                        */
    /* ===================================================================== */
    document.getElementById('btnArchiveCurrent').addEventListener('click', async () => {
      if (reportState.items.length === 0) {
        showToast('Agrega al menos una foto o nota antes de guardar');
        return;
      }

      const snapshot = JSON.parse(JSON.stringify(reportState));
      snapshot.savedAt = formatFullDate(new Date()) + ' ' + formatTime(new Date());

      const existingIdx = historyList.findIndex(h => h.id === snapshot.id);
      if (existingIdx >= 0) {
        historyList[existingIdx] = snapshot;
      } else {
        historyList.unshift(snapshot);
      }

      if (await saveHistoryToStorage()) {
        showToast('Visita guardada en el historial');
      }
    });

    function renderHistory() {
      const container = document.getElementById('historyContainer');
      if (historyList.length === 0) {
        container.innerHTML = `
          <div class="empty-state">
            <p>No tienes visitas guardadas en el historial.<br>Usa el botón "Guardar" en la barra inferior para archivar tus recorridos.</p>
          </div>
        `;
        return;
      }

      container.innerHTML = historyList.map((rep, idx) => {
        const title = escapeHtml(rep.siteTitle || 'Visita sin título');
        const photoCount = rep.items.filter(i => i.type === 'photo').length;
        const noteCount = rep.items.filter(i => i.type === 'note').length;

        return `
          <article class="history-card">
            <div>
              <div class="section-header" style="margin-bottom:6px;">
                <strong style="font-size:1rem;color:#0f172a;">${title}</strong>
                <span class="date-pill">${escapeHtml(rep.dateStr)}</span>
              </div>
              <p style="margin:0;font-size:0.82rem;color:#475569;">
                ${photoCount} foto(s) • ${noteCount} nota(s)
                ${rep.author ? ` • Resp: ${escapeHtml(rep.author)}` : ''}
              </p>
            </div>

            <div class="history-actions">
              <button type="button" class="btn-icon-sm" style="justify-content:center;background:#eff6ff;color:#1d4ed8;border-color:#bfdbfe;" onclick="loadHistoryReport(${idx})">
                Abrir
              </button>
              <button type="button" class="btn-icon-sm" style="justify-content:center;background:#ecfdf5;color:#047857;border-color:#a7f3d0;" onclick="shareHistoryWord(${idx})">
                Word (.docx)
              </button>
              <button type="button" class="btn-icon-sm btn-icon-danger" onclick="deleteHistoryReport(${idx})" title="Eliminar del historial">
                ✕
              </button>
            </div>
          </article>
        `;
      }).join('');
    }

    async function loadHistoryReport(idx) {
      const rep = historyList[idx];
      if (!rep) return;
      reportState = JSON.parse(JSON.stringify(rep));
      if (!reportState.dateIso || !/^\d{4}-\d{2}-\d{2}$/.test(reportState.dateIso)) {
        reportState.dateIso = getLocalISODate(new Date());
      }
      reportState.dateStr = isoToDisplayDate(reportState.dateIso);
      document.getElementById('inputReportDate').value = reportState.dateIso;
      document.getElementById('inputSiteTitle').value = reportState.siteTitle || '';
      document.getElementById('inputAuthor').value = reportState.author || '';
      await saveReportToStorage();
      renderTimeline();
      tabBtnCurrent.click();
      showToast('Visita cargada para edición');
    }

    function deleteHistoryReport(idx) {
      openConfirmModal(
        'Eliminar visita guardada',
        '¿Deseas borrar permanentemente esta visita del historial?',
        async () => {
          historyList.splice(idx, 1);
          await saveHistoryToStorage();
          renderHistory();
          showToast('Visita eliminada del historial');
        }
      );
    }

    async function shareHistoryWord(idx) {
      const rep = historyList[idx];
      if (!rep) return;
      await shareDocxReport(rep);
    }

    /* ===================================================================== */
    /* CONSTRUCTOR NATIVO DE ARCHIVO .DOCX AUTÉNTICO (OFFLINE)               */
    /* ===================================================================== */
    const DOCX_MIME = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document';

    function xmlEscape(str) {
      return String(str || '').replace(/[<>&'"]/g, c => ({
        '<': '&lt;', '>': '&gt;', '&': '&amp;', "'": '&apos;', '"': '&quot;'
      }[c]));
    }

    function dataUrlToUint8Array(dataUrl) {
      const base64 = dataUrl.split(',')[1] || '';
      const binary = atob(base64);
      const len = binary.length;
      const bytes = new Uint8Array(len);
      for (let i = 0; i < len; i++) bytes[i] = binary.charCodeAt(i);
      return bytes;
    }

    function getJpegDimensions(bytes) {
      let i = 2;
      while (i + 9 < bytes.length) {
        if (bytes[i] === 0xFF) {
          const marker = bytes[i + 1];
          if ((marker >= 0xC0 && marker <= 0xC3) || (marker >= 0xC5 && marker <= 0xC7) ||
              (marker >= 0xC9 && marker <= 0xCB) || (marker >= 0xCD && marker <= 0xCF)) {
            const height = (bytes[i + 5] << 8) | bytes[i + 6];
            const width = (bytes[i + 7] << 8) | bytes[i + 8];
            return { width: width || 1024, height: height || 768 };
          }
          const segLen = (bytes[i + 2] << 8) | bytes[i + 3];
          i += 2 + segLen;
        } else {
          i++;
        }
      }
      return { width: 1024, height: 768 };
    }

    const CRC32_TABLE = (() => {
      const table = new Uint32Array(256);
      for (let n = 0; n < 256; n++) {
        let c = n;
        for (let k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
        table[n] = c;
      }
      return table;
    })();

    function crc32(bytes) {
      let crc = 0 ^ (-1);
      for (let i = 0; i < bytes.length; i++) {
        crc = (crc >>> 8) ^ CRC32_TABLE[(crc ^ bytes[i]) & 0xFF];
      }
      return (crc ^ (-1)) >>> 0;
    }

    function createZipArchive(entries) {
      const encoder = new TextEncoder();
      const localParts = [];
      const centralParts = [];
      let offset = 0;

      entries.forEach(entry => {
        const nameBytes = encoder.encode(entry.name);
        const dataBytes = entry.data instanceof Uint8Array ? entry.data : encoder.encode(entry.data);
        const checksum = crc32(dataBytes);

        const localHeader = new Uint8Array(30 + nameBytes.length);
        const lv = new DataView(localHeader.buffer);
        lv.setUint32(0, 0x04034b50, true);
        lv.setUint16(4, 20, true);
        lv.setUint16(6, 0x0800, true);
        lv.setUint16(8, 0, true);
        lv.setUint16(10, 0, true);
        lv.setUint16(12, 0, true);
        lv.setUint32(14, checksum, true);
        lv.setUint32(18, dataBytes.length, true);
        lv.setUint32(22, dataBytes.length, true);
        lv.setUint16(26, nameBytes.length, true);
        lv.setUint16(28, 0, true);
        localHeader.set(nameBytes, 30);

        localParts.push(localHeader, dataBytes);

        const centralHeader = new Uint8Array(46 + nameBytes.length);
        const cv = new DataView(centralHeader.buffer);
        cv.setUint32(0, 0x02014b50, true);
        cv.setUint16(4, 20, true);
        cv.setUint16(6, 20, true);
        cv.setUint16(8, 0x0800, true);
        cv.setUint16(10, 0, true);
        cv.setUint16(12, 0, true);
        cv.setUint16(14, 0, true);
        cv.setUint32(16, checksum, true);
        cv.setUint32(20, dataBytes.length, true);
        cv.setUint32(24, dataBytes.length, true);
        cv.setUint16(28, nameBytes.length, true);
        cv.setUint16(30, 0, true);
        cv.setUint16(32, 0, true);
        cv.setUint16(34, 0, true);
        cv.setUint16(36, 0, true);
        cv.setUint32(38, 0, true);
        cv.setUint32(42, offset, true);
        centralHeader.set(nameBytes, 46);

        centralParts.push(centralHeader);
        offset += localHeader.length + dataBytes.length;
      });

      const centralDirSize = centralParts.reduce((sum, p) => sum + p.length, 0);
      const eocd = new Uint8Array(22);
      const ev = new DataView(eocd.buffer);
      ev.setUint32(0, 0x06054b50, true);
      ev.setUint16(4, 0, true);
      ev.setUint16(6, 0, true);
      ev.setUint16(8, entries.length, true);
      ev.setUint16(10, entries.length, true);
      ev.setUint32(12, centralDirSize, true);
      ev.setUint32(16, offset, true);
      ev.setUint16(20, 0, true);

      return new Blob([...localParts, ...centralParts, eocd], { type: DOCX_MIME });
    }

    function buildDocxParagraphs(text, opts = {}) {
      const lines = String(text || '').split('\n');
      return lines.map(line => {
        const rPr = [
          opts.bold ? '<w:b/>' : '',
          opts.italic ? '<w:i/>' : '',
          opts.color ? `<w:color w:val="${opts.color}"/>` : '',
          opts.size ? `<w:sz w:val="${opts.size}"/><w:szCs w:val="${opts.size}"/>` : ''
        ].join('');
        const pPr = opts.align ? `<w:pPr><w:jc w:val="${opts.align}"/></w:pPr>` : '';
        return `<w:p>${pPr}<w:r><w:rPr>${rPr}</w:rPr><w:t xml:space="preserve">${xmlEscape(line)}</w:t></w:r></w:p>`;
      }).join('');
    }

    function buildWordDocument(rep) {
      const targetEmail = document.getElementById('inputEmail').value.trim();
      const siteTitle = rep.siteTitle && rep.siteTitle.trim() ? rep.siteTitle.trim() : 'Visita Técnica en Campo';
      const author = rep.author && rep.author.trim() ? rep.author.trim() : 'No especificado';
      const safeName = siteTitle.replace(/[^a-z0-9_-]/gi, '_').toLowerCase();
      const filename = `Reporte_Visita_${safeName}_${rep.dateStr.replace(/\//g, '-')}.docx`;

      const mediaEntries = [];
      const relsXmlList = [
        `<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>`
      ];

      let photoCount = 0;
      const bodyBlocks = [];

      bodyBlocks.push(`
        <w:tbl>
          <w:tblPr>
            <w:tblW w:w="9360" w:type="dxa"/>
            <w:tblCellMar>
              <w:top w:w="180" w:type="dxa"/><w:left w:w="220" w:type="dxa"/>
              <w:bottom w:w="180" w:type="dxa"/><w:right w:w="220" w:type="dxa"/>
            </w:tblCellMar>
          </w:tblPr>
          <w:tr>
            <w:tc>
              <w:tcPr><w:tcW w:w="9360" w:type="dxa"/><w:shd w:val="clear" w:color="auto" w:fill="0F172A"/></w:tcPr>
              ${buildDocxParagraphs('REPORTE DE VISITA EN CAMPO', { bold: true, color: 'FFFFFF', size: 32 })}
              ${buildDocxParagraphs('Levantamiento Fotográfico y Hallazgos Técnicos', { color: 'CBD5E1', size: 20 })}
            </w:tc>
          </w:tr>
        </w:tbl>
        <w:p/>
      `);

      const metaRows = [
        ['Sitio / Cliente:', siteTitle],
        ['Fecha de Visita:', rep.dateStr],
        ['Responsable:', author]
      ];
      if (targetEmail) metaRows.push(['Correo Destino:', targetEmail]);
      const totalPhotos = rep.items.filter(i => i.type === 'photo').length;
      metaRows.push(['Resumen:', `${rep.items.length} registro(s) en orden cronológico (${totalPhotos} fotografía(s) anotada(s))`]);

      const metaRowsXml = metaRows.map(([k, v]) => `
        <w:tr>
          <w:tc>
            <w:tcPr><w:tcW w:w="2800" w:type="dxa"/><w:shd w:val="clear" w:color="auto" w:fill="F1F5F9"/></w:tcPr>
            ${buildDocxParagraphs(k, { bold: true, color: '1E293B', size: 20 })}
          </w:tc>
          <w:tc>
            <w:tcPr><w:tcW w:w="6560" w:type="dxa"/></w:tcPr>
            ${buildDocxParagraphs(v, { color: '0F172A', size: 20 })}
          </w:tc>
        </w:tr>
      `).join('');

      bodyBlocks.push(`
        <w:tbl>
          <w:tblPr>
            <w:tblW w:w="9360" w:type="dxa"/>
            <w:tblBorders>
              <w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
              <w:left w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
              <w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
              <w:right w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
              <w:insideH w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
              <w:insideV w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
            </w:tblBorders>
            <w:tblCellMar>
              <w:top w:w="100" w:type="dxa"/><w:left w:w="140" w:type="dxa"/>
              <w:bottom w:w="100" w:type="dxa"/><w:right w:w="140" w:type="dxa"/>
            </w:tblCellMar>
          </w:tblPr>
          ${metaRowsXml}
        </w:tbl>
        <w:p/>
        ${buildDocxParagraphs('Desarrollo Cronológico de Hallazgos', { bold: true, color: '1E3A8A', size: 26 })}
      `);

      rep.items.forEach((item, idx) => {
        const num = idx + 1;
        const isPhoto = item.type === 'photo';
        let imageDrawingXml = '';

        if (isPhoto && item.finalImage) {
          photoCount++;
          const imgBytes = dataUrlToUint8Array(item.finalImage);
          const dims = getJpegDimensions(imgBytes);
          const mediaName = `image${photoCount}.jpg`;
          const rId = `rIdImg${photoCount}`;

          mediaEntries.push({ name: `word/media/${mediaName}`, data: imgBytes });
          relsXmlList.push(
            `<Relationship Id="${rId}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/${mediaName}"/>`
          );

          const maxWidthEmu = 5300000;
          const maxHeightEmu = 4200000;
          const ratio = Math.min(maxWidthEmu / dims.width, maxHeightEmu / dims.height);
          const cx = Math.round(dims.width * ratio);
          const cy = Math.round(dims.height * ratio);

          imageDrawingXml = `
            <w:p>
              <w:pPr><w:jc w:val="center"/></w:pPr>
              <w:r>
                <w:drawing>
                  <wp:inline distT="0" distB="0" distL="0" distR="0"
                    xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">
                    <wp:extent cx="${cx}" cy="${cy}"/>
                    <wp:docPr id="${photoCount}" name="Evidencia_${photoCount}"/>
                    <a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
                      <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
                        <pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">
                          <pic:nvPicPr>
                            <pic:cNvPr id="${photoCount}" name="${mediaName}"/>
                            <pic:cNvPicPr/>
                          </pic:nvPicPr>
                          <pic:blipFill>
                            <a:blip r:embed="${rId}"/>
                            <a:stretch><a:fillRect/></a:stretch>
                          </pic:blipFill>
                          <pic:spPr>
                            <a:xfrm><a:off x="0" y="0"/><a:ext cx="${cx}" cy="${cy}"/></a:xfrm>
                            <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
                          </pic:spPr>
                        </pic:pic>
                      </a:graphicData>
                    </a:graphic>
                  </wp:inline>
                </w:drawing>
              </w:r>
            </w:p>
          `;
        }

        const tags = [];
        if (item.system) tags.push(`Especialidad: ${item.system}`);
        if (Array.isArray(item.reqs) && item.reqs.length) tags.push(`Requerimientos: ${item.reqs.join(', ')}`);
        const metaTagXml = tags.length
          ? buildDocxParagraphs(tags.join('  |  '), { bold: true, color: '1E40AF', size: 19 })
          : '';

        const descXml = item.text
          ? buildDocxParagraphs(item.text, { color: '0F172A', size: 21 })
          : buildDocxParagraphs('Sin descripción adicional.', { italic: true, color: '64748B', size: 19 });

        const headerTitle = `#${num} — ${isPhoto ? `Evidencia Fotográfica #${photoCount}` : 'Nota de Campo'}`;

        bodyBlocks.push(`
          <w:tbl>
            <w:tblPr>
              <w:tblW w:w="9360" w:type="dxa"/>
              <w:tblBorders>
                <w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
                <w:left w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
                <w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
                <w:right w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
                <w:insideH w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
              </w:tblBorders>
              <w:tblCellMar>
                <w:top w:w="120" w:type="dxa"/><w:left w:w="160" w:type="dxa"/>
                <w:bottom w:w="120" w:type="dxa"/><w:right w:w="160" w:type="dxa"/>
              </w:tblCellMar>
            </w:tblPr>
            <w:tr>
              <w:trPr><w:cantSplit/></w:trPr>
              <w:tc>
                <w:tcPr><w:tcW w:w="6860" w:type="dxa"/><w:shd w:val="clear" w:color="auto" w:fill="F1F5F9"/></w:tcPr>
                ${buildDocxParagraphs(headerTitle, { bold: true, color: '0F172A', size: 21 })}
              </w:tc>
              <w:tc>
                <w:tcPr><w:tcW w:w="2500" w:type="dxa"/><w:shd w:val="clear" w:color="auto" w:fill="F1F5F9"/></w:tcPr>
                ${buildDocxParagraphs(`Hora: ${item.timeStr}`, { color: '475569', size: 19, align: 'right' })}
              </w:tc>
            </w:tr>
            <w:tr>
              <w:trPr><w:cantSplit/></w:trPr>
              <w:tc>
                <w:tcPr><w:tcW w:w="9360" w:type="dxa"/><w:gridSpan w:val="2"/></w:tcPr>
                ${metaTagXml}
                ${imageDrawingXml}
                ${descXml}
              </w:tc>
            </w:tr>
          </w:tbl>
          <w:p/>
        `);
      });

      const contentTypesXml = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-officedocument.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="jpg" ContentType="image/jpeg"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>`;

      const rootRelsXml = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>`;

      const docRelsXml = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  ${relsXmlList.join('\n  ')}
</Relationships>`;

      const stylesXml = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults>
    <w:rPrDefault>
      <w:rPr>
        <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>
        <w:sz w:val="22"/><w:szCs w:val="22"/>
      </w:rPr>
    </w:rPrDefault>
  </w:docDefaults>
</w:styles>`;

      const documentXml = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:body>
    ${bodyBlocks.join('\n')}
    <w:sectPr>
      <w:pgSz w:w="12240" w:h="15840"/>
      <w:pgMar w:top="1134" w:right="1020" w:bottom="1134" w:left="1020" w:header="720" w:footer="720" w:gutter="0"/>
    </w:sectPr>
  </w:body>
</w:document>`;

      const zipEntries = [
        { name: '[Content_Types].xml', data: contentTypesXml },
        { name: '_rels/.rels', data: rootRelsXml },
        { name: 'word/_rels/document.xml.rels', data: docRelsXml },
        { name: 'word/styles.xml', data: stylesXml },
        { name: 'word/document.xml', data: documentXml },
        ...mediaEntries
      ];

      const blob = createZipArchive(zipEntries);
      const docxFile = new File([blob], filename, { type: DOCX_MIME });
      return {
        blob,
        docxFile,
        filename,
        siteTitle,
        targetEmail,
        dateStr: rep.dateStr,
        author,
        itemCount: rep.items.length,
        photoCount: totalPhotos
      };
    }

    async function copyTextSilently(text) {
      try {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          await navigator.clipboard.writeText(text);
          return;
        }
      } catch (e) {}

      try {
        const ta = document.createElement('textarea');
        ta.value = text;
        ta.setAttribute('readonly', '');
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        document.body.removeChild(ta);
      } catch (e) {}
    }

    async function shareDocxReport(rep) {
      if (!rep || rep.items.length === 0) {
        showToast('Agrega al menos una foto o nota antes de generar el Word');
        return;
      }

      const docData = buildWordDocument(rep);
      lastGeneratedDoc = docData;

      const subject = `Reporte de Visita en Campo: ${docData.siteTitle} (${docData.dateStr})`;
      const summaryText = [
        `Reporte de Visita en Campo`,
        `Sitio / Cliente: ${docData.siteTitle}`,
        `Fecha: ${docData.dateStr}`,
        `Responsable: ${docData.author}`,
        docData.targetEmail ? `Correo Destino: ${docData.targetEmail}` : '',
        `Detalle: ${docData.itemCount} registro(s) (${docData.photoCount} foto(s) anotada(s))`,
        `Archivo adjunto: ${docData.filename}`
      ].filter(Boolean).join('\n');

      await copyTextSilently(summaryText);

      if (!navigator.onLine) {
        downloadWordBlob(docData);
        document.getElementById('wordFallbackMessage').textContent =
          `Sin conexión a internet: el archivo ${docData.filename} se guardó en Descargas de tu dispositivo. Cuando tengas señal, adjúntalo desde tu correo o WhatsApp.`;
        document.getElementById('wordFallbackModal').classList.add('open');
        return;
      }

      const canShareFiles = typeof navigator.canShare === 'function' && navigator.canShare({ files: [docData.docxFile] });
      if (canShareFiles && typeof navigator.share === 'function') {
        try {
          await navigator.share({
            files: [docData.docxFile],
            title: subject
          });
          return;
        } catch (err) {
          if (err && err.name === 'AbortError') return;
          try {
            await navigator.share({
              files: [docData.docxFile]
            });
            return;
          } catch (err2) {
            if (err2 && err2.name === 'AbortError') return;
          }
        }
      }

      downloadWordBlob(docData);
      document.getElementById('wordFallbackMessage').textContent =
        `Archivo ${docData.filename} guardado en Descargas. Adjúntalo con el ícono del clip en tu correo (resumen copiado al portapapeles).`;
      document.getElementById('wordFallbackModal').classList.add('open');

      setTimeout(() => {
        const mailtoUrl = `mailto:${encodeURIComponent(docData.targetEmail)}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(summaryText)}`;
        window.location.href = mailtoUrl;
      }, 450);
    }

    function downloadWordBlob(docData) {
      const url = URL.createObjectURL(docData.blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = docData.filename;
      a.click();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
      showToast(`Descargado: ${docData.filename}`);
    }

    document.getElementById('btnGenerateWord').addEventListener('click', () => {
      shareDocxReport(reportState);
    });

    document.getElementById('btnFallbackClose').addEventListener('click', () => {
      document.getElementById('wordFallbackModal').classList.remove('open');
    });

    document.getElementById('btnFallbackDownloadDoc').addEventListener('click', () => {
      if (lastGeneratedDoc) downloadWordBlob(lastGeneratedDoc);
    });

    document.getElementById('btnFallbackMailto').addEventListener('click', () => {
      if (!lastGeneratedDoc) return;
      const subject = `Reporte de Visita en Campo: ${lastGeneratedDoc.siteTitle} (${lastGeneratedDoc.dateStr})`;
      const body = [
        `Reporte de Visita en Campo`,
        `Sitio / Cliente: ${lastGeneratedDoc.siteTitle}`,
        `Fecha: ${lastGeneratedDoc.dateStr}`,
        `Responsable: ${lastGeneratedDoc.author}`,
        `Detalle: ${lastGeneratedDoc.itemCount} registro(s) (${lastGeneratedDoc.photoCount} foto(s) anotada(s))`,
        `Archivo adjunto: ${lastGeneratedDoc.filename}`
      ].join('\n');
      window.location.href = `mailto:${encodeURIComponent(lastGeneratedDoc.targetEmail)}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    });

    // Arrancar aplicación
    loadInitialState();
  </script>
</body>
</html>
