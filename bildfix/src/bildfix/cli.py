"""Kommandoraden `bildfix`. Lyckas: utfilens sökväg på stdout. Fel: svenskt meddelande på stderr, kod 1."""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image

from bildfix.bakgrund import MaskFel, byt_bakgrund, hamta_modell, rembg_segmenterare
from bildfix.fixa import fixa
from bildfix.forbered import forbered
from bildfix.jamfor import jamfor
from bildfix.kontroll import kontroll


class NedladdningsFel(Exception):
    pass


def _beskar(text: str) -> tuple[float, float, float, float]:
    delar = text.split(",")
    if len(delar) != 4:
        raise argparse.ArgumentTypeError("Beskärningen ska vara fyra tal: vänster,topp,höger,botten (andelar 0–1).")
    try:
        return tuple(float(d) for d in delar)  # type: ignore[return-value]
    except ValueError:
        raise argparse.ArgumentTypeError(f"Beskärningen ska vara tal, inte {text!r}.") from None


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="bildfix", description="Bildbehandling för Annons-assistent.")
    sub = p.add_subparsers(dest="kommando", required=True)

    f = sub.add_parser("forbered", help="HEIC/PNG/JPEG → upprätt JPEG")
    f.add_argument("src", type=Path)
    f.add_argument("dst", type=Path)
    f.add_argument("--max-sida", type=int, default=2560)

    x = sub.add_parser("fixa", help="vrid, beskär, ljus, kontrast, värme")
    x.add_argument("src", type=Path)
    x.add_argument("dst", type=Path)
    x.add_argument("--rotera", type=int, default=0, help="hela kvartsvarv moturs: 90, 180 eller 270")
    x.add_argument("--vrid", type=float, default=0.0)
    x.add_argument("--beskar", type=_beskar)
    x.add_argument("--ljus", type=float, default=1.0)
    x.add_argument("--kontrast", type=float, default=1.0)
    x.add_argument("--varme", type=float, default=0.0)

    b = sub.add_parser("bakgrund", help="suddig eller vit bakgrund runt varan")
    b.add_argument("src", type=Path)
    b.add_argument("dst", type=Path)
    b.add_argument("--stil", choices=["suddig", "vit"], required=True)
    b.add_argument("--styrka", type=float, default=12.0)

    j = sub.add_parser("jamfor", help="bilder sida vid sida")
    j.add_argument("dst", type=Path)
    j.add_argument("bilder", type=Path, nargs="+")
    j.add_argument("--etiketter", required=True)

    sub.add_parser("hamta-modell", help="ladda ner bakgrundsmodellen (~170 MB)")
    sub.add_parser("kontroll", help="visa vad som finns på datorn, som JSON")
    return p


def _kor(a: argparse.Namespace) -> Path | None:
    if a.kommando == "forbered":
        return forbered(a.src, a.dst, max_sida=a.max_sida)
    if a.kommando == "fixa":
        return fixa(a.src, a.dst, rotera=a.rotera, vrid=a.vrid, beskar=a.beskar, ljus=a.ljus, kontrast=a.kontrast, varme=a.varme)
    if a.kommando == "bakgrund":
        return byt_bakgrund(a.src, a.dst, a.stil, rembg_segmenterare(), styrka=a.styrka)
    if a.kommando == "jamfor":
        return jamfor(a.bilder, a.dst, [e.strip() for e in a.etiketter.split(",")])
    if a.kommando == "hamta-modell":
        try:
            hamta_modell()
        except Exception as fel:
            raise NedladdningsFel(
                "Kunde inte ladda ner bakgrundsmodellen. Kontrollera att datorn har internet "
                f"och försök igen. ({fel})"
            ) from fel
        print("Bakgrundsmodellen finns nu på datorn.")
        return None
    print(json.dumps(kontroll(), ensure_ascii=False))
    return None


def main(argv: list[str] | None = None) -> int:
    for strom in (sys.stdout, sys.stderr):
        if hasattr(strom, "reconfigure"):
            strom.reconfigure(encoding="utf-8")
    a = _parser().parse_args(argv)
    try:
        ut = _kor(a)
    except (FileNotFoundError, ValueError, MaskFel, NedladdningsFel) as fel:
        print(str(fel), file=sys.stderr)
        return 1
    except Image.DecompressionBombError:
        print("Bilden är för stor (över 300 miljoner pixlar). Ta bilden med lägre upplösning.", file=sys.stderr)
        return 1
    except OSError as fel:
        print(f"Kunde inte läsa eller skriva bilden: {fel}", file=sys.stderr)
        return 1
    if ut is not None:
        print(Path(ut).resolve())
    return 0


if __name__ == "__main__":
    sys.exit(main())
