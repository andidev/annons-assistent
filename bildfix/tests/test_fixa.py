import pytest
from PIL import Image, ImageChops, ImageStat

from bildfix.fixa import fixa


def _medel(vag):
    with Image.open(vag) as im:
        return ImageStat.Stat(im.convert("RGB")).mean


def test_inga_parametrar_ger_samma_bild(tmp_path, bild):
    src = bild(tmp_path, storlek=(400, 300), farg=(120, 140, 160))
    ut = fixa(src, tmp_path / "ut.jpg")
    with Image.open(src) as a, Image.open(ut) as b:
        assert a.size == b.size
        assert max(hi for _, hi in ImageChops.difference(a.convert("RGB"), b.convert("RGB")).getextrema()) <= 2


def test_vridning_ger_inga_svarta_horn(tmp_path, bild):
    src = bild(tmp_path, storlek=(400, 300), farg=(255, 255, 255))
    with Image.open(fixa(src, tmp_path / "ut.jpg", vrid=5)) as ut:
        b, h = ut.size
        for xy in [(0, 0), (b - 1, 0), (0, h - 1), (b - 1, h - 1)]:
            assert min(ut.getpixel(xy)) > 240, xy


def test_vridning_beskar_till_inre_rektangel(tmp_path, bild):
    src = bild(tmp_path, storlek=(400, 300))
    with Image.open(fixa(src, tmp_path / "ut.jpg", vrid=5)) as ut:
        assert ut.size[0] < 400
        assert ut.size[1] < 300


def test_beskar_andelar(tmp_path, bild):
    src = bild(tmp_path, storlek=(400, 300))
    with Image.open(fixa(src, tmp_path / "ut.jpg", beskar=(0.25, 0.0, 0.75, 1.0))) as ut:
        assert ut.size == (200, 300)


def test_ljus_hojer_medelvarde(tmp_path, bild):
    src = bild(tmp_path, farg=(100, 100, 100))
    ut = fixa(src, tmp_path / "ut.jpg", ljus=1.3)
    assert sum(_medel(ut)) > sum(_medel(src)) + 30


def test_kontrast_sprider_ljusa_och_morka(tmp_path):
    src = tmp_path / "tva.png"
    im = Image.new("RGB", (200, 100), (100, 100, 100))
    im.paste((160, 160, 160), (100, 0, 200, 100))
    im.save(src)
    with Image.open(fixa(src, tmp_path / "ut.jpg", kontrast=1.5)) as ut:
        assert ut.getpixel((150, 50))[0] - ut.getpixel((50, 50))[0] > 60


def test_varme_okar_rott_minskar_blatt(tmp_path, bild):
    src = bild(tmp_path, farg=(128, 128, 128))
    r0, _, b0 = _medel(src)
    r1, _, b1 = _medel(fixa(src, tmp_path / "ut.jpg", varme=0.5))
    assert r1 > r0 + 3
    assert b1 < b0 - 3


@pytest.mark.parametrize("varden", [
    {"beskar": (0.8, 0.0, 0.2, 1.0)},
    {"beskar": (0.0, 0.0, 1.2, 1.0)},
    {"ljus": 0},
    {"varme": 2.0},
    {"vrid": 60},
])
def test_ogiltiga_varden_ger_fel(tmp_path, bild, varden):
    src = bild(tmp_path)
    with pytest.raises(ValueError):
        fixa(src, tmp_path / "ut.jpg", **varden)


def test_beskarning_galler_bilden_claude_sag(tmp_path):
    # Vänstra 60 % röd, resten blå. Beskärning från 0.6 ska bara ge blått, även med vridning.
    src = tmp_path / "delad.png"
    im = Image.new("RGB", (1000, 800), (0, 0, 255))
    im.paste((255, 0, 0), (0, 0, 600, 800))
    im.save(src)
    with Image.open(fixa(src, tmp_path / "ut.png", vrid=10, beskar=(0.6, 0, 1, 1))) as ut:
        roda = sum(n for n, (r, g, b) in ut.convert("RGB").getcolors(1 << 24) if r > 128 and b < 128)
        assert roda / (ut.size[0] * ut.size[1]) < 0.01


def _tvadelad(tmp_path):
    # Övre halvan röd, nedre blå.
    src = tmp_path / "tvadelad.png"
    im = Image.new("RGB", (400, 300), (0, 0, 255))
    im.paste((255, 0, 0), (0, 0, 400, 150))
    im.save(src)
    return src


def test_rotera_halvt_varv_vander_bilden(tmp_path):
    with Image.open(fixa(_tvadelad(tmp_path), tmp_path / "ut.png", rotera=180)) as ut:
        assert ut.size == (400, 300)
        assert ut.getpixel((200, 20))[2] > 200  # blått överst nu
        assert ut.getpixel((200, 280))[0] > 200  # rött nederst


def test_rotera_kvartsvarv_byter_bredd_och_hojd(tmp_path):
    with Image.open(fixa(_tvadelad(tmp_path), tmp_path / "ut.png", rotera=90)) as ut:
        assert ut.size == (300, 400)


def test_rotera_bara_hela_kvartsvarv(tmp_path, bild):
    with pytest.raises(ValueError, match="90, 180 eller 270"):
        fixa(bild(tmp_path), tmp_path / "ut.jpg", rotera=45)
