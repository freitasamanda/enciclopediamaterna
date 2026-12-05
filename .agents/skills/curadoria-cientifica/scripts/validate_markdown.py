#!/usr/bin/env python3
"""Validador de arquivos Markdown de referências da Enciclopédia Materna.

Verifica:
- Encoding UTF-8 válido
- Frontmatter YAML válido com campos obrigatórios do Jekyll/Minimal Mistakes
- Cabeçalhos H2 (##) não vazios e com links Markdown sintaticamente íntegros
- Ausência de URLs duplicadas dentro do arquivo ou entre arquivos de referências
- Balanceamento de itálicos (*) nos blockquotes (> 💬)

Uso:
  python validate_markdown.py                          # Valida todos os 11 arquivos científicos
  python validate_markdown.py _posts/2023-10-27-tela.md
  python validate_markdown.py --strict _posts/2023-10-27-tela.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

REQUIRED_FM_KEYS = ("title", "layout", "toc", "categories", "tags")
EXCLUDED_STEM_PREFIXES = ("2023-10-27-indicacoes-",)
H2_LINK_RE = re.compile(r"^##\s+\[(.+?)\]\((https?://[^\s]+)\)\s*$")
URL_RE = re.compile(r"https?://[^\s\)\]>\"']+")


def find_repo_root() -> Path:
    script_path = Path(__file__).resolve()
    for parent in [script_path.parent, *script_path.parents]:
        if (parent / "_posts").is_dir() and (parent / "_config.yml").is_file():
            return parent
    return Path.cwd()


def extract_frontmatter(text: str) -> tuple[dict[str, str], str, list[str]]:
    errors: list[str] = []
    if not text.startswith("---"):
        return {}, text, ["Frontmatter YAML ausente no início do arquivo (esperado '---')."]

    parts = re.split(r"^---\s*$", text, maxsplit=2, flags=re.MULTILINE)
    if len(parts) < 3:
        return {}, text, ["Frontmatter YAML não fechado com '---'."]

    fm_text, body = parts[1], parts[2]
    keys: dict[str, str] = {}
    for line in fm_text.splitlines():
        if ":" in line and not line.startswith((" ", "\t", "-")):
            k, v = line.split(":", 1)
            keys[k.strip()] = v.strip()

    for req in REQUIRED_FM_KEYS:
        if req not in keys:
            errors.append(f"Campo obrigatório ausente no frontmatter YAML: '{req}'.")

    return keys, body, errors


def count_unescaped_italic_markers(line: str) -> int:
    """Remove trechos em negrito (**...**) e conta asteriscos simples restantes."""
    without_bold = re.sub(r"\*\*.*?\*\*", "", line)
    return without_bold.count("*")


def validate_file(md_path: Path) -> tuple[list[str], list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    found_urls: list[str] = []

    try:
        raw = md_path.read_bytes()
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return [f"Erro de encoding UTF-8: {exc}"], [], []

    _, body, fm_errors = extract_frontmatter(text)
    errors.extend(fm_errors)

    fm_line_offset = text[: text.find(body)].count("\n")
    seen_in_file: dict[str, int] = {}

    for idx, line in enumerate(body.splitlines(), start=fm_line_offset + 1):
        stripped = line.strip()

        if stripped.startswith("##"):
            if stripped == "##":
                errors.append(f"Linha {idx}: cabeçalho H2 vazio ('##').")
                continue

            if re.match(r"^##\s+\[", stripped):
                m = H2_LINK_RE.match(stripped)
                if not m:
                    errors.append(f"Linha {idx}: link Markdown malformado no cabeçalho H2: {stripped[:80]}")
                else:
                    url = m.group(2)
                    if "(" in url or ")" in url:
                        warnings.append(
                            f"Linha {idx}: URL contém parênteses não codificados (use %28/%29): {url}"
                        )
                    norm_url = url.rstrip("/").lower()
                    found_urls.append(norm_url)
                    if norm_url in seen_in_file:
                        warnings.append(
                            f"Linha {idx}: URL duplicada no mesmo arquivo (já vista na linha {seen_in_file[norm_url]}): {url}"
                        )
                    else:
                        seen_in_file[norm_url] = idx
            else:
                warnings.append(f"Linha {idx}: cabeçalho H2 sem link direto em '## [Título](URL)': {stripped[:80]}")

        elif stripped.startswith(">"):
            if "💬" in stripped:
                star_count = count_unescaped_italic_markers(stripped)
                if star_count % 2 != 0:
                    warnings.append(
                        f"Linha {idx}: quantidade ímpar de asteriscos '*' em blockquote (possível itálico não fechado)."
                    )

    return errors, warnings, found_urls


def get_default_reference_files(repo_root: Path) -> list[Path]:
    posts_dir = repo_root / "_posts"
    files: list[Path] = []
    for md_path in sorted(posts_dir.glob("*.md")):
        if md_path.name.startswith(EXCLUDED_STEM_PREFIXES):
            continue
        text = md_path.read_text(encoding="utf-8", errors="replace")
        if "Referências" in text[:400]:
            files.append(md_path)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida arquivos Markdown da Enciclopédia Materna")
    parser.add_argument("files", nargs="*", type=Path, help="Arquivos .md específicos para validar")
    parser.add_argument("--strict", action="store_true", help="Tratar avisos (warnings) como erro")
    args = parser.parse_args()

    repo_root = find_repo_root()
    targets = args.files if args.files else get_default_reference_files(repo_root)

    if not targets:
        print("Nenhum arquivo Markdown encontrado para validar.")
        return 1

    total_errors = 0
    total_warnings = 0
    global_urls: dict[str, list[str]] = {}

    for path in targets:
        resolved = path if path.is_absolute() else (repo_root / path)
        if not resolved.is_file():
            print(f"[ERRO] Arquivo não encontrado: {path}")
            total_errors += 1
            continue

        rel = resolved.relative_to(repo_root) if resolved.is_relative_to(repo_root) else resolved
        errors, warnings, urls = validate_file(resolved)
        for u in urls:
            global_urls.setdefault(u, []).append(str(rel))

        total_errors += len(errors)
        total_warnings += len(warnings)

        status = "OK" if not errors and not warnings else ("ERRO" if errors else "AVISO")
        print(f"[{status}] {rel}")
        for err in errors:
            print(f"  ERRO:  {err}")
        for warn in warnings:
            print(f"  AVISO: {warn}")

    if len(targets) > 1:
        cross_dups = {u: files for u, files in global_urls.items() if len(set(files)) > 1}
        if cross_dups:
            print("\n[AVISO] URLs presentes em mais de um arquivo:")
            for url, files in cross_dups.items():
                print(f"  - {url} -> {', '.join(sorted(set(files)))}")
                total_warnings += 1

    print(f"\nResumo: {len(targets)} arquivo(s) verificado(s) | {total_errors} erro(s) | {total_warnings} aviso(s).")
    if total_errors > 0 or (args.strict and total_warnings > 0):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
