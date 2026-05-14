#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python 002-parametro de entrada.py archivo.pdf")
        sys.exit(1)

    input_pdf = Path(sys.argv[1])
    output_dir = Path("paginas")
    prefix = input_pdf.stem

    cmd = [
        sys.executable,
        str(Path(__file__).parent / "pdf_tool.py"),
        "split",
        str(input_pdf),
        "--output-dir",
        str(output_dir),
        "--prefix",
        prefix,
    ]

    subprocess.run(cmd, check=True)
