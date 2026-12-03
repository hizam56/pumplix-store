#!/usr/bin/env python3
"""Decode images-b64.json into images/*.jpg. Used by the Pages workflow."""
import json, base64
from pathlib import Path
data = json.loads(Path("images-b64.json").read_text())
out = Path("images")
out.mkdir(exist_ok=True)
for name, blob in data.items():
    (out / name).write_bytes(base64.b64decode(blob))
print("decoded", len(data), "jpegs")
