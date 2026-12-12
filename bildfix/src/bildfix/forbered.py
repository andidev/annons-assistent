"""Gör om en bild från mobilen (HEIC, PNG, JPEG) till en upprätt JPEG."""
from pathlib import Path

import pillow_heif
from PIL import Image, ImageOps

pillow_heif.register_heif_opener()

JPEG_KVALITET = 90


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
            im = im.convert("RGB")
        im.thumbnail((max_sida, max_sida), Image.Resampling.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst, format="JPEG", quality=JPEG_KVALITET)
    return dst
