"""Gör om en bild från mobilen (HEIC, PNG, JPEG) till en upprätt JPEG."""
from pathlib import Path

import pillow_heif
import io

from PIL import Image, ImageCms, ImageOps

pillow_heif.register_heif_opener()

# Pillows standardgräns (~179 MP) stoppar bilder från 200 MP-kameror. Filerna är användarens egna.
Image.MAX_IMAGE_PIXELS = 300_000_000

JPEG_KVALITET = 90
SRGB = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB"))


def _till_srgb(im: Image.Image) -> Image.Image:
    """Konvertera från bildens färgprofil (t.ex. iPhones Display P3) till sRGB, som webben visar."""
    icc = im.info.get("icc_profile")
    if not icc:
        return im
    try:
        kalla = ImageCms.ImageCmsProfile(io.BytesIO(icc))
        return ImageCms.profileToProfile(im, kalla, SRGB, outputMode="RGB")
    except (ImageCms.PyCMSError, OSError):
        return im


def forbered(src: Path, dst: Path, max_sida: int = 2560) -> Path:
    src, dst = Path(src), Path(dst)
    if not src.exists():
        raise FileNotFoundError(f"Bilden finns inte: {src}")
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im)
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            bakgrund = Image.new("RGB", im.size, (255, 255, 255))
            bakgrund.paste(im, mask=im.getchannel("A"))
            im = bakgrund
        else:
            icc = im.info.get("icc_profile")
            im = im.convert("RGB")
            if icc:
                im.info["icc_profile"] = icc
            im = _till_srgb(im)
        im.thumbnail((max_sida, max_sida), Image.Resampling.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst, format="JPEG", quality=JPEG_KVALITET, icc_profile=SRGB.tobytes())
    return dst
