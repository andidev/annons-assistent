import json

from PIL import Image, ImageDraw

from bildfix import cli
from bildfix.cli import main


def test_fixa_via_cli(tmp_path, bild, capsys):
    src = bild(tmp_path)
    ut = tmp_path / "ut.jpg"
    assert main(["fixa", str(src), str(ut), "--vrid", "3", "--beskar", "0,0,0.5,1", "--ljus", "1.1"]) == 0
    assert capsys.readouterr().out.strip() == str(ut.resolve())
    assert ut.exists()


def test_forbered_via_cli(tmp_path, bild, capsys):
    src = bild(tmp_path, "IMG.png")
    ut = tmp_path / "original" / "01.jpg"
    assert main(["forbered", str(src), str(ut)]) == 0
    assert capsys.readouterr().out.strip() == str(ut.resolve())


def test_jamfor_via_cli(tmp_path, bild, capsys):
    a, b = bild(tmp_path, "a.jpg"), bild(tmp_path, "b.jpg")
    ut = tmp_path / "jamfor.jpg"
    assert main(["jamfor", str(ut), str(a), str(b), "--etiketter", "Före,Efter"]) == 0
    assert ut.exists()


def test_bakgrund_via_cli(tmp_path, bild, capsys, monkeypatch):
    def falsk(modell="x"):
        def seg(im):
            mask = Image.new("L", im.size, 0)
            ImageDraw.Draw(mask).rectangle((100, 75, 300, 225), fill=255)
            return mask
        return seg

    monkeypatch.setattr(cli, "rembg_segmenterare", falsk)
    src = bild(tmp_path)
    ut = tmp_path / "vit.jpg"
    assert main(["bakgrund", str(src), str(ut), "--stil", "vit"]) == 0
    assert ut.exists()


def test_saknad_fil_ger_svenskt_fel(tmp_path, capsys):
    kod = main(["fixa", str(tmp_path / "finns-inte.jpg"), str(tmp_path / "ut.jpg")])
    fel = capsys.readouterr().err
    assert kod == 1
    assert "finns inte" in fel
    assert "Traceback" not in fel


def test_ogiltigt_varde_ger_svenskt_fel(tmp_path, bild, capsys):
    kod = main(["fixa", str(bild(tmp_path)), str(tmp_path / "ut.jpg"), "--beskar", "0.9,0,0.1,1"])
    assert kod == 1
    assert "Beskärningen" in capsys.readouterr().err


def test_maskfel_ger_svenskt_fel(tmp_path, bild, capsys, monkeypatch):
    monkeypatch.setattr(cli, "rembg_segmenterare", lambda modell="x": (lambda im: Image.new("L", im.size, 0)))
    kod = main(["bakgrund", str(bild(tmp_path)), str(tmp_path / "ut.jpg"), "--stil", "suddig"])
    fel = capsys.readouterr().err
    assert kod == 1
    assert "ingen vara" in fel
    assert "Traceback" not in fel


def test_kontroll_ger_json(capsys):
    assert main(["kontroll"]) == 0
    resultat = json.loads(capsys.readouterr().out)
    assert set(resultat) == {"python", "heic", "modell"}
    assert resultat["heic"] is True


def test_svensk_sokvag_i_cli(tmp_path, bild, capsys):
    mapp = tmp_path / "2026-12-12 Gräsklippare"
    src = bild(mapp, "å ä ö.jpg")
    ut = mapp / "fixade" / "01.jpg"
    assert main(["fixa", str(src), str(ut)]) == 0
    assert ut.exists()


def test_hamta_modell_utan_internet_ger_tydligt_fel(monkeypatch, capsys):
    def utan_natt():
        raise ConnectionError("Name or service not known")

    monkeypatch.setattr(cli, "hamta_modell", utan_natt)
    assert main(["hamta-modell"]) == 1
    fel = capsys.readouterr().err
    assert "ladda ner bakgrundsmodellen" in fel
    assert "internet" in fel


def test_for_stor_bild_ger_svenskt_fel(tmp_path, monkeypatch, capsys):
    def for_stor(*a, **k):
        raise Image.DecompressionBombError("too many pixels")

    monkeypatch.setattr(cli, "forbered", for_stor)
    assert main(["forbered", str(tmp_path / "a.jpg"), str(tmp_path / "b.jpg")]) == 1
    assert "för stor" in capsys.readouterr().err


def test_fixa_rotera_via_cli(tmp_path, capsys):
    src = tmp_path / "a.png"
    Image.new("RGB", (400, 300), (10, 20, 30)).save(src)
    ut = tmp_path / "ut.png"
    assert main(["fixa", str(src), str(ut), "--rotera", "270"]) == 0
    with Image.open(ut) as im:
        assert im.size == (300, 400)
