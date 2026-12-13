"""Fridge-light confession, written out one line at a time.

The light has preferences, a favourite person, and a grudge. It also
has exactly one way to testify: shine on the evidence.
"""

import os
from pathlib import Path

# Rosa is kind to the bulb. Dan is not. The light remembers both.
LINE = (
    "Rosa talks to me; Dan raids me. I lit him eating her last 2 meatballs "
    "at 3am whispering 'they'd spoil,' he'll blame her at breakfast, "
    "so I lit his thumbprint."
)


def main() -> None:
    """Write the line to entry.txt and verify it survived the trip."""
    assert len(LINE) <= 160, f"line is {len(LINE)} characters, over the 160 limit"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)

    # Read it back: a confession nobody can read helps nobody.
    assert entry_path.read_text(encoding="utf-8") == LINE + "\n"
    print(LINE)


if __name__ == "__main__":
    main()
