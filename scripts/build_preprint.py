"""Build the OSF preprint PDF (paper/preprint/lucky_passes_preprint.pdf) and its source zip.

Stages paper/preprint/main.tex, its sections and tables, the ACL style files, references.bib and the figures in a
temporary folder, then compiles with tectonic (brew install tectonic). Refuses to build if scripts/check_numbers.py
fails, so a PDF with an unverified number can't be made. The main table is regenerated first.

Usage: uv run python scripts/build_preprint.py
"""

import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PAPER = REPO / "paper"
PREPRINT = PAPER / "preprint"
PDF_NAME = "lucky_passes_preprint.pdf"


def run(*args: str) -> bool:
    return subprocess.run([sys.executable, *args], cwd=REPO).returncode == 0


def main() -> int:
    if not run(str(REPO / "scripts" / "make_preprint_table.py")):
        return 1
    if not run(str(REPO / "scripts" / "check_numbers.py")):
        print("check_numbers failed; not building the preprint", file=sys.stderr)
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp)
        for name in ("main.tex", "sections", "tables"):
            source = PREPRINT / name
            (shutil.copytree if source.is_dir() else shutil.copy)(source, stage / name)
        for name in ("acl.sty", "acl_natbib.bst", "references.bib"):
            shutil.copy(PAPER / name, stage / name)
        shutil.copytree(PAPER / "figures", stage / "figures", ignore=shutil.ignore_patterns("*.png"))
        result = subprocess.run(["tectonic", "--keep-logs", "main.tex"], cwd=stage)
        if result.returncode != 0:
            print("tectonic failed", file=sys.stderr)
            return 1
        shutil.copy(stage / "main.pdf", PREPRINT / PDF_NAME)
        with zipfile.ZipFile(PREPRINT / "preprint_source.zip", "w", zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(stage.rglob("*")):
                if path.is_file() and path.suffix not in {".pdf", ".log", ".blg", ".aux", ".bbl", ".out"} or (
                    path.suffix == ".pdf" and "figures" in path.parts
                ):
                    archive.write(path, path.relative_to(stage).as_posix())
        log = (stage / "main.log").read_text(errors="replace")
        for marker in ("undefined", "Overfull \\hbox"):
            for line in log.splitlines():
                if marker in line and ("Citation" in line or "Reference" in line or "Overfull" in line):
                    print("warning:", line)
    print(f"wrote {PREPRINT / PDF_NAME}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
