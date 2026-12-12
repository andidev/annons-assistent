import io

from PIL import Image, ImageCms

from bildfix.forbered import forbered


def test_fargprofil_konverteras_till_srgb(tmp_path):
    # iPhone-bilder har en inbäddad färgprofil (Display P3). Utan den ser bilden blekare ut.
    profil = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    src = tmp_path / "med-profil.jpg"
    Image.new("RGB", (100, 80), (200, 60, 40)).save(src, icc_profile=profil)

    ut = forbered(src, tmp_path / "ut.jpg")

    with Image.open(ut) as im:
        icc = im.info.get("icc_profile")
        assert icc, "utbilden ska ha en sRGB-profil"
        beskrivning = ImageCms.getProfileDescription(ImageCms.ImageCmsProfile(io.BytesIO(icc)))
        assert "sRGB" in beskrivning
        r, g, b = im.getpixel((50, 40))
        assert abs(r - 200) <= 4 and abs(g - 60) <= 4 and abs(b - 40) <= 4
