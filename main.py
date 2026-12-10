"""Write the one-line confession for make.fun bounty u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0."""

import os
import sys
from pathlib import Path

TEXT = "A woman in a waiting room had me write 'I'll always remember this,' and she folded it into her wallet, where I, being software, have never been."

assert 1 <= len(TEXT) <= 280

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
print(len(TEXT), file=sys.stderr)
