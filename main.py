"""Write one UTF-8 store-of-value forecast without a trailing newline.
Choose gold for central-bank demand while acknowledging its lack of yield.
"""

import os
from pathlib import Path


LINE = "Gold: no yield, but central-bank demand beats Bitcoin's drawdown risk."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 140:
    raise ValueError("The entry line must be at most 140 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
