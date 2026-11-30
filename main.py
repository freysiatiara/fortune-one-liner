"""Fortune in One Breath — one-sentence fortune for a person living in 2026.

Writes a single fortune-cookie line to the output path resolved as:
ENTRY_OUTPUT, else OUTPUT_DIR / MAKEFUN_OUTPUT_DIR joined with
"entry.txt", else /output/entry.txt, else this script's own directory.

Standard library only. No network access.
"""

import os

FORTUNE = "Attention is your only daylight, so spend it on what loves you."


def resolve_output_path() -> str:
    """Resolve where entry.txt goes, never relative to the cwd."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    default = "/output/entry.txt"
    try:
        parent = os.path.dirname(default)
        if parent and os.access(parent, os.W_OK):
            return default
    except OSError:
        pass
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main() -> None:
    line = FORTUNE
    # Validation guard: the gate requires UTF-8 text of 1-80 chars,
    # not only whitespace, and a single sentence.
    assert 1 <= len(line) <= 80, "fortune must be 1-80 characters"
    assert line.strip(), "fortune must not be only whitespace"
    assert line.count(".") == 1 and line.endswith("."), "one sentence only"
    line.encode("utf-8")

    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    # Read-back check: the file on disk must hold exactly the validated
    # fortune, at the required mode, or the entry is not trustworthy.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == line, "written entry differs from the validated fortune"
    assert (os.stat(path).st_mode & 0o777) == 0o644, "entry must be mode 0644"


if __name__ == "__main__":
    main()
