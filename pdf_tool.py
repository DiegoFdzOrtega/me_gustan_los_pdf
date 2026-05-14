#!/usr/bin/env python3
"""Herramienta de línea de comandos para trabajar con archivos PDF."""

import argparse
import json
import zipfile
from pathlib import Path
from typing import List, Optional, Tuple

from pypdf import PdfReader, PdfWriter


def split_pdf(input_path: Path, output_dir: Path, prefix: str = "page") -> Tuple[Path, List[Path]]:
    output_dir.mkdir(parents=True, exist_ok=True)
    reader = PdfReader(input_path)
    pages: List[Path] = []

    for i, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)

        output_file = output_dir / f"{prefix}_{i:03}.pdf"
        with open(output_file, "wb") as f:
            writer.write(f)
        pages.append(output_file)

    print(f"✅ {len(pages)} páginas exportadas en: {output_dir}")
    return output_dir, pages


def create_zip_archive(files: List[Path], zip_path: Path) -> Path:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zipf:
        for file_path in files:
            zipf.write(file_path, arcname=file_path.name)
    print(f"✅ ZIP creado en: {zip_path}")
    return zip_path


def merge_pdfs(input_paths: List[Path], output_path: Path) -> Path:
    writer = PdfWriter()
    for input_path in input_paths:
        if not input_path.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {input_path}")
        reader = PdfReader(input_path)
        for page in reader.pages:
            writer.add_page(page)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "wb") as f:
        writer.write(f)

    print(f"✅ PDF combinado creado en: {output_path}")
    return output_path


def extract_pages(input_path: Path, pages_spec: str, output_path: Path) -> Path:
    reader = PdfReader(input_path)
    writer = PdfWriter()
    page_numbers = parse_page_ranges(pages_spec, len(reader.pages))

    for page_number in page_numbers:
        writer.add_page(reader.pages[page_number])

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "wb") as f:
        writer.write(f)

    print(f"✅ Páginas extraídas en: {output_path}")
    return output_path


def pdf_info(input_path: Path) -> None:
    reader = PdfReader(input_path)
    print(f"Archivo: {input_path}")
    print(f"Páginas: {len(reader.pages)}")
    if reader.metadata:
        print("Metadatos:")
        for key, value in reader.metadata.items():
            print(f"  {key}: {value}")
    else:
        print("Metadatos: no disponibles")


def parse_page_ranges(pages_spec: str, total_pages: int) -> List[int]:
    pages = []
    for part in pages_spec.split(","):
        if "-" in part:
            start, end = part.split("-", 1)
            start_page = int(start.strip())
            end_page = int(end.strip())
            if start_page < 1 or end_page > total_pages:
                raise ValueError("Rango de páginas fuera de los límites del PDF")
            pages.extend(range(start_page - 1, end_page))
        else:
            page_number = int(part.strip())
            if page_number < 1 or page_number > total_pages:
                raise ValueError("Número de página fuera de los límites del PDF")
            pages.append(page_number - 1)
    return sorted(set(pages))


def collect_input_files(patterns: List[str]) -> List[Path]:
    files: List[Path] = []
    for pattern in patterns:
        files.extend(sorted(Path().glob(pattern)))
    if not files:
        raise FileNotFoundError("No se encontraron archivos PDF usando los patrones dados")
    return [p for p in files if p.suffix.lower() == ".pdf"]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Herramienta PDF para dividir, unir y extraer páginas."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    split_parser = subparsers.add_parser("split", help="Dividir un PDF en páginas individuales")
    split_parser.add_argument("input", type=Path, help="Archivo PDF de entrada")
    split_parser.add_argument("--output-dir", type=Path, default=Path("paginas"), help="Carpeta de salida")
    split_parser.add_argument("--prefix", default="page", help="Prefijo de los archivos generados")
    split_parser.add_argument("--zip", action="store_true", help="Empaquetar las páginas en un ZIP")
    split_parser.add_argument("--zip-file", type=Path, help="Ruta de salida del archivo ZIP")
    split_parser.add_argument("--json", action="store_true", help="Imprimir salida en JSON")

    merge_parser = subparsers.add_parser("merge", help="Unir varios PDFs en un solo archivo")
    merge_parser.add_argument("inputs", nargs="+", help="Ruta de archivos PDF o patrones glob")
    merge_parser.add_argument("--output", type=Path, default=Path("resultado.pdf"), help="Archivo PDF de salida")

    extract_parser = subparsers.add_parser("extract", help="Extraer páginas específicas de un PDF")
    extract_parser.add_argument("input", type=Path, help="Archivo PDF de entrada")
    extract_parser.add_argument("--pages", required=True, help="Rango de páginas (por ejemplo, 1-3,5)")
    extract_parser.add_argument("--output", type=Path, default=Path("extract.pdf"), help="Archivo PDF de salida")

    info_parser = subparsers.add_parser("info", help="Mostrar información básica del PDF")
    info_parser.add_argument("input", type=Path, help="Archivo PDF de entrada")

    args = parser.parse_args()

    if args.command == "split":
        output_dir, pages = split_pdf(args.input, args.output_dir, args.prefix)
        zip_path = None
        if args.zip:
            zip_path = args.zip_file or (args.output_dir / f"{args.prefix}_pages.zip")
            create_zip_archive(pages, zip_path)

        if args.json:
            result = {
                "ok": True,
                "command": "split",
                "input": str(args.input),
                "output_dir": str(output_dir),
                "files": [str(path) for path in pages],
                "count": len(pages),
            }
            if zip_path is not None:
                result["zip"] = str(zip_path)
            print(json.dumps(result, ensure_ascii=False))
    elif args.command == "merge":
        input_files = collect_input_files(args.inputs)
        merge_pdfs(input_files, args.output)
    elif args.command == "extract":
        extract_pages(args.input, args.pages, args.output)
    elif args.command == "info":
        pdf_info(args.input)


if __name__ == "__main__":
    main()
