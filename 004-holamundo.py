#!/usr/bin/env python3
from pathlib import Path
from pdf_tool import pdf_info

if __name__ == "__main__":
    sample_pdf = Path(__file__).parent / "BOE-A-2023-13221.pdf"
    if sample_pdf.exists():
        pdf_info(sample_pdf)
    else:
        print("Archivo de ejemplo no encontrado: BOE-A-2023-13221.pdf")
