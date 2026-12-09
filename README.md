markdown
# Pipeline Preventa — Kanban Multi-PC + Management (`v2.0`)

## Descripción
Sistema Kanban en red local (LAN) para equipos de preventa y gerencia. Permite que múltiples PCs trabajen simultáneamente contra una base de datos SQLite centralizada (`pipeline.db`), con cuentas de usuario individuales y aislamiento estricto de tarjetas:
- **Usuarios estándar (`user`):** Solo pueden ver, crear, mover y editar sus propias tarjetas de proyectos y entrenamientos.
- **Administrador / Management (`admin`):** Visualiza las tarjetas de todos los usuarios, cuenta con un panel gerencial de carga de trabajo por persona/equipo, bandeja de aprobación de `Revisión Jefe`, reasignación de responsables y gestión de usuarios.

## Requisitos e Instalación
- **Requisitos:** **Python 3.8 o superior** en la PC o servidor Windows anfitrión. **No requiere librerías externas** (`pip install` no es necesario; usa únicamente la librería estándar de Python).
- **PCs clientes:** Cualquier navegador web moderno (Chrome, Edge, Firefox) sin instalar nada.
- **Instalación:** Descarga `server.py` en una carpeta fija (ej. `C:\PipelinePreventa\server.py`).

## Cómo usar

### 1. Iniciar el servidor (PC anfitrión)
Abre una terminal (CMD o PowerShell) en la carpeta del archivo y ejecuta:
```bash
python server.py
```
Opcionalmente puedes cambiar el puerto o ruta de base de datos:
```bash
python server.py --port 8080 --db C:\PipelinePreventa\pipeline.db
```
> **Nota sobre Firewall de Windows:** La primera vez que lo ejecutes, Windows Firewall pedirá permiso para Python en redes privadas. Acéptalo (o habilita el puerto TCP `8080`) para que las demás PCs de la oficina puedan conectarse.

### 2. Conectar las demás PCs
En la consola aparecerá la dirección de red local, por ejemplo:
- En la misma PC: `http://127.0.0.1:8080`
- En las demás PCs de la oficina: `http://192.168.1.X:8080`

### 3. Primer acceso y creación de usuarios
1. Inicia sesión con la cuenta inicial de administrador:
   - **Usuario:** `admin`
   - **Contraseña:** `admin123`
2. Cambia la contraseña desde el botón `🔑` en la barra superior.
3. Abre **`👥 Usuarios`** para crear las cuentas individuales de cada ingeniero o equipo (definiendo usuario, nombre, área/equipo, rol `Usuario` o `Admin`, y contraseña).

### 4. Funciones del Tablero y Management
- **Proyectos y Entrenamientos:** Crea oportunidades con `+ Nuevo Proyecto` o capacitaciones en color violeta con `🎓 + Entrenamiento`.
- **Privacidad por usuario:** Cada usuario ve exclusivamente sus tarjetas.
- **Vista Management (`👔 Management`):** Exclusiva para administradores; muestra carga laboral por miembro, tabla de seguimiento en tiempo real y bandeja rápida de **`Revisión Jefe`** para aprobar (`✅ Aprobar (Enviada)`) o devolver (`↩️ Devolver`).
- **Respaldo y Reportes:** Exporta reportes en Excel/CSV (`📊 Excel`), respaldos JSON (`💾 Respaldo`) o copia un resumen ejecutivo (`📤 Resumen`). Además puedes respaldar directamente el archivo `pipeline.db`.

## Historial de Versiones (Changelog)
- **`v2.0` (2026-12-09):**
  - Migración a arquitectura Cliente-Servidor LAN en Python (`server.py` + SQLite `WAL`) sin dependencias externas.
  - Sistema de autenticación con usuarios, roles (`admin` / `user`), cambio de contraseña y aislamiento estricto de tarjetas por propietario en backend y frontend.
  - Nueva interfaz **`👔 Management`** (carga por usuario, seguimiento global y bandeja rápida de `Revisión Jefe`), filtro por usuario/equipo, reasignación de tarjetas y gestión de cuentas (`👥 Usuarios`).
  - Actualización automática cada 8 segundos entre PCs conectadas.
- **`v1.3` (2026-12-09):**
  - Se agregó el botón **`🎓 + Entrenamiento`** en la barra superior y selector de tipo (`Proyecto` / `Entrenamiento`) dentro del modal.
  - Diferenciación visual en color violeta, KPI `🎓 Entren.`, filtro rápido y columna `Tipo` en exportación CSV.
- **`v1.2`:**
  - Tablero Kanban de 8 etapas con prioridades, subsistemas por tecnología, bloqueos, bitácora cronológica, resumen ejecutivo, exportación CSV/JSON, casos de prueba y sincronización opcional con Firebase.