import os
import sys
from pathlib import Path

TEXT = "The plant has started using me to hold its pens. I’m a mug, not stationery. It’s 3 PM; I’d like my job back and a coffee refill."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
