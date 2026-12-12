"""Kontrollera att bildfix har det den behöver på den här datorn."""
import platform
from pathlib import Path

from bildfix.bakgrund import STANDARDMODELL


def modellfil(modell: str = STANDARDMODELL) -> Path:
    # Fråga rembg var den sparar modellen; platsen har bytts mellan rembg-versioner.
    from rembg.sessions import sessions_class

    session = next(s for s in sessions_class if s.name() == modell)
    return Path(session.model_dir()) / f"{modell}.onnx"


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
