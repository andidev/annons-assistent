from PIL import Image
import pillow_heif

from bildfix.forbered import forbered


def test_heic_blir_jpeg(tmp_path):
    pillow_heif.register_heif_opener()
    heic = tmp_path / "IMG_0001.HEIC"
    Image.new("RGB", (400, 300), (10, 120, 200)).save(heic, format="HEIF")

    ut = forbered(heic, tmp_path / "ut.jpg")

    with Image.open(ut) as im:
        assert im.format == "JPEG"
        assert im.size == (400, 300)


def test_exif_rotation_rattas(tmp_path):
    src = tmp_path / "liggande.jpg"
    im = Image.new("RGB", (400, 300), (0, 0, 0))
    exif = im.getexif()
    exif[0x0112] = 6  # Orientation: rotera 90° medurs vid visning
    im.save(src, exif=exif)

    with Image.open(forbered(src, tmp_path / "ut.jpg")) as ut:
        assert ut.size == (300, 400)


def test_stor_bild_skalas_ner(tmp_path, bild):
    src = bild(tmp_path, "stor.jpg", storlek=(8000, 6000))
    with Image.open(forbered(src, tmp_path / "ut.jpg")) as ut:
        assert ut.size == (2560, 1920)


def test_liten_bild_skalas_inte_upp(tmp_path, bild):
    src = bild(tmp_path, "liten.jpg", storlek=(400, 300))
    with Image.open(forbered(src, tmp_path / "ut.jpg")) as ut:
        assert ut.size == (400, 300)


def test_png_med_genomskinlighet_blir_jpeg(tmp_path):
    src = tmp_path / "skarmbild.png"
    Image.new("RGBA", (200, 100), (255, 0, 0, 128)).save(src)
    with Image.open(forbered(src, tmp_path / "ut.jpg")) as ut:
        assert ut.format == "JPEG"
        assert ut.mode == "RGB"


def test_svensk_sokvag_med_mellanslag(tmp_path, bild):
    annons = tmp_path / "2026-12-12 Gräsklippare Husqvarna"
    src = bild(annons, "å ä ö.png")
    ut = forbered(src, annons / "original" / "01.jpg")
    assert ut.exists()
    assert ut == annons / "original" / "01.jpg"


def test_tal_bilder_fran_200_mp_kameror():
    import bildfix.forbered  # noqa: F401  (sätter gränsen)
    # Samsungs 200 MP-bilder är 16320 × 12240 ≈ 200 miljoner pixlar.
    assert Image.MAX_IMAGE_PIXELS is None or Image.MAX_IMAGE_PIXELS >= 16320 * 12240
