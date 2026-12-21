"""Banner (light, dark) and avatar for the RAELOS-archive profile: one gate per course.

When a course is closed out, set its last field to True and run: python3 source/art.py
Then move the course from the "gates closed" line to the table in profile/README.md.
Needs Google Chrome to turn the SVGs into PNGs (the labels use Avenir Next, so render on a Mac).
"""
from pathlib import Path
import subprocess
import tempfile
OUT = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
COURSES = [("cybsec", "#168f7a", True), ("SWD", "#5b4bd6", True), ("SWT", "#c2410c", False),
           ("DIP", "#be185d", False), ("Haskell", "#4d7c0f", False), ("OS", "#1d4ed8", False)]
W, H, DW, DH = 1280, 400, 124, 222
FLOOR = 300

def shade(c, k):
    v = [int(c[i:i+2], 16) for i in (1, 3, 5)]
    v = [round(x * k) if k <= 1 else round(x + (255 - x) * (k - 1)) for x in v]
    return "#" + "".join(f"{x:02x}" for x in v)

def arch(x, y, w, h):
    r = w / 2
    return f"M{x} {y+h}V{y+r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h}Z"

def gate(i, x, name, color, is_open, t):
    y, r = FLOOR - DH, DW / 2
    frame = arch(x - 11, y - 11, DW + 22, DH + 11)
    out = [f'<clipPath id="c{i}"><path d="{arch(x, y, DW, DH)}"/></clipPath>']
    if is_open:
        out.append(f'<polygon points="{x+18},{FLOOR} {x+DW-18},{FLOOR} {x+DW+16},{H} {x-16},{H}" fill="url(#s{i})"/>')
        out.append(f'<linearGradient id="s{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{shade(color, t["spill"])}" stop-opacity="{t["spill_a"]}"/><stop offset="1" stop-color="{shade(color, t["spill"])}" stop-opacity="0"/></linearGradient>')
    out.append(f'<path d="{frame}" fill="{t["frame"]}"/>')
    if is_open:
        lw = 25
        far, near = shade(color, t["far"]), shade(color, t["near"])
        out.append(f'<g clip-path="url(#c{i})"><rect x="{x}" y="{y}" width="{DW}" height="{DH}" fill="{t["inside"]}"/>'
                   f'<path d="M{x} {FLOOR-88}Q{x+r-14} {FLOOR-132} {x+DW} {FLOOR-74}V{FLOOR}H{x}Z" fill="{far}"/>'
                   f'<path d="M{x} {FLOOR-40}Q{x+r+18} {FLOOR-82} {x+DW} {FLOOR-52}V{FLOOR}H{x}Z" fill="{near}"/>'
                   f'<polygon points="{x},{y} {x+lw},{y+6} {x+lw},{FLOOR-13} {x},{FLOOR}" fill="{color}"/>'
                   f'<polygon points="{x+DW},{y} {x+DW-lw},{y+6} {x+DW-lw},{FLOOR-13} {x+DW},{FLOOR}" fill="{color}"/>'
                   f'<path d="M{x+lw} {y+6}V{FLOOR-13}M{x+DW-lw} {y+6}V{FLOOR-13}" stroke="{shade(color, .72)}" stroke-width="3"/></g>')
    else:
        d = shade(color, .74)
        out.append(f'<g clip-path="url(#c{i})"><rect x="{x}" y="{y}" width="{DW}" height="{DH}" fill="{color}"/></g>'
                   f'<path d="{arch(x+12, y+12, DW-24, DH-26)}" fill="none" stroke="{d}" stroke-width="3"/>'
                   f'<path d="M{x+r} {y+1}V{FLOOR}M{x+12} {FLOOR-86}H{x+DW-12}" stroke="{d}" stroke-width="3"/>'
                   f'<circle cx="{x+r-10}" cy="{FLOOR-106}" r="4.5" fill="{shade(color, 1.75)}"/><circle cx="{x+r+10}" cy="{FLOOR-106}" r="4.5" fill="{shade(color, 1.75)}"/>')
    out.append(f'<text x="{x+r}" y="{FLOOR+56}" text-anchor="middle" fill="{t["ink"] if is_open else t["mute"]}" font-weight="{700 if is_open else 500}">{name}</text>')
    return "".join(out)

def banner(t):
    gap = (W - 6 * DW) / 7
    gates = "".join(gate(i, round(gap + i * (DW + gap), 1), *c, t) for i, c in enumerate(COURSES))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Avenir Next" font-size="29">'
            f'<rect width="{W}" height="{H}" rx="18" fill="{t["wall"]}"/><path d="M0 {FLOOR}H{W}V{H-18}a18 18 0 0 1-18 18H18a18 18 0 0 1-18-18Z" fill="{t["floor"]}"/>{gates}</svg>')

THEMES = {"light": dict(wall="#e4e9ec", floor="#d3dadf", frame="#f7f9fa", inside="#fffdf5", far=1.72, near=1.5, spill=1.35, spill_a=.75, ink="#1c2730", mute="#5a6771"),
          "dark": dict(wall="#1b242c", floor="#131a20", frame="#33404b", inside="#fff6dc", far=1.62, near=1.38, spill=1.15, spill_a=.8, ink="#f1f5f7", mute="#97a5b0")}

def avatar():
    x, y, w, h = 146, 62, 220, 268
    floor = y + h
    fan = "".join(f'<polygon points="{x+22+i*(w-44)/6:.1f},{floor} {x+22+(i+1)*(w-44)/6:.1f},{floor} {512*(i+1)/6:.1f},512 {512*i/6:.1f},512" fill="{c}"/>'
                  for i, (_, c, _) in enumerate(COURSES))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512"><rect width="512" height="512" fill="#1b242c"/>{fan}'
            f'<path d="{arch(x-24, y-24, w+48, h+24)}" fill="#46545f"/><path d="{arch(x, y, w, h)}" fill="#fff6dc"/></svg>')

for name, t in THEMES.items(): (OUT / f"banner-{name}.svg").write_text(banner(t))
(OUT / "avatar.svg").write_text(avatar())


def png(svg, target, width, height, scale):
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([CHROME, "--headless=new", f"--user-data-dir={profile}", "--hide-scrollbars", "--no-first-run",
                        "--default-background-color=00000000", f"--force-device-scale-factor={scale}",
                        f"--window-size={width},{height}", f"--screenshot={target}", svg.as_uri()],
                       check=True, capture_output=True, timeout=60)


for name in THEMES: png(OUT / f"banner-{name}.svg", OUT.parent / "profile" / f"banner-{name}.png", W, H, 2)
png(OUT / "avatar.svg", OUT.parent / "avatar.png", 512, 512, 1)
