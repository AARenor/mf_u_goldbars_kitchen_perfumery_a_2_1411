"""Write one short DIY perfume recipe for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Mandarin peel on the counter all afternoon. In grams: lavender 1.2, mandarin 2.0, blackcurrant 1.2, petitgrain 0.6, orange blossom 0.5, jasmine 0.5, musk 0.6, vanilla 0.5, cedar 0.5, ambergris 0.4, into 32 g alcohol. Four weeks, patch test. The peel still smells of it."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        out_dir = os.environ["OUTPUT_DIR"]
    else:
        out_dir = "/output"
    dest = Path(out_dir)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
