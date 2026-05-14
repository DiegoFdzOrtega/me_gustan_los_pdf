# me_gustan_los_pdf

Proyecto completo para gestionar archivos PDF con Python y PHP. Esta solución incluye:

- Herramienta CLI avanzada para dividir, unir, extraer páginas e inspeccionar PDFs.
- Ejemplos de integración con PHP mediante una interfaz web básica.
- Scripts legacy actualizados para reutilizar la herramienta central `pdf_tool.py`.
- Archivos de configuración y setup para Windows y Linux/Mac.

## Requisitos

- Python 3.11+
- Biblioteca `pypdf`
- Navegador web para el demo PHP
- Servidor local compatible con PHP (XAMPP, WAMP, MAMP, etc.)

## Instalación rápida

### En Linux / Mac

```bash
cd me_gustan_los_pdf
chmod +x setup.sh
./setup.sh
```

### En Windows

```bat
cd me_gustan_los_pdf
setup.bat
```

## Uso de la herramienta CLI

### Dividir un PDF en páginas individuales

```bash
python pdf_tool.py split BOE-A-2023-13221.pdf --output-dir paginas --prefix boe_page --zip --json
```

### Unir varios PDFs en un único archivo

```bash
python pdf_tool.py merge --output resultado.pdf paginas/*.pdf
```

### Extraer páginas concretas

```bash
python pdf_tool.py extract BOE-A-2023-13221.pdf --pages 1-3,5 --output extraccion.pdf
```

### Obtener información del PDF

```bash
python pdf_tool.py info BOE-A-2023-13221.pdf
```

## Estructura del proyecto

- `pdf_tool.py`: herramienta principal modular y ampliable.
- `requirements.txt`: dependencias del proyecto.
- `setup.sh` / `setup.bat`: scripts de instalación rápida.
- `001-dividir.py`, `002-parametro de entrada.py`, `003-unir pdf.py`, `004-holamundo.py`: scripts de ejemplo que usan la herramienta central.
- `005-php llama a python.php`: ejemplo de cómo ejecutar Python desde PHP.
- `006-aplicacion/`: demo simple de subida de PDF y procesamiento.
- `007-php y python/`: demo funcional de PHP que invoca un script Python para dividir un PDF y generar un ZIP.
- `paginas/`: carpeta de salida para archivos PDF generados.
- `resultado.pdf`: ejemplo de PDF resultante.

## Demo web

### 006-aplicacion

Esta carpeta contiene una interfaz básica para subir un PDF y ver el resultado de la operación.

### 007-php y python

Ejemplo más avanzado de integración entre PHP y Python, donde el backend PHP ejecuta un script Python que divide el PDF y crea un ZIP descargable.

## Buenas prácticas implementadas

- Uso de `sys.executable` para ejecutar Python desde los scripts legacy.
- Comandos claros y reutilizables en `pdf_tool.py`.
- Estructura de proyecto más limpia y profesional.
- Documentación mejorada para uso rápido y extensiones futuras.

## Extensiones futuras sugeridas

- Añadir generación de miniaturas de páginas PDF.
- Crear una interfaz web completa con subida de archivos y selección de operaciones.
- Soportar conversión de PDF a imágenes (PNG/JPEG).
- Añadir validación de contenido OCR para extraer texto.

## Uso recomendado

1. Activa el entorno virtual.
2. Ejecuta `python pdf_tool.py split ...` para dividir documentos.
3. Usa `python pdf_tool.py merge ...` para concatenar múltiples PDFs.
4. Prueba el demo en `007-php y python` si quieres ver integración con PHP.

---

## Créditos

Proyecto refinado para mejorar la gestión de PDF y facilitar el uso combinado de Python y PHP.
