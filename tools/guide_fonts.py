"""Make guide WOFF2 files with fonttools[woff] from the app's assets/fonts."""

from pathlib import Path
from shutil import copyfile
import sys

from fontTools import subset


def build(source):
    destination = Path(__file__).resolve().parents[1] / "docs/assets/fonts"
    # Keep the ranges in sync with reader.css and guide-directory.css.
    scripts = {
        "latin": ("U+0020-007E,U+00A0,U+2010-2014,U+2018-201D,U+2026", "latn"),
        "cyrillic": ("U+0401,U+0410-044F,U+0451", "cyrl"),
    }
    for family, face in (
        ("tektur", "Tektur-Medium"),
        ("fira_sans", "FiraSans-Regular"),
        ("fira_sans", "FiraSans-Medium"),
    ):
        folder = destination / family
        folder.mkdir(parents=True, exist_ok=True)
        copyfile(source / family / "OFL.txt", folder / "OFL.txt")
        for script, (characters, layout) in scripts.items():
            subset.main([
                str(source / family / f"{face}.ttf"),
                "--flavor=woff2",
                f"--unicodes={characters}",
                f"--layout-scripts=DFLT,{layout}",
                "--name-IDs+=13,14",
                f"--output-file={folder / f'{face}-{script}.woff2'}",
            ])


if __name__ == "__main__":
    build(Path(sys.argv[1]))
