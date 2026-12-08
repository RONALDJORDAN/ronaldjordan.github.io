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
import json
import re
import sys
import time
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DECK_PREFIX = "Setor Operacional - "
TEMPLATE_NAME = "index.template.html"
SECTIONS_DIR = "sections"
DATA_FILE = ROOT / "dados" / "escolas.json"
BEGIN = "<!-- #SECTION-LIST -->"
END = "<!-- #END-SECTION-LIST -->"
TOTAL_TOKEN = "{{DECK_TOTAL}}"

# App maps/ (Vite/React): dados gerados a partir da fonte unica.
MAPS_DATA_DIR = ROOT / "maps" / "public" / "data"
MAPS_ESCOLAS_FILE = MAPS_DATA_DIR / "escolas.json"
MAPS_LOGISTICA_FILE = MAPS_DATA_DIR / "logistica.json"
MAPS_MUNICIPIOS_FILE = MAPS_DATA_DIR / "municipios.json"
PDA_IBGE = "2706406"


def load_schools() -> list[dict]:
    """Le a fonte unica de dados das escolas (dados/escolas.json)."""
    if not DATA_FILE.is_file():
        raise SystemExit(f"Arquivo de dados nao encontrado: {DATA_FILE}")
    with DATA_FILE.open(encoding="utf-8") as handle:
        schools = json.load(handle)
    if not isinstance(schools, list) or not schools:
        raise SystemExit(f"{DATA_FILE}: esperado uma lista nao vazia de escolas")

    ids = [school.get("id") for school in schools]
    duplicates = sorted({school_id for school_id in ids if ids.count(school_id) > 1})
    if duplicates:
        raise SystemExit(f"{DATA_FILE}: ids duplicados: {', '.join(duplicates)}")
    return schools


def school_totals(schools: list[dict]) -> tuple[int, int]:
    turmas = sum(turno.get("turmas", 0) for school in schools for turno in school["turnos"].values())
    alunos = sum(turno.get("alunos", 0) for school in schools for turno in school["turnos"].values())
    return turmas, alunos


def map_outputs() -> list[Path]:
    return [path for path in ROOT.glob(DECK_PREFIX + "*/mapa/index.html") if path.is_file()]


def sync_school_data(schools: list[dict]) -> None:
    """Gera o dados.js consumido pelo mapa interativo a partir do JSON."""
    turmas, alunos = school_totals(schools)
    dias: dict[str, int] = {}
    for school in schools:
        dia = school.get("dia", "?")
        dias[dia] = dias.get(dia, 0) + 1

    payload = (
        "/* GERADO por scripts/build_deck.py a partir de dados/escolas.json.\n"
        "   Nao edite este arquivo manualmente. */\n"
        "window.ESCOLAS_DATA = "
        + json.dumps(schools, ensure_ascii=False, indent=2)
        + ";\n"
    )

    outputs = map_outputs()
    if not outputs:
        # Mapa antigo do Treinamento removido: dados.js nao e mais gerado,
        # mas a sincronizacao do app maps/ (sync_maps_data) segue adiante.
        print("  mapa do Treinamento nao encontrado; dados.js ignorado")
        return

    for map_file in outputs:
        data_file = map_file.parent / "dados.js"
        previous = data_file.read_text(encoding="utf-8") if data_file.exists() else None
        if previous != payload:
            data_file.write_text(payload, encoding="utf-8", newline="")
            print(f"+ {data_file.relative_to(ROOT)}: {len(schools)} escolas")
        else:
            print(f"= {data_file.relative_to(ROOT)}: sem alteracoes ({len(schools)} escolas)")

    dias_text = ", ".join(f"{dia}: {qtd}" for dia, qtd in sorted(dias.items()))
    alunos_fmt = f"{alunos:,}".replace(",", ".")
    print(f"  dados: {len(schools)} escolas | {turmas} turmas | {alunos_fmt} alunos | {dias_text}")


def _norm_school_key(name: str) -> str:
    """Chave de casamento entre dados/escolas.json e o cadastro do maps/."""
    ascii_name = (
        unicodedata.normalize("NFD", (name or "").lower())
        .encode("ascii", "ignore")
        .decode("ascii")
    )
    drop = {"u", "m", "e", "ume", "professor", "professora", "prof", "profa", "ver", "vereador"}
    tokens = [t for t in re.findall(r"[a-z0-9]+", ascii_name) if t not in drop]
    return " ".join(tokens)


def _povoado_from_address(endereco: str, fallback: str = "") -> str:
    match = re.search(r"Povoado\s+([^,]+)", endereco or "")
    return match.group(1).strip() if match else fallback


def _load_json_list(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    return data if isinstance(data, list) else []


def sync_maps_data(schools: list[dict]) -> None:
    """Gera public/data do app maps/ espelhando o Modulo 3 do Treinamento.

    O dataset do mapa passa a ser exatamente as escolas canonicas (as mesmas
    paginas do Modulo 3, com coordenadas reais): cadastros extras que viviam
    no maps/ sao removidos. O INEP vem do cadastro anterior do maps/ quando
    ha casamento por nome; sem INEP conhecido, o campo fica vazio.
    """
    if not MAPS_DATA_DIR.is_dir():
        print("  maps: pasta maps/public/data nao encontrada; sincronizacao ignorada")
        return

    existing = _load_json_list(MAPS_ESCOLAS_FILE)
    municipios = _load_json_list(MAPS_MUNICIPIOS_FILE)
    pda_center = next(
        (m for m in municipios if str(m.get("ibge")) == PDA_IBGE),
        {"lat": -9.7497, "lng": -37.433},
    )
    existing_pda = {
        _norm_school_key(str(e.get("nome", ""))): e
        for e in existing
        if str(e.get("ibge")) == PDA_IBGE
    }

    merged: list[dict] = []
    canonical_keys: set[str] = set()
    for school in schools:
        key = _norm_school_key(str(school.get("nome", "")))
        canonical_keys.add(key)
        match = existing_pda.get(key, {})
        turnos = school["turnos"]
        alunos = sum(t.get("alunos", 0) for t in turnos.values())
        lat = school.get("lat")
        lng = school.get("lon")
        endereco = str(school.get("endereco") or "")
        merged.append(
            {
                "inep": match.get("inep", ""),
                "nome": school.get("nome", ""),
                "ibge": PDA_IBGE,
                # Fiel a docs/LOCALIZACOES_ESCOLAS.md: sem coordenada no
                # canonico = "nao informada" no mapa (sem aproximacao).
                "lat": lat,
                "lng": lng,
                "turno": "/".join(name.lower() for name in turnos),
                "turnos": turnos,
                "turmas": sum(t.get("turmas", 0) for t in turnos.values()),
                "alunos": alunos,
                "dia": school.get("dia", ""),
                "zona": "rural" if "Zona Rural" in endereco else "urbana",
                "povoado": _povoado_from_address(endereco, str(match.get("povoado", ""))),
                "endereco": endereco,
                "rota": school.get("rota"),
                "geoOk": lat is not None and lng is not None,
            }
        )

    # Cadastros extras do maps/ (fora do Modulo 3) sao removidos do dataset.

    inep_by_key = {
        _norm_school_key(str(e.get("nome", ""))): str(e.get("inep", "")) for e in merged
    }

    records: list[dict] = []
    seq = 1
    for school in schools:
        dia = str(school.get("dia", ""))
        dd_mm = dia.split("/")
        iso_date = (
            f"2026-{dd_mm[1]}-{dd_mm[0]}" if len(dd_mm) == 2 else ""
        )
        key = _norm_school_key(str(school.get("nome", "")))
        for turno_name, info in school["turnos"].items():
            records.append(
                {
                    "id": f"LOG-{seq:03d}",
                    "inep": inep_by_key.get(key, ""),
                    "ibge": PDA_IBGE,
                    "data": iso_date,
                    "periodo": turno_name.lower(),
                    "tecnico": ", ".join(info.get("tecnicos", [])),
                    "status": "agendado",
                    "observacao": (
                        f"{school.get('nome', '')} · {info.get('turmas', 0)} turmas · "
                        f"{info.get('alunos', 0)} alunos"
                    ),
                }
            )
            seq += 1

    for path, payload_data in (
        (MAPS_ESCOLAS_FILE, merged),
        (MAPS_LOGISTICA_FILE, records),
    ):
        payload = json.dumps(payload_data, ensure_ascii=False, indent=2) + "\n"
        previous = path.read_text(encoding="utf-8") if path.is_file() else None
        rel = path.relative_to(ROOT)
        if previous != payload:
            path.write_text(payload, encoding="utf-8", newline="")
            print(f"+ {rel}: {len(payload_data)} registros (fonte unica)")
        else:
            print(f"= {rel}: sem alteracoes ({len(payload_data)} registros)")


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
    data_mtime = DATA_FILE.stat().st_mtime_ns if DATA_FILE.exists() else None
    print("Observando alteracoes... (Ctrl+C para sair)")
    try:
        while True:
            time.sleep(interval)
            current_data_mtime = DATA_FILE.stat().st_mtime_ns if DATA_FILE.exists() else None
            if current_data_mtime != data_mtime:
                data_mtime = current_data_mtime
                try:
                    loaded_schools = load_schools()
                    sync_school_data(loaded_schools)
                    sync_maps_data(loaded_schools)
                except SystemExit as error:
                    print(f"! dados: {error}")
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

    schools = load_schools()
    sync_school_data(schools)
    sync_maps_data(schools)

    for deck in decks:
        build(deck)

    if args.watch:
        watch(decks, args.interval)

    return 0


if __name__ == "__main__":
    sys.exit(main())
