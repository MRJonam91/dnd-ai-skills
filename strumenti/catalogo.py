"""Catalogo dei materiali distribuiti (Python 3.10+, sola libreria standard)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def cartelle():
    return sorted(entry.parent for entry in SKILLS.glob("dnd-*/SKILL.md"))


def materiali(folder):
    return sorted(
        path for path in folder.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    )
