import pytest
from PIL import Image

from bildfix.jamfor import ETIKETTRAD, HOJD, MELLANRUM, jamfor


def test_hojd_och_bredd(tmp_path, bild):
    a = bild(tmp_path, "a.jpg", storlek=(400, 300))
    b = bild(tmp_path, "b.jpg", storlek=(300, 300))
    with Image.open(jamfor([a, b], tmp_path / "jamfor.jpg", ["Före", "Efter"])) as ut:
        assert ut.size[1] == HOJD + ETIKETTRAD
        assert abs(ut.size[0] - (1067 + MELLANRUM + 800)) <= 1


def test_fel_antal_etiketter(tmp_path, bild):
    a = bild(tmp_path, "a.jpg")
    b = bild(tmp_path, "b.jpg")
    with pytest.raises(ValueError):
        jamfor([a, b], tmp_path / "jamfor.jpg", ["Före"])


def test_svenska_tecken_i_etikett(tmp_path, bild):
    a = bild(tmp_path, "å.jpg")
    ut = jamfor([a], tmp_path / "2026-12-12 Gräsklippare" / "jämför.jpg", ["Före – ljusare än väntat"])
    assert ut.exists()


def test_inga_bilder_ger_fel(tmp_path):
    with pytest.raises(ValueError):
        jamfor([], tmp_path / "jamfor.jpg", [])
