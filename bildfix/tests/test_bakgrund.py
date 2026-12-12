import random

import pytest
from PIL import Image, ImageDraw, ImageStat

from bildfix.bakgrund import MaskFel, byt_bakgrund

RUTA = (100, 75, 300, 225)  # varans rektangel i en 400x300-bild


def rektangel_segmenterare(im):
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rectangle((RUTA[0], RUTA[1], RUTA[2] - 1, RUTA[3] - 1), fill=255)
    return mask


def tom_segmenterare(im):
    return Image.new("L", im.size, 0)


def hel_segmenterare(im):
    return Image.new("L", im.size, 255)


def brusbild(tmp_path):
    rng = random.Random(1)
    im = Image.new("RGB", (400, 300))
    im.putdata([(rng.randrange(256), rng.randrange(256), rng.randrange(256)) for _ in range(400 * 300)])
    vag = tmp_path / "brus.png"
    im.save(vag)
    return vag


def test_varans_pixlar_ar_oforandrade(tmp_path):
    src = brusbild(tmp_path)
    for stil in ("suddig", "vit"):
        ut = byt_bakgrund(src, tmp_path / f"ut-{stil}.png", stil, rektangel_segmenterare)
        with Image.open(src) as a, Image.open(ut) as b:
            a, b = a.convert("RGB"), b.convert("RGB")
            for x in range(RUTA[0] + 4, RUTA[2] - 4, 7):
                for y in range(RUTA[1] + 4, RUTA[3] - 4, 7):
                    assert a.getpixel((x, y)) == b.getpixel((x, y)), (stil, x, y)


def mjuk_segmenterare(im):
    # Som rembg: varans insida är osäker (200), inte helt 255.
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rectangle((RUTA[0], RUTA[1], RUTA[2] - 1, RUTA[3] - 1), fill=200)
    return mask


def test_varans_pixlar_oforandrade_med_mjuk_mask(tmp_path):
    src = brusbild(tmp_path)
    for stil in ("suddig", "vit"):
        ut = byt_bakgrund(src, tmp_path / f"mjuk-{stil}.png", stil, mjuk_segmenterare)
        with Image.open(src) as a, Image.open(ut) as b:
            a, b = a.convert("RGB"), b.convert("RGB")
            for x in range(RUTA[0] + 4, RUTA[2] - 4, 7):
                for y in range(RUTA[1] + 4, RUTA[3] - 4, 7):
                    assert a.getpixel((x, y)) == b.getpixel((x, y)), (stil, x, y)


def test_vit_bakgrund_ar_vit(tmp_path):
    src = brusbild(tmp_path)
    with Image.open(byt_bakgrund(src, tmp_path / "ut.png", "vit", rektangel_segmenterare)) as ut:
        for xy in [(5, 5), (395, 5), (5, 295), (395, 295), (50, 150)]:
            assert ut.convert("RGB").getpixel(xy) == (255, 255, 255)


def test_suddig_bakgrund_ar_mjukare(tmp_path):
    src = brusbild(tmp_path)
    ut = byt_bakgrund(src, tmp_path / "ut.png", "suddig", rektangel_segmenterare)
    utanfor = (0, 0, 90, 300)
    with Image.open(src) as a, Image.open(ut) as b:
        fore = ImageStat.Stat(a.convert("L").crop(utanfor)).var[0]
        efter = ImageStat.Stat(b.convert("L").crop(utanfor)).var[0]
    assert efter < fore / 4


def test_tom_mask_ger_maskfel(tmp_path):
    with pytest.raises(MaskFel):
        byt_bakgrund(brusbild(tmp_path), tmp_path / "ut.jpg", "vit", tom_segmenterare)


def test_hel_mask_ger_maskfel(tmp_path):
    with pytest.raises(MaskFel):
        byt_bakgrund(brusbild(tmp_path), tmp_path / "ut.jpg", "vit", hel_segmenterare)


def test_okand_stil_ger_fel(tmp_path):
    with pytest.raises(ValueError):
        byt_bakgrund(brusbild(tmp_path), tmp_path / "ut.jpg", "rosa", rektangel_segmenterare)


@pytest.mark.modell
def test_rembg_hittar_ett_foremal(tmp_path):
    from bildfix.bakgrund import rembg_segmenterare

    im = Image.new("RGB", (400, 300), (235, 235, 235))
    ImageDraw.Draw(im).rectangle(RUTA, fill=(40, 40, 160))
    mask = rembg_segmenterare()(im)
    andel = sum(mask.histogram()[128:]) / (400 * 300)
    assert 0.05 < andel < 0.60


def test_suddig_bakgrund_smetar_inte_ut_varan(tmp_path):
    # Svart vara på vit bakgrund: bakgrunden strax utanför varan ska förbli ljus, inte gråna
    # av att den svarta varan suddas ut i den (då ser varans kanter suddiga ut).
    src = tmp_path / "svart.png"
    im = Image.new("RGB", (400, 300), (255, 255, 255))
    ImageDraw.Draw(im).rectangle((RUTA[0], RUTA[1], RUTA[2] - 1, RUTA[3] - 1), fill=(0, 0, 0))
    im.save(src)
    ut = byt_bakgrund(src, tmp_path / "ut.png", "suddig", rektangel_segmenterare, styrka=12)
    with Image.open(ut) as b:
        b = b.convert("RGB")
        for x, y in [(RUTA[0] - 8, 150), (RUTA[2] + 8, 150), (200, RUTA[1] - 8), (200, RUTA[3] + 8)]:
            assert min(b.getpixel((x, y))) > 235, (x, y, b.getpixel((x, y)))
