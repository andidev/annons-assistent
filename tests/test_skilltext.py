"""Innehållskrav på skilltexterna som inte får tappas."""
import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent


def _las(relativ_sokvag: str) -> str:
    return (ROT / relativ_sokvag).read_text(encoding="utf-8")


def test_frakt_har_regler_men_inga_priser():
    text = _las("skills/ny-annons/referens/frakt.md")
    assert re.search(r"Senast kontrollerad: \d{4}-\d{2}-\d{2}", text)
    assert not re.search(r"\d+\s*kr\b", text), "frakt.md får inte innehålla priser"


def test_frakt_har_kallor_per_sajt():
    text = _las("skills/ny-annons/referens/frakt.md")
    blocket, tradera = text.split("## Blocket", 1)[1].split("## Tradera", 1)
    assert "https://" in blocket and "https://" in tradera


def test_for_stor_for_frakt():
    text = _las("skills/ny-annons/referens/frakt.md")
    assert "ryms inte" in text and "bara hämtning" in text


FALT = ["postnummer", "adress", "plattform", "tradera_format", "auktionslangd_dagar",
        "frakt", "fraktsatt", "textlangd", "huvudbild"]


def test_sparade_falt_dokumenterade():
    text = _las("skills/ny-annons/SKILL.md")
    for falt in FALT:
        assert f"`{falt}`" in text, falt


def test_princip_tidigare_val():
    text = _las("skills/ny-annons/SKILL.md")
    assert "föreslås som standard" in text and "skäl" in text


def test_saknade_falt_fragas_ensamma():
    text = _las("skills/ny-annons/SKILL.md")
    assert "bara efter det fältet" in text and "Skriv aldrig över" in text
