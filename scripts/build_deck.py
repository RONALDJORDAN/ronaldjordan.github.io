#!/usr/bin/env python3
"""Monta o index.html de cada apresentacao a partir das secoes.

Cada apresentacao tem:
  index.template.html  -> casca fixa (head, icones, chrome, rodape)
  sections/NN-nome.html -> um arquivo por slide (a "pagina")
  index.html            -> GERADO por este script (nao edite manualmente)

Uso:
  python scripts/build_deck.py                     # monta todas as apresentacoes
  python scripts/build_deck.py "caminho/da/pasta"  # monta uma apresentacao
  python scripts/build_deck.py --watch             # remonta ao salvar arquivos

A ordem dos slides e a ordem alfabetica dos arquivos em sections/.
Para reordenar, renomeie os arquivos (ex.: 03-... -> 30-...).
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DECK_PREFIX = "Setor Operacional - "
TEMPLATE_NAME = "index.template.html"
SECTIONS_DIR = "sections"
BEGIN = "<!-- #SECTION-LIST -->"
END = "<!-- #END-SECTION-LIST -->"
TOTAL_TOKEN = "{{DECK_TOTAL}}"


def find_decks() -> list[Path]:
    decks = [
        path
        for path in ROOT.glob(DECK_PREFIX + "*")
        if path.is_dir() and (path / TEMPLATE_NAME).is_file()
    ]
    return sorted(decks)


def section_files(deck: Path) -> list[Path]:
    folder = deck / SECTIONS_DIR
    if not folder.is_dir():
        return []
    return sorted(
        path
        for path in folder.glob("*.html")
        if path.is_file() and not path.name.startswith(("_", "."))
    )


def indent(text: str, pad: str) -> str:
    return "\n".join(pad + line if line.strip() else "" for line in text.split("\n"))


def build(deck: Path) -> bool:
    """Monta o index.html da apresentacao. Retorna True se o arquivo mudou."""
    template_path = deck / TEMPLATE_NAME
    template = template_path.read_text(encoding="utf-8")

    if BEGIN not in template or END not in template:
        raise SystemExit(
            f"{deck.name}: marcadores {BEGIN} / {END} nao encontrados em {TEMPLATE_NAME}"
        )

    files = section_files(deck)
    if not files:
        raise SystemExit(f"{deck.name}: nenhuma secao encontrada em {SECTIONS_DIR}/")

    sections = [path.read_text(encoding="utf-8").strip("\n") for path in files]

    begin = template.index(BEGIN)
    end = template.index(END) + len(END)
    line_start = template.rfind("\n", 0, begin) + 1
    pad = template[line_start:begin]
    body = "\n\n".join(indent(section, pad) for section in sections)

    result = template[:line_start] + body + "\n" + template[end:]
    result = result.replace(TOTAL_TOKEN, str(len(sections)))

    output_path = deck / "index.html"
    previous = output_path.read_text(encoding="utf-8") if output_path.exists() else None
    if previous == result:
        print(f"= {deck.name}: sem alteracoes ({len(sections)} slides)")
        return False

    with output_path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(result)

    print(f"+ {deck.name}: index.html gerado com {len(sections)} slides")
    return True


def fingerprint(deck: Path) -> tuple[tuple[str, int, int], ...]:
    paths = [deck / TEMPLATE_NAME, *section_files(deck)]
    result = []
    for path in paths:
        stat = path.stat()
        result.append((str(path), stat.st_mtime_ns, stat.st_size))
    return tuple(result)


def resolve_decks(values: list[str]) -> list[Path]:
    if not values:
        return find_decks()

    decks = []
    for value in values:
        path = Path(value)
        if not path.is_absolute():
            path = (Path.cwd() / path).resolve()
        if not path.is_dir():
            raise SystemExit(f"Pasta nao encontrada: {value}")
        if not (path / TEMPLATE_NAME).is_file():
            raise SystemExit(f"{value}: {TEMPLATE_NAME} nao encontrado")
        decks.append(path)
    return decks


def watch(decks: list[Path], interval: float) -> None:
    if not decks:
        raise SystemExit("Nenhuma apresentacao encontrada para observar.")

    state = {deck: fingerprint(deck) for deck in decks}
    print("Observando alteracoes... (Ctrl+C para sair)")
    try:
        while True:
            time.sleep(interval)
            for deck in decks:
                try:
                    current = fingerprint(deck)
                except FileNotFoundError:
                    continue
                if current != state[deck]:
                    state[deck] = current
                    build(deck)
    except KeyboardInterrupt:
        print("\nEncerrado.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Monta o index.html a partir das secoes.")
    parser.add_argument("decks", nargs="*", help="pastas das apresentacoes (padrao: todas)")
    parser.add_argument("--watch", action="store_true", help="remonta quando os arquivos mudarem")
    parser.add_argument(
        "--interval",
        type=float,
        default=1.0,
        help="intervalo de verificacao do modo --watch, em segundos (padrao: 1)",
    )
    args = parser.parse_args()

    decks = resolve_decks(args.decks)
    if not decks:
        print(f"Nenhuma apresentacao com {TEMPLATE_NAME} encontrada em {ROOT}")
        return 1

    for deck in decks:
        build(deck)

    if args.watch:
        watch(decks, args.interval)

    return 0


if __name__ == "__main__":
    sys.exit(main())
