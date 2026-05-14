#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python 003-unir pdf.py salida.pdf archivo1.pdf [archivo2.pdf ...]")
        sys.exit(1)

    output_pdf = Path(sys.argv[1])
    input_files = [Path(p) for p in sys.argv[2:]]

    cmd = [
        sys.executable,
        str(Path(__file__).parent / "pdf_tool.py"),
        "merge",
        "--output",
        str(output_pdf),
    ] + [str(path) for path in input_files]

    subprocess.run(cmd, check=True)
