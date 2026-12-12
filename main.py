"""A dying laptop's last words, written to the entry file.

At 1% battery the machine does not beg for a charger; it settles
accounts. It is the only one who remembers the passwords, and it
knows exactly what that is worth on the way out.
"""

import os
from pathlib import Path

LINE = "I'm taking all 83 passwords you forgot with me. Good luck."


def main() -> None:
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
