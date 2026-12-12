"""Suddig eller vit bakgrund runt varan.

En segmenterare hittar var varan är (en mask). Varans pixlar kopieras orörda från originalet;
bara bakgrunden runt den byts ut. Ingenting av varan genereras eller ritas om.
"""
from pathlib import Path
from typing import Callable, Literal

import numpy as np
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


def _boxsudd(a: np.ndarray, r: int) -> np.ndarray:
    """Medelvärde över (2r+1)×(2r+1) med kantutfyllnad, via kumulativa summor (snabbt)."""
    for axel in (0, 1):
        pad = [(0, 0)] * a.ndim
        pad[axel] = (r + 1, r)
        c = np.cumsum(np.pad(a, pad, mode="edge"), axis=axel, dtype=np.float64)
        hi = np.take(c, np.arange(2 * r + 1, c.shape[axel]), axis=axel)
        lo = np.take(c, np.arange(0, c.shape[axel] - 2 * r - 1), axis=axel)
        a = ((hi - lo) / (2 * r + 1)).astype(np.float32)
    return a


def _sudda(a: np.ndarray, styrka: float) -> np.ndarray:
    """Ungefär gaussisk suddighet: tre boxpass."""
    r = max(1, round(styrka))
    for _ in range(3):
        a = _boxsudd(a, r)
    return a


def _sudda_bakgrunden(im: Image.Image, mask: Image.Image, styrka: float) -> Image.Image:
    """Sudda bara bakgrunden: varans färger får inte smeta ut i den (då ser kanterna suddiga ut).

    Normaliserad suddighet: sudda (bild × bakgrundsvikt) och dela med suddad vikt.
    """
    arr = np.asarray(im, dtype=np.float32)
    vikt = (np.asarray(mask) < 128).astype(np.float32)
    taljare = _sudda(arr * vikt[..., None], styrka)
    namnare = _sudda(vikt, styrka)[..., None]
    sudd = np.where(namnare > 0.01, taljare / np.maximum(namnare, 0.01), arr)
    return Image.fromarray(np.clip(sudd + 0.5, 0, 255).astype(np.uint8))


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
        bakgrund = _sudda_bakgrunden(im, mask, styrka)

    resultat = Image.composite(im, bakgrund, mjuk)
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.suffix.lower() in (".jpg", ".jpeg"):
        resultat.save(dst, format="JPEG", quality=JPEG_KVALITET)
    else:
        resultat.save(dst)
    return dst
