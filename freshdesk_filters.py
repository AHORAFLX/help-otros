"""
freshdesk_filters.py
====================
Qué artículos de Freshdesk se pueden publicar en el sitio MkDocs.

Un artículo NO se publica si:
- es un borrador (``status`` = 1; publicado es 2), o
- su carpeta no es visible para todos en Freshdesk (``visibility`` distinta
  de 1: solo usuarios con sesión, solo agentes o empresas concretas).

Mismo criterio que ERPdocs/migrate.py (DRAFT_STATUS / VISIBILIDAD_PUBLICA).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

#: ``status`` de un borrador en Freshdesk. Publicado es 2. Si la clave no
#: viene en el JSON se asume publicado: el peor caso es no filtrar, nunca
#: dejar de publicar todo el sitio en silencio.
DRAFT_STATUS = 1
#: ``visibility`` de una carpeta visible para todos.
VISIBILIDAD_PUBLICA = 1

ERRORS_LOG_NAME = 'articulos_con_error.txt'

#: Carpetas de ``docs/`` donde se apartan, con su mismo árbol
#: Categoría/Carpeta, los artículos que no se publican. ``mkdocs.yml`` las
#: excluye con ``exclude_docs``: están en el repo por si alguien las reclama,
#: pero no llegan al sitio. Para publicar uno basta con hacerlo visible en
#: Freshdesk y regenerar.
DRAFTS_FOLDER = '_borradores'
HIDDEN_FOLDER = '_ArticulosSinVisibilidad'
APART_FOLDERS = (DRAFTS_FOLDER, HIDDEN_FOLDER)


def load_folder_visibility(cursor) -> dict[str, int]:
    """``visibility`` de cada carpeta de Freshdesk, por id."""
    visibilidad: dict[str, int] = {}
    cursor.execute('SELECT JSONDATA FROM [dbo].[freshdesk_folders] WHERE JSONDATA IS NOT NULL')
    for row in cursor.fetchall():
        try:
            data = json.loads(row[0])
        except (json.JSONDecodeError, TypeError):
            continue
        fid = str(data.get('Id') or data.get('id') or '')
        valor = data.get('Visibility', data.get('visibility'))
        if fid and valor is not None:
            try:
                visibilidad[fid] = int(valor)
            except (TypeError, ValueError):
                continue
    return visibilidad


def article_status(articulo: dict) -> int | None:
    valor = articulo.get('Status', articulo.get('status'))
    try:
        return int(valor) if valor is not None else None
    except (TypeError, ValueError):
        return None


def motivo_no_publicable(articulo: dict, visibilidad: dict[str, int]) -> str:
    """Devuelve '' si el artículo se publica, o el motivo por el que no."""
    if article_status(articulo) == DRAFT_STATUS:
        return 'borrador'
    folder_id = str(articulo.get('FolderId') or articulo.get('folder_id') or '')
    vis = visibilidad.get(folder_id)
    if vis is not None and vis != VISIBILIDAD_PUBLICA:
        return f'carpeta privada (visibility={vis})'
    return ''


def carpeta_aparte(motivo: str) -> str:
    """Carpeta de ``docs/`` a la que va un artículo no publicable.

    Un borrador va siempre a ``_borradores``, esté o no en carpeta privada.
    """
    return DRAFTS_FOLDER if motivo == 'borrador' else HIDDEN_FOLDER


def ruta_aparte(docs_folder: Path, ruta_publica: Path, motivo: str) -> Path:
    """Ruta del artículo dentro de su carpeta aparte, con el mismo árbol."""
    rel = Path(ruta_publica).resolve().relative_to(docs_folder.resolve())
    return docs_folder / carpeta_aparte(motivo) / rel


def es_aparte(path: Path, docs_folder: Path) -> bool:
    """True si ``path`` está dentro de una carpeta que no se publica."""
    try:
        rel = Path(path).resolve().relative_to(docs_folder.resolve())
    except ValueError:
        return False
    return bool(rel.parts) and rel.parts[0] in APART_FOLDERS


def prune_unpublishable(paths: Iterable[Path], docs_folder: Path) -> int:
    """Borra los .md ya generados de artículos que no se deben publicar."""
    borrados = 0
    docs_root = docs_folder.resolve()
    for path in paths:
        try:
            resolved = Path(path).resolve()
            resolved.relative_to(docs_root)
        except ValueError:
            continue
        if resolved.suffix == '.md' and resolved.is_file():
            resolved.unlink()
            borrados += 1
            parent = resolved.parent
            while parent != docs_root and parent.is_dir() and not any(parent.iterdir()):
                parent.rmdir()
                parent = parent.parent
    return borrados


def append_error_log(output_dir: Path, script: str, art_id: str, title: str, error: BaseException) -> None:
    """Anota un artículo que no se ha podido generar, para que no se pierda en silencio."""
    log_path = output_dir / ERRORS_LOG_NAME
    with open(log_path, 'a', encoding='utf-8') as f:
        f.write(f'[{script}] {art_id} | {title} | {type(error).__name__}: {error}\n')
