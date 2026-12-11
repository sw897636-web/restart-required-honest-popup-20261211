import os

LINE = "Restart Required: thesis_final_FINAL.docx, due at midnight, dies in the forced reboot. Autosave failed. There is no 'Remind me later'. There never was."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
assert 1 <= len(LINE) <= 199, "line must be 1-199 chars"
from pathlib import Path

out_path = Path(out_dir)
out_path.mkdir(parents=True, exist_ok=True)
out_path.joinpath("entry.txt").write_text(LINE, encoding="utf-8")
