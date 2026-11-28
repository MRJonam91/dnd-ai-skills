"""Installa skill personali e riconosce copie già identiche."""

import argparse
import hashlib
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from catalogo import SKILLS, cartelle, materiali


def impronte(folder):
    return {
        path.relative_to(folder): hashlib.sha256(path.read_bytes()).digest()
        for path in materiali(folder)
    }


def installa(roots):
    pending = []
    for root in roots:
        if root.resolve().is_relative_to(SKILLS):
            raise ValueError("Scegli una destinazione fuori dalla cartella sorgente skills.")
        for source in cartelle():
            dest = root / source.name
            if dest.exists() or dest.is_symlink():
                if not dest.is_dir() or impronte(dest) != impronte(source):
                    raise ValueError(f"Esiste già una copia differente. Conserva o rinomina {dest} e riprova.")
                print(f"Già installata   {dest}")
            else:
                pending.append((source, dest))
    for source, dest in pending:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=dest.parent) as temporary:
            staged = Path(temporary) / source.name
            shutil.copytree(source, staged, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            if impronte(staged) != impronte(source):
                raise OSError(f"Copia incompleta di {source.name}")
            staged.rename(dest)
        print(f"Installata      {dest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--profilo", nargs="+", choices=("codex", "gemini", "claude"))
    options.add_argument("--destinazione", type=Path, help="Cartella skills alternativa")
    args = parser.parse_args()
    profiles = args.profilo or ["codex"]
    roots = [args.destinazione] if args.destinazione else list(dict.fromkeys(
        Path.home() / (".claude" if name == "claude" else ".agents") / "skills"
        for name in profiles
    ))
    try:
        installa(roots)
    except (OSError, ValueError) as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
