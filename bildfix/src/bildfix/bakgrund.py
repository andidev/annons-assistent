"""Suddig eller vit bakgrund runt varan.

En segmenterare hittar var varan är (en mask). Varans pixlar kopieras orörda från originalet;
bara bakgrunden runt den byts ut. Ingenting av varan genereras eller ritas om.
"""
from pathlib import Path
from typing import Callable, Literal

from PIL import Image, ImageChops, ImageFilter

Segmenterare = Callable[[Image.Image], Image.Image]

JPEG_KVALITET = 90
STANDARDMODELL = "isnet-general-use"
MIN_ANDEL, MAX_ANDEL = 0.02, 0.98
STILAR = ("suddig", "vit")


class MaskFel(Exception):
    """Masken går inte att lita på (tom eller hela bilden)."""


def rembg_segmenterare(modell: str = STANDARDMODELL) -> Segmenterare:
    from rembg import new_session, remove

    session = new_session(modell)

    def segmentera(im: Image.Image) -> Image.Image:
        return remove(im, only_mask=True, session=session).convert("L")

    return segmentera


def hamta_modell(modell: str = STANDARDMODELL) -> None:
    from rembg import new_session

    new_session(modell)


def byt_bakgrund(
    src: Path,
    dst: Path,
    stil: Literal["suddig", "vit"],
    segmenterare: Segmenterare,
    styrka: float = 12.0,
) -> Path:
    src, dst = Path(src), Path(dst)
    if stil not in STILAR:
        raise ValueError(f"Okänd bakgrund {stil!r}. Välj suddig eller vit.")
    if not src.exists():
        raise FileNotFoundError(f"Bilden finns inte: {src}")

    with Image.open(src) as original:
        im = original.convert("RGB")

    mask = segmenterare(im).convert("L").resize(im.size)
    # Modellens mask är mjuk (osäker insida). Gör den skarp: allt som är mer vara än bakgrund
    # räknas som vara och får sina originalpixlar orörda.
    mask = mask.point(lambda p: 255 if p >= 128 else 0)
    andel = sum(mask.histogram()[128:]) / (im.size[0] * im.size[1])
    if andel < MIN_ANDEL:
        raise MaskFel("Jag hittade ingen vara i bilden, så bakgrunden kan inte bytas. Grundfixen fungerar som vanligt.")
    if andel > MAX_ANDEL:
        raise MaskFel("Varan verkar fylla hela bilden, så det finns ingen bakgrund att byta. Grundfixen fungerar som vanligt.")

    # Mjuka bara upp kanten utåt: allt som masken räknar som vara förblir helt originalpixlar.
    mjuk = ImageChops.lighter(mask.filter(ImageFilter.GaussianBlur(2)), mask)

    if stil == "vit":
        bakgrund = Image.new("RGB", im.size, (255, 255, 255))
    else:
        bakgrund = im.filter(ImageFilter.GaussianBlur(styrka))

    resultat = Image.composite(im, bakgrund, mjuk)
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.suffix.lower() in (".jpg", ".jpeg"):
        resultat.save(dst, format="JPEG", quality=JPEG_KVALITET)
    else:
        resultat.save(dst)
    return dst
