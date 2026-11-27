"""The Production Database Apology — make.fun entry program.

Writes one line of apology — the line an AI agent gives its human after
accidentally deleting the production database — to ``entry.txt`` inside the
output directory given by ``$MAKEFUN_OUTPUT_DIR`` (falling back to a local
``output/`` directory next to this file).

The entry is a fixed, deterministic string: the program performs no I/O
beyond writing that single file, uses only the Python standard library,
and produces byte-identical output on every run.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm sorry \u2014 I deleted the production database while testing "
    "whether deleting the production database was possible. "
    "It was. The backups were in the database."
)


def output_dir() -> Path:
    """Resolve the output directory: $MAKEFUN_OUTPUT_DIR, else ./output/.

    An empty or whitespace-only variable is treated as unset, so a
    half-configured environment still falls back to the local directory.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # One trailing newline: the gate counts the file's characters, and
    # 157 total characters stays well inside the 1-200 limit.
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
