"""Bilder sida vid sida med en etikett ovanför varje, för att jämföra före och efter."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HOJD = 800
MELLANRUM = 20
ETIKETTRAD = 56
TEXTSTORLEK = 32
JPEG_KVALITET = 88


def jamfor(bilder: list[Path], dst: Path, etiketter: list[str]) -> Path:
    if not bilder:
        raise ValueError("Ange minst en bild att jämföra.")
    if len(etiketter) != len(bilder):
        raise ValueError(f"{len(bilder)} bilder men {len(etiketter)} etiketter: det ska vara lika många.")

    skalade = []
    for vag in bilder:
        vag = Path(vag)
        if not vag.exists():
            raise FileNotFoundError(f"Bilden finns inte: {vag}")
        with Image.open(vag) as im:
            im = im.convert("RGB")
            bredd = round(im.size[0] * HOJD / im.size[1])
            skalade.append(im.resize((bredd, HOJD), Image.Resampling.LANCZOS))

    total = sum(im.size[0] for im in skalade) + MELLANRUM * (len(skalade) - 1)
    ark = Image.new("RGB", (total, HOJD + ETIKETTRAD), (255, 255, 255))
    rita = ImageDraw.Draw(ark)
    font = ImageFont.load_default(size=TEXTSTORLEK)

    x = 0
    for im, etikett in zip(skalade, etiketter):
        rita.text((x + 8, (ETIKETTRAD - TEXTSTORLEK) // 2), etikett, fill=(20, 20, 20), font=font)
        ark.paste(im, (x, ETIKETTRAD))
        x += im.size[0] + MELLANRUM

    dst = Path(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    ark.save(dst, format="JPEG", quality=JPEG_KVALITET)
    return dst
