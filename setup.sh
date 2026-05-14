#!/bin/bash
# Setup rápido para el proyecto me_gustan_los_pdf

set -e

echo "== Configurando proyecto me_gustan_los_pdf =="

if ! command -v python3 &> /dev/null; then
    echo "Error: no se encontró Python 3. Instala Python 3.11+ antes de continuar."
    exit 1
fi

if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "Entorno virtual creado en ./venv"
else
    echo "Entorno virtual ya existe en ./venv"
fi

source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "Instalación completada. Para activar el entorno usa:"
echo "  source venv/bin/activate"
echo "Luego puedes ejecutar los comandos del proyecto, por ejemplo:"
echo "  python pdf_tool.py split BOE-A-2023-13221.pdf --output-dir paginas"
