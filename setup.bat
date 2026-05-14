@echo off
REM Setup rápido para el proyecto me_gustan_los_pdf

echo == Configurando proyecto me_gustan_los_pdf ==

where python >nul 2>&1
if errorlevel 1 (
    echo Error: no se encontro Python 3. Instala Python 3.11+ antes de continuar.
    exit /b 1
)

if not exist venv (
    python -m venv venv
    echo Entorno virtual creado en .\venv
) else (
    echo Entorno virtual ya existe en .\venv
)

ncall venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt

necho.
echo Instalacion completada. Para activar el entorno usa:
echo   call venv\Scripts\activate.bat
echo Luego puedes ejecutar los comandos del proyecto, por ejemplo:
echo   python pdf_tool.py split BOE-A-2023-13221.pdf --output-dir paginas
