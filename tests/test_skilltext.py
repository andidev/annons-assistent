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
