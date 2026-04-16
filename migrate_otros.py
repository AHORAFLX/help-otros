"""
migrate_otros.py
================
Wrapper específico para descargar en un solo flujo los productos:
- OTROS
- SC0
- TPV

Notas:
- "SCO" en la petición se corresponde con el producto "SC0" en la BDD.
- reutiliza migrate.py como motor base
- conserva el puente a author_articles.py que ya vive dentro de migrate.py

Uso:
    python migrate_otros.py
    python migrate_otros.py --output-dir . --clean-output
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


PRODUCTS = ["OTROS", "SC0", "TPV"]


def build_base_cmd(args: argparse.Namespace, script_path: Path, product: str) -> list[str]:
    cmd = [
        sys.executable,
        "-u",
        str(script_path),
        "--env-file",
        str(args.env_file),
        "--output-dir",
        str(args.output_dir),
        "--product",
        product,
    ]
    if args.connection_string.strip():
        cmd.extend(["--connection-string", args.connection_string.strip()])
    return cmd


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Descarga OTROS + SC0 + TPV reutilizando migrate.py."
    )
    parser.add_argument(
        "--connection-string",
        default="",
        help="ODBC Connection string de SQL Server",
    )
    parser.add_argument(
        "--env-file",
        default=".env",
        help="Archivo .env con la connection string",
    )
    parser.add_argument(
        "--output-dir",
        default=".",
        help="Directorio base donde se generará la carpeta docs",
    )
    parser.add_argument(
        "--clean-output",
        action="store_true",
        help="Borrar output antes de generar",
    )
    args = parser.parse_args()

    script_path = Path(__file__).resolve().parent / "migrate.py"

    print("================================================================")
    print(" Lanzando migrate.py específico para OTROS + SC0 + TPV en bloque ")
    print("================================================================")
    print(f"[*] Output: {Path(args.output_dir).resolve()}")
    print(f"[*] Productos: {', '.join(PRODUCTS)}")

    for index, product in enumerate(PRODUCTS):
        cmd = build_base_cmd(args, script_path, product)
        if args.clean_output and index == 0:
            cmd.append("--clean-output")

        print("----------------------------------------------------------------")
        print(f"[*] Ejecutando producto: {product}")
        print(f"[*] Comando: {' '.join(cmd)}")
        completed = subprocess.run(cmd, check=False)
        if completed.returncode:
            return int(completed.returncode or 1)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
