"""Every artefact the prose names exists — the coverage layer the marks do not cover.

The mark device covers claims, not references: a sentence may name a file, a
directory or a script without carrying a mark, and nothing so far checked that
the named thing is there.  This test closes that gap for the mechanical part:
each `\\code{...}` token that is a path — it contains a slash, or ends in a code
extension — must resolve in the repository.

What it cannot check is that the *sentence* describes the artefact correctly;
that is a reading, and the audit of 2026-11-28 (`AUD-002`) is the record of how
such readings are made.
"""

import pathlib
import re

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAIN = ROOT / "main.tex"

CODE = re.compile(r"\\code\{([^}]*)\}")
EXTENSIONS = (".py", ".lean", ".dat", ".md", ".toml", ".json", ".cff", ".bib", ".yaml", ".yml")


def _tokens():
    src = MAIN.read_text(encoding="utf-8")
    for m in CODE.finditer(src):
        tok = m.group(1).replace("\\_", "_").replace("\\allowbreak", "").strip()
        if "/" in tok or tok.endswith(EXTENSIONS):
            yield src.count("\n", 0, m.start()) + 1, tok


def _resolve(candidate):
    """A path with a slash is checked as written; a bare filename anywhere in the tree."""
    if "/" in candidate:
        return (ROOT / candidate).exists()
    if candidate.endswith(EXTENSIONS):
        skip = {"node_modules", ".lake", ".git", "build", "__pycache__"}
        for p in ROOT.rglob(candidate):
            if not skip & set(p.relative_to(ROOT).parts):
                return True
    # a command's first word is not a path ("uv run ...", "pnpm run ...")
    return not candidate.endswith(EXTENSIONS) and "/" not in candidate and candidate in {
        "uv", "pnpm", "npm", "python", "lake", "git", "kkgt",
    }


def test_every_named_path_exists():
    missing = []
    for line, tok in _tokens():
        # a path is checked as written; a command line is checked by its first
        # word only (uv run pytest tests/ -q -> "tests/")
        candidate = tok.split()[0] if " " in tok else tok
        if not candidate or candidate.startswith("-"):
            continue
        if not _resolve(candidate):
            missing.append((line, candidate))
    assert not missing, f"paths named in the prose that do not exist: {missing}"


def test_the_census_of_named_paths_is_not_empty():
    """A guard against a pattern that silently matches nothing."""
    count = sum(1 for _ in _tokens())
    assert count >= 5, f"the path pattern found {count} tokens; check it before trusting it"