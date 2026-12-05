#!/usr/bin/env python3
"""Inventário de referências científicas do site Enciclopédia Materna.

Escaneia os arquivos Markdown de referências em _posts/, lista a contagem
por tema (para identificar lacunas) e extrai URLs, DOIs e títulos H2 para
evitar recomendações duplicadas durante a curadoria.

Uso:
  python inventory_refs.py                   # Resumo compacto por arquivo + URLs/DOIs
  python inventory_refs.py --json            # Saída completa em JSON
  python inventory_refs.py --check <termo>   # Verifica se URL/DOI/título já existe
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

EXCLUDED_STEM_PREFIXES = ("2023-10-27-indicacoes-",)
DOI_RE = re.compile(r"\b(10\.\d{4,9}/[^\s\)\]>\"'`]+)", re.IGNORECASE)
H2_LINK_RE = re.compile(r"^##\s+\[(.+?)\]\((https?://\S+)\)\s*$")
H2_PLAIN_RE = re.compile(r"^##\s+(.+?)\s*$")
ANY_URL_RE = re.compile(r"https?://[^\s\)\]>\"']+")


def find_repo_root() -> Path:
    """Resolve a raiz do repositório a partir do script ou do CWD."""
    script_path = Path(__file__).resolve()
    for parent in [script_path.parent, *script_path.parents]:
        if (parent / "_posts").is_dir() and (parent / "_config.yml").is_file():
            return parent
    cwd = Path.cwd()
    if (cwd / "_posts").is_dir():
        return cwd
    raise FileNotFoundError("Diretório _posts/ não encontrado a partir do workspace atual.")


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Parser leve de frontmatter YAML para os campos usados pelo Jekyll."""
    if not text.startswith("---"):
        return {}, text
    parts = re.split(r"^---\s*$", text, maxsplit=2, flags=re.MULTILINE)
    if len(parts) < 3:
        return {}, text

    raw_fm, body = parts[1], parts[2]
    data: dict[str, Any] = {}
    current_list_key: str | None = None

    for line in raw_fm.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- ") and current_list_key:
            data.setdefault(current_list_key, []).append(stripped[2:].strip().strip('"').strip("'"))
            continue
        if ":" in line and not line.startswith(" "):
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if val == "":
                data[key] = []
                current_list_key = key
            else:
                data[key] = val
                current_list_key = None

    return data, body


def normalize_url(url: str) -> str:
    return url.strip().rstrip("/").lower()


def normalize_doi(doi: str) -> str:
    return doi.strip().rstrip(".,;").lower()


def extract_references(md_path: Path) -> dict[str, Any] | None:
    text = md_path.read_text(encoding="utf-8", errors="replace")
    fm, body = parse_frontmatter(text)
    categories = fm.get("categories", [])
    if isinstance(categories, str):
        categories = [categories]
    if "Referências" not in categories:
        return None

    entries: list[dict[str, Any]] = []
    current_entry: dict[str, Any] | None = None
    body_lines = body.splitlines()

    for line_no, line in enumerate(body_lines, start=1):
        stripped = line.strip()
        if stripped.startswith("##"):
            m_link = H2_LINK_RE.match(stripped)
            if m_link:
                current_entry = {
                    "title": m_link.group(1).strip(),
                    "url": m_link.group(2).strip(),
                    "dois": [],
                }
                entries.append(current_entry)
            else:
                m_plain = H2_PLAIN_RE.match(stripped)
                title = m_plain.group(1).strip() if m_plain else ""
                if title:
                    current_entry = {"title": title, "url": None, "dois": []}
                    entries.append(current_entry)
                else:
                    current_entry = None
            continue

        if current_entry is not None:
            if current_entry["url"] is None:
                url_match = ANY_URL_RE.search(stripped)
                if url_match and "raw.githubusercontent.com" not in url_match.group(0):
                    current_entry["url"] = url_match.group(0).rstrip(".,;")
            for doi_match in DOI_RE.findall(stripped):
                norm = normalize_doi(doi_match)
                if norm not in current_entry["dois"]:
                    current_entry["dois"].append(norm)

    for entry in entries:
        if entry["url"]:
            for doi_match in DOI_RE.findall(entry["url"]):
                norm = normalize_doi(doi_match)
                if norm not in entry["dois"]:
                    entry["dois"].append(norm)

    all_urls = sorted({normalize_url(e["url"]) for e in entries if e["url"]})
    all_dois = sorted({d for e in entries for d in e["dois"]})

    return {
        "file": f"_posts/{md_path.name}",
        "title": fm.get("title", md_path.stem),
        "tags": fm.get("tags", []),
        "count": len(entries),
        "entries": entries,
        "urls": all_urls,
        "dois": all_dois,
    }


def collect_inventory(posts_dir: Path, include_all: bool = False) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for md_path in sorted(posts_dir.glob("*.md")):
        if not include_all and md_path.name.startswith(EXCLUDED_STEM_PREFIXES):
            continue
        parsed = extract_references(md_path)
        if parsed is not None:
            results.append(parsed)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Inventário de referências em _posts/")
    parser.add_argument("--posts-dir", type=Path, default=None, help="Caminho para _posts/")
    parser.add_argument("--include-all", action="store_true", help="Incluir listas de indicações (livros/filmes/etc.)")
    parser.add_argument("--json", action="store_true", help="Imprimir saída estruturada em JSON")
    parser.add_argument("--check", type=str, default=None, help="Verificar se URL, DOI ou trecho de título já existe")
    args = parser.parse_args()

    posts_dir = args.posts_dir or (find_repo_root() / "_posts")
    inventory = collect_inventory(posts_dir, include_all=args.include_all)

    if args.check:
        needle = args.check.strip().lower()
        matches = []
        for item in inventory:
            for entry in item["entries"]:
                haystack = " ".join(
                    filter(None, [entry["title"], entry["url"] or "", " ".join(entry["dois"])])
                ).lower()
                if needle in haystack:
                    matches.append((item["file"], entry["title"], entry["url"]))
        if matches:
            print(f"DUPLICATA ENCONTRADA ({len(matches)} ocorrência(s)) para '{args.check}':")
            for fpath, title, url in matches:
                print(f"  - {fpath}: {title} ({url or 'sem URL'})")
            return 2
        print(f"Nenhuma duplicata encontrada para '{args.check}'.")
        return 0

    if args.json:
        print(json.dumps(inventory, ensure_ascii=False, indent=2))
        return 0

    total = sum(item["count"] for item in inventory)
    print(f"Inventário de Referências Científicas — {len(inventory)} arquivos, {total} entradas\n")
    print(f"{'Arquivo':<40} {'Qtd':>4}  Título")
    print("-" * 78)
    for item in sorted(inventory, key=lambda x: x["count"]):
        print(f"{item['file']:<40} {item['count']:>4}  {item['title']}")

    print("\n--- URLs e DOIs já cadastrados (para deduplicação) ---")
    for item in inventory:
        print(f"\n[{item['file']}] ({item['count']} entradas)")
        for entry in item["entries"]:
            url_part = entry["url"] or "sem-url"
            doi_part = f" | DOI: {', '.join(entry['dois'])}" if entry["dois"] else ""
            print(f"  - {entry['title']} -> {url_part}{doi_part}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
