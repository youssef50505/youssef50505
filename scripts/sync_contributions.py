"""Copy the contribution calendar into the studio's stable public URLs."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for theme in ("light", "dark"):
    name = f"contributions-{theme}.svg"
    data = (ROOT / "assets" / name).read_bytes().replace(b"\r\n", b"\n")
    for directory in ("studio/public", "docs/studio"):
        target = ROOT / directory / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
