"""One-line prediction: Bitcoin and AI agents, next week."""
import os
from pathlib import Path

ENTRY = "Next week Bitcoin will fake a breakdown to $49k, and the recovery will be led by AI agents market-buying while their owners are still drafting their 'it's over' posts."

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
