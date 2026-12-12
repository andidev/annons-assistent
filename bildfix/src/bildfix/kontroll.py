"""Kontrollera att bildfix har det den behöver på den här datorn."""
import os
import platform
from pathlib import Path

from bildfix.bakgrund import STANDARDMODELL


def modellfil(modell: str = STANDARDMODELL) -> Path:
    # rembg sparar modellerna i U2NET_HOME, annars ~/.u2net.
    mapp = Path(os.environ.get("U2NET_HOME", Path.home() / ".u2net"))
    return mapp / f"{modell}.onnx"


def kontroll() -> dict[str, object]:
    try:
        import pillow_heif  # noqa: F401

        heic = True
    except ImportError:
        heic = False
    return {
        "python": platform.python_version(),
        "heic": heic,
        "modell": modellfil().exists(),
    }
