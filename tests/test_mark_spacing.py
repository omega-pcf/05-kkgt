"""The marks keep their space — two layers, because a grep is only as good as its pattern.

Layer 1 reads the source: a mark is a bracket, and it is set off from the text
that precedes it by a space or a tie, never glued to the number it follows.  The
pattern has to exclude what is not a mark: the macro definitions
(`\\witness@inside`, `\\witness@names`), the error message (`\\string\\witness`)
and the tokens inside them.  A look-behind on whitespace or `~` does that
without listing the exceptions.

Layer 2 reads the built PDF when one is present: `pdftotext -layout` and a
search for a letter or a closing parenthesis immediately followed by `N[` or
`P[`.  This layer catches what the source pattern cannot — a mark whose space
is present in the source but lost in typesetting, inside a display or a table
cell.  The suite runs without a PDF, so the layer is skipped when none exists;
`pnpm run build` writes one.
"""

import glob
import pathlib
import re
import shutil
import subprocess

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAIN = ROOT / "main.tex"

# a mark used in the text, not defined: \witness[ids]{X} or \witness{X}
# A preceding space, tie or opening brace is fine: the brace is a group (\mbox{...}).
MARK = re.compile(r"(?<![\s~{])\\witness[\[{]")


def test_no_mark_is_glued_to_the_text_that_precedes_it():
    src = MAIN.read_text(encoding="utf-8")
    bad = []
    for m in MARK.finditer(src):
        line = src.count("\n", 0, m.start()) + 1
        bad.append((line, src[max(0, m.start() - 25):m.start() + 25].replace("\n", " ")))
    assert not bad, f"marks with no space before them: {bad}"


def test_no_glued_mark_in_the_rendered_pdf():
    pdfs = sorted(glob.glob(str(ROOT / "build" / "document-*.pdf")))
    if not pdfs or not shutil.which("pdftotext"):
        pytest.skip("no built PDF or no pdftotext")
    text = subprocess.run(
        ["pdftotext", "-layout", pdfs[-1], "-"],
        capture_output=True, text=True, check=True,
    ).stdout
    # A true glue is a letter or ')' followed by the bracket with no space at
    # all; pdftotext -layout keeps the column, so the pattern below allows no
    # space between the two.
    glued = re.findall(r"[A-Za-z0-9)](?:N|P)\[", text)
    assert not glued, f"glued marks in the rendered text: {sorted(set(glued))}"