"""Validate the profile's local artwork and responsive image markup."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text(encoding="utf-8")
paths = re.findall(r'(?:src|srcset)="(assets/[^"]+)"', readme)
missing = [p for p in paths if not (root / p).is_file()]
assert not missing, f"Missing assets: {missing}"
for path in set(paths):
    if path.endswith(".svg"):
        ET.parse(root / path)
for picture in re.findall(r"<picture>(.*?)</picture>", readme, re.S):
    assert re.search(r'<img[^>]+width="100%"', picture), "A panel lacks responsive width"
assert len(re.findall(r'assets/cairo-circuit/[^"]+-light\.svg', readme)) >= 9
assert "<table" not in readme.lower(), "Fixed-width tables can overflow on small screens"
print(f"Profile valid: {len(set(paths))} local assets, responsive panels, no fixed-width tables.")
