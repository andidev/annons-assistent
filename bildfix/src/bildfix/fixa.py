"""Grundfix: räta upp, beskära, ljus, kontrast och värme.

Claude bestämmer värdena genom att titta på bilden; den här modulen utför dem exakt.
Bara geometri och globala justeringar: varans utseende i övrigt rörs inte.
"""
import math
from pathlib import Path

from PIL import Image, ImageEnhance

JPEG_KVALITET = 90


def inre_rektangel(b: float, h: float, a_rad: float) -> tuple[float, float]:
    """Största raka rektangel inuti en bild (b × h) som vridits vinkeln a_rad."""
    if b <= 0 or h <= 0:
        return 0.0, 0.0
    sin_a, cos_a = abs(math.sin(a_rad)), abs(math.cos(a_rad))
    lang, kort = max(b, h), min(b, h)
    if kort <= 2 * sin_a * cos_a * lang or abs(sin_a - cos_a) < 1e-10:
        x = 0.5 * kort
        return (x / sin_a, x / cos_a) if b >= h else (x / cos_a, x / sin_a)
    cos_2a = cos_a * cos_a - sin_a * sin_a
    return (b * cos_a - h * sin_a) / cos_2a, (h * cos_a - b * sin_a) / cos_2a


def _kontrollera(rotera, vrid, beskar, ljus, kontrast, varme):
    if rotera not in (0, 90, 180, 270):
        raise ValueError(f"Rotera måste vara 90, 180 eller 270 grader (moturs), inte {rotera}.")
    if not -45 <= vrid <= 45:
        raise ValueError(f"Vridningen måste vara mellan -45 och 45 grader, inte {vrid}.")
    if beskar is not None:
        v, t, h, b = beskar
        if not (0 <= v < h <= 1 and 0 <= t < b <= 1):
            raise ValueError(
                "Beskärningen ska vara vänster,topp,höger,botten som andelar 0–1, "
                f"med vänster < höger och topp < botten. Fick {beskar}."
            )
    for namn, varde in (("Ljus", ljus), ("Kontrast", kontrast)):
        if not 0 < varde <= 3:
            raise ValueError(f"{namn} måste vara större än 0 och högst 3, inte {varde}.")
    if not -1 <= varme <= 1:
        raise ValueError(f"Värmen måste vara mellan -1 och 1, inte {varme}.")


def fixa(
    src: Path,
    dst: Path,
    rotera: int = 0,
    vrid: float = 0.0,
    beskar: tuple[float, float, float, float] | None = None,
    ljus: float = 1.0,
    kontrast: float = 1.0,
    varme: float = 0.0,
) -> Path:
    src, dst = Path(src), Path(dst)
    _kontrollera(rotera, vrid, beskar, ljus, kontrast, varme)
    if not src.exists():
        raise FileNotFoundError(f"Bilden finns inte: {src}")

    with Image.open(src) as original:
        im = original.convert("RGB")

    # Hela kvartsvarv först (bild upp och ner eller på sidan), förlustfritt.
    if rotera:
        im = im.transpose({90: Image.Transpose.ROTATE_90, 180: Image.Transpose.ROTATE_180,
                           270: Image.Transpose.ROTATE_270}[rotera])

    # Beskär först: andelarna gäller bilden som Claude tittade på.
    if beskar is not None:
        b, h = im.size
        v, t, hg, bt = beskar
        im = im.crop((round(v * b), round(t * h), round(hg * b), round(bt * h)))

    if vrid:
        b, h = im.size
        im = im.rotate(vrid, resample=Image.Resampling.BICUBIC, expand=True)
        ib, ih = inre_rektangel(b, h, math.radians(vrid))
        # Ett par pixlar extra marginal mot interpolerade kanter.
        ib, ih = max(1, math.floor(ib) - 2), max(1, math.floor(ih) - 2)
        cx, cy = im.size[0] / 2, im.size[1] / 2
        vanster, topp = round(cx - ib / 2), round(cy - ih / 2)
        im = im.crop((vanster, topp, vanster + ib, topp + ih))

    if ljus != 1.0:
        im = ImageEnhance.Brightness(im).enhance(ljus)
    if kontrast != 1.0:
        im = ImageEnhance.Contrast(im).enhance(kontrast)
    if varme:
        r, g, bl = im.split()
        r = r.point(lambda p: min(255, round(p * (1 + 0.1 * varme))))
        bl = bl.point(lambda p: min(255, round(p * (1 - 0.1 * varme))))
        im = Image.merge("RGB", (r, g, bl))

    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, format="JPEG", quality=JPEG_KVALITET)
    return dst
