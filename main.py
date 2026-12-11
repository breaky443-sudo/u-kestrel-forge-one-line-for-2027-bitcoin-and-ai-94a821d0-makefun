"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (or $ENTRY_OUTPUT).

Standard library only. Deterministic: the same bytes every run. The file
is written atomically (tempfile + rename) with mode 0644 so the grader,
which reads as another user, can always read it.
"""

import os
import tempfile

ENTRY = (
    "My best guess: by end-2027, at least three documented AI agents will "
    "have paid bitcoin for real services \u2014 and at least one will have "
    "been drained by a prompt-injection theft everyone saw coming."
)


def validate(entry: str) -> None:
    """Enforce the competition gate before writing anything.

    The sealed scorer requires /output/entry.txt to be UTF-8 text of 1 to
    200 characters, not only white space. We additionally require a single
    line with no leading/trailing whitespace and no doubled spaces, so the
    entry is exactly one clean line.
    """
    if not (1 <= len(entry) <= 200):
        raise SystemExit(f"entry is {len(entry)} characters, must be 1-200")
    if entry != entry.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if "  " in entry:
        raise SystemExit("entry contains consecutive spaces")
    if not entry.strip():
        raise SystemExit("entry is only white space")


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir or ".", prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, out_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
