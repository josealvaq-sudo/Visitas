
## 3. Archivo de Documentación (`README.md`)

```markdown
# Reporte de Visita en Campo (PWA Offline)

Aplicación web progresiva (PWA) diseñada para levantamientos técnicos y visitas en campo desde teléfonos y tablets (**Android e iOS**), con soporte completo para trabajar **sin conexión a internet** y generar documentos nativos de **Microsoft Word (`.docx`)** directamente en el dispositivo.

## Archivos del Repositorio

- `index.html`: Aplicación completa autocontenida (interfaz, estilos, editor fotográfico, base de datos `IndexedDB`, respaldo JSON y generador de `.docx`).
- `sw.js`: Service Worker para almacenar la app en caché y permitir abrirla en Android/iOS sin internet.
- `README.md`: Documentación e instrucciones de instalación.

## Características Principales

- **Funcionamiento 100% Offline:** Toma fotografías, realiza anotaciones gráficas sobre ellas, redacta observaciones, guarda múltiples visitas y genera el archivo `.docx` aunque el teléfono esté en modo avión o en sitios sin cobertura.
- **Almacenamiento Ampliado en `IndexedDB`:** Guarda gran cantidad de fotos y visitas en el historial sin chocar con el límite de 5 MB de `localStorage` (con migración automática de datos previos).
- **Editor Táctil sobre Fotografía:** Lápiz, flecha, círculo y cuadro en 5 colores y 3 grosores, más etiquetas de especialidad (CCTV, Control de Acceso, Incendio, Intrusión, BMS/HVAC, Canalización) y chips de requerimientos.
- **Generación Nativa de Word (`.docx`):** Construye el archivo OpenXML con todas las imágenes incrustadas en orden cronológico sin servidores externos.
- **Respaldo Portátil (JSON):** Exporta e importa todas tus visitas y configuraciones en un archivo `.json`.

## Guía Rápida de Uso

1. Sube `index.html` y `sw.js` juntos a tu repositorio de GitHub Pages.
2. Abre la app **al menos una vez con internet** para que el Service Worker guarde la aplicación en caché (verifica en **Offline / Respaldo** que aparezca *"Activo (100% listo sin internet)"*).
3. Completa fecha, correo destino, sitio/cliente y responsable.
4. Usa **Tomar Foto**, **Galería** o **Nota Texto** para registrar hallazgos en orden cronológico.
5. Pulsa **Guardar** en la barra inferior para archivar el recorrido en el **Historial**.
6. Pulsa **Generar Word (.docx)**:
   - **Con internet:** se abrirá la hoja de compartir de Android/iOS para enviarlo por Gmail, Outlook o WhatsApp.
   - **Sin internet:** se guardará automáticamente en la carpeta **Descargas** de tu dispositivo para enviarlo al recuperar señal.

## Instalación en Dispositivos Móviles

### Android (Google Chrome)
1. Abre la URL de GitHub Pages en **Chrome**.
2. Toca el botón **Instalar** en la barra superior (o el menú **⋮** de Chrome y selecciona **"Instalar aplicación"** / **"Agregar a la pantalla principal"**).
3. Confirma y la app quedará instalada con su ícono de plano técnico, lista para abrirse sin internet.

### iPhone / iPad (Safari)
1. Abre la URL de GitHub Pages en **Safari**.
2. Toca el botón **Compartir** (cuadro con flecha hacia arriba).
3. Selecciona **"Agregar a inicio"** y pulsa **Agregar**.

## Historial de Versiones (Changelog)

- **v2.0:**
  - Soporte PWA offline completo mediante registro de `./sw.js` (con descarga de `sw.js` integrada como respaldo).
  - Migración del almacenamiento principal e historial a `IndexedDB` con solicitud de persistencia y migración automática desde `localStorage`.
  - Corrección de rutas absolutas (`start_url`, `scope`, `id`) e íconos `any` / `maskable` en el manifiesto dinámico para instalación WebAPK en Android Chrome.
  - Indicador en vivo de red (`En línea` / `Sin internet`), descarga local automática de `.docx` offline y módulo de **Exportar / Restaurar respaldo (.json)**.
  - Soporte de áreas seguras (`viewport-fit=cover`, `env(safe-area-inset-*)`) y prevención de zoom en inputs (`16px`).
- **v1.0:**
  - Versión inicial con captura fotográfica, editor táctil sobre Canvas, dictado por voz, historial en `localStorage` y generador nativo de `.docx`.
```