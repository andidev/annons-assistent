from pathlib import Path

import pytest
from PIL import Image


def skapa_bild(mapp: Path, namn: str = "test.jpg", storlek=(400, 300), farg=(200, 100, 50)) -> Path:
    mapp.mkdir(parents=True, exist_ok=True)
    vag = mapp / namn
    Image.new("RGB", storlek, farg).save(vag)
    return vag


@pytest.fixture
def bild():
    return skapa_bild
