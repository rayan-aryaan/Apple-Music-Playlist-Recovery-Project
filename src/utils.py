from pathlib import Path


def ensure_dirs():
    Path('outputs').mkdir(exist_ok=True)
    Path('outputs/debug').mkdir(exist_ok=True)