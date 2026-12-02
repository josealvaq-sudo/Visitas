# 📐 Reporte de Visita en Campo

![PWA](https://img.shields.io/badge/PWA-Instalable-1d4ed8?style=for-the-badge&logo=pwa&logoColor=white)
![Zero Dependencies](https://img.shields.io/badge/Dependencias-Cero%20(100%25%20Nativo)-059669?style=for-the-badge)
![Export](https://img.shields.io/badge/Exportación-Word%20(.docx)-2563eb?style=for-the-badge&logo=microsoftword&logoColor=white)
![Offline Ready](https://img.shields.io/badge/Almacenamiento-LocalStorage-0f172a?style=for-the-badge)

[![Abrir Aplicación Web](https://img.shields.io/badge/🚀_ABRIR_APLICACIÓN_EN_VIVO-2563eb?style=for-the-badge)](https://josealvaq-sudo.github.io/Visitas/)

Aplicación web progresiva (**PWA**) de archivo único diseñada para realizar **levantamientos fotográficos y técnicos en campo** desde el teléfono, tablet o computadora, permitiendo anotar fotografías al instante, dictar observaciones por voz y generar un informe profesional en formato **Microsoft Word (`.docx`)** con un solo toque.

---

## ✨ Características Principales

* **📸 Captura y Editor Táctil Integrado:** Toma fotografías con la cámara o cárgalas desde la galería y dibuja sobre ellas (lápiz libre, flechas, círculos y cuadros) en 5 colores y 3 grosores distintos.
* **🎙️ Dictado por Voz Nativo:** Añade descripciones a tus fotos o notas de texto usando el micrófono del dispositivo (*Web Speech API* en español).
* **🏷️ Etiquetado Técnico Rápido:** Clasifica cada hallazgo por **Especialidad** (CCTV, Control de Acceso, Detección de Incendio, Intrusión, BMS/HVAC, Canalización/Eléctrico) y **Requerimientos** (*Punto nuevo*, *Reemplazo*, *Requiere ducto*, *Punto eléctrico*, *Altura > 3.5m*).
* **📄 Generador Nativo de Word (`.docx`):** Construye un archivo OpenXML (ECMA-376) auténtico directamente en el navegador—sin servidores externos—con tabla de datos generales, fotografías incrustadas y secuencia cronológica.
* **📲 Compartir Directo o Descarga:** Envía el `.docx` directamente por correo o WhatsApp mediante la *Web Share API* en móviles, o descárgalo con correo prellenado (`mailto:`) en PC.
* **💾 Historial Local y Modo Offline:** Guarda automáticamente el progreso en `localStorage` y permite archivar múltiples visitas para consultarlas, editarlas o reexportarlas más tarde.

---

## 🚀 Cómo Usar la Aplicación

Accede directamente desde cualquier navegador en: **[https://josealvaq-sudo.github.io/Visitas/](https://josealvaq-sudo.github.io/Visitas/)**

### 1️⃣ Configuración Inicial del Reporte
En el panel **Datos del Reporte**:
1. Selecciona la **Fecha de la visita** (por defecto toma la fecha actual).
2. Ingresa el **Correo Destino** (se guarda automáticamente para futuras visitas; usa el botón *Editar* si necesitas cambiarlo).
3. Completa el **Título / Cliente / Sitio** y el **Responsable del levantamiento**.

---

### 2️⃣ Captura de Evidencia en Campo
Utiliza los tres botones principales para registrar hallazgos en orden cronológico:

| Acción | Botón | Función |
| :--- | :--- | :--- |
| **Fotografía en vivo** | **Tomar Foto** | Abre la cámara trasera del dispositivo y lleva la captura directo al editor táctil. |
| **Imagen existente** | **Galería** | Permite seleccionar planos o fotos guardadas en el dispositivo para anotarlas. |
| **Observación escrita** | **Nota Texto** | Crea un registro cronológico sin imagen para apuntes generales o acuerdos en sitio. |

---

### 3️⃣ Anotación sobre Fotografías (Editor Táctil)
Al capturar o importar una imagen, se abre el lienzo de edición a pantalla completa:

1. **Dibuja sobre la foto:** Elige entre **Lápiz**, **Flecha**, **Círculo** o **Cuadro**, selecciona el color (`Rojo`, `Amarillo`, `Verde`, `Azul`, `Blanco`) y ajusta el grosor del trazo. Usa **Deshacer** o **Limpiar** si necesitas corregir.
2. **Clasifica el punto:** Selecciona la **Especialidad** y marca los chips de **Requerimientos** aplicables.
3. **Describe el hallazgo:** Escribe en el campo inferior o toca el ícono del **Micrófono 🎙️** para dictar la nota por voz.
4. Toca **✓ Guardar Foto en Reporte** para añadirla a la secuencia.

> 💡 **Tip:** En cualquier momento puedes volver a editar el texto, las etiquetas o volver a rayar una fotografía ya guardada desde su tarjeta en la **Secuencia del Reporte**.

---

### 4️⃣ Generar y Enviar el Informe Word (`.docx`)
Cuando finalices el recorrido, utiliza la barra inferior fija:

* **Generar y Enviar Word (`.docx`):**
  * **En Android / iOS:** Abre el menú nativo para compartir adjuntando el archivo `.docx` listo para enviar por Gmail, Outlook o WhatsApp, y copia automáticamente el resumen del reporte al portapapeles.
  * **En PC / Navegadores de escritorio:** Descarga el archivo `.docx` en tu carpeta de *Descargas* y abre tu cliente de correo con el destinatario, asunto y resumen prellenados.
* **Guardar:** Archiva la visita en la pestaña **Historial Guardado** para conservar un respaldo en el dispositivo.
* **Nuevo (en cabecera):** Limpia el área de trabajo para comenzar una nueva inspección desde cero.

---

## 📱 Instalación como App (PWA)

Puedes instalar **Reporte Campo** en la pantalla de inicio de tu teléfono o tablet para usarla a pantalla completa y sin depender de conexión a internet:

* **Android (Google Chrome / Brave):** Entra a [https://josealvaq-sudo.github.io/Visitas/](https://josealvaq-sudo.github.io/Visitas/) y toca el botón **Instalar App** en la esquina superior derecha, o abre el menú del navegador (`⋮`) → **Instalar aplicación**.
* **iPhone / iPad (Safari):** Entra al enlace, toca el botón **Compartir** (`□↑`) → **Agregar a la pantalla principal**.

---

## 🛠️ Arquitectura y Despliegue

Al estar desarrollada en un **único archivo HTML autónomo** (con generación dinámica de íconos Canvas y manifiesto PWA integrado), no requiere compilación ni backend:

1. Alojada directamente en **GitHub Pages** bajo HTTPS (requerido para habilitar la cámara, el micrófono y la instalación PWA).
2. Toda la información y fotografías procesadas permanecen localmente en el dispositivo del usuario (`localStorage`).
