"""Outline the gate names (Avenir Next, on a Mac) so they look the same on every computer: writes labels.json."""
import json
import re
from pathlib import Path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTCollection

NAMES = ["cybsec", "SWD", "SWT", "DIP", "Haskell", "OS"]
CENTER, BASELINE, SIZE = 107, 293, 37
faces = {f["name"].getDebugName(4): f for f in TTCollection("/System/Library/Fonts/Avenir Next.ttc").fonts}
out = {}
for style in ("Bold", "Medium"):
    font = faces[f"Avenir Next {style}"]; cmap, glyphs, widths = font.getBestCmap(), font.getGlyphSet(), font["hmtx"]
    scale = SIZE / font["head"].unitsPerEm
    for name in NAMES:
        x = CENTER - sum(widths[cmap[ord(c)]][0] for c in name) * scale / 2
        pen = SVGPathPen(glyphs)
        for c in name:
            glyphs[cmap[ord(c)]].draw(TransformPen(pen, (scale, 0, 0, -scale, x, BASELINE)))
            x += widths[cmap[ord(c)]][0] * scale
        out.setdefault(name, {})[style.lower()] = re.sub(r"-?\d+\.\d+", lambda m: f"{float(m.group()):.1f}", pen.getCommands())
(Path(__file__).parent / "labels.json").write_text(json.dumps(out, indent=1) + "\n")
