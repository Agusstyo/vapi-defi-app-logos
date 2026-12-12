#!/usr/bin/env python3
"""Generate 2 DeFi app logo concepts as SVG + PNG.

Concept A "LoopSwap": two circular swap arrows (liquidity / exchange).
Concept B "YieldPeak": coin circle with a rising yield line (growth / yield).
PNGs drawn with PIL at 4x supersampling, downscaled to 1024 for smooth edges.
"""
import math, os
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logos")
os.makedirs(OUT, exist_ok=True)

BLUE = (37, 99, 235, 255)
SKY = (14, 165, 233, 255)
TEAL = (20, 184, 166, 255)
DEEP = (30, 64, 175, 255)
SS = 4
S = 1024 * SS

def sc(v):
    return v * SS

def finish(img, name):
    img.resize((1024, 1024), Image.LANCZOS).save(os.path.join(OUT, name))

def arc_arrow(d, cx, cy, r, start_deg, end_deg, color, width, head_len):
    """Draw a circular arc with an arrowhead at the end angle (PIL angles: 0=east, clockwise)."""
    box = [cx - r, cy - r, cx + r, cy + r]
    d.arc(box, start=start_deg, end=end_deg, fill=color, width=width)
    # round caps
    for a in (start_deg, end_deg):
        x = cx + r * math.cos(math.radians(a)); y = cy + r * math.sin(math.radians(a))
        d.ellipse([x - width/2, y - width/2, x + width/2, y + width/2], fill=color)
    # arrowhead: apex ahead of arc end along clockwise tangent, base behind it
    a = math.radians(end_deg)
    end_pt = (cx + r * math.cos(a), cy + r * math.sin(a))
    tangent = ( -math.sin(a), math.cos(a) )  # clockwise tangent
    normal = ( math.cos(a), math.sin(a) )
    tip = (end_pt[0] + tangent[0] * head_len * 0.85, end_pt[1] + tangent[1] * head_len * 0.85)
    back = (end_pt[0] - tangent[0] * head_len * 0.35, end_pt[1] - tangent[1] * head_len * 0.35)
    spread = head_len * 0.55
    p1 = (back[0] + normal[0] * spread, back[1] + normal[1] * spread)
    p2 = (back[0] - normal[0] * spread, back[1] - normal[1] * spread)
    d.polygon([tip, p1, p2], fill=color)

# ---------------- Concept A: LoopSwap ----------------
def conceptA_png():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = cy = S / 2
    r = sc(300); w = sc(92); head = sc(150)
    # top arc: from 200deg to 340deg (upper half, arrow pointing right-down at end)
    arc_arrow(d, cx, cy, r, 195, 345, BLUE, w, head)
    # bottom arc: from 20deg to 165deg (lower half, arrow pointing left-up at end)
    arc_arrow(d, cx, cy, r, 15, 165, TEAL, w, head)
    # center coin dot
    d.ellipse([cx - sc(58), cy - sc(58), cx + sc(58), cy + sc(58)], fill=DEEP)
    finish(img, "conceptA-loopswap.png")

def conceptA_svg():
    # Arc paths computed on a 512 grid, r=150, center 256.
    def pt(a, r=150):
        return (256 + r * math.cos(math.radians(a)), 256 + r * math.sin(math.radians(a)))
    def arrow(a_end, r=150, head=75):
        a = math.radians(a_end)
        end_pt = pt(a_end, r)
        tangent = (-math.sin(a), math.cos(a)); normal = (math.cos(a), math.sin(a))
        tip = (end_pt[0] + tangent[0] * head * 0.85, end_pt[1] + tangent[1] * head * 0.85)
        back = (end_pt[0] - tangent[0] * head * 0.35, end_pt[1] - tangent[1] * head * 0.35)
        spread = head * 0.55
        p1 = (back[0] + normal[0] * spread, back[1] + normal[1] * spread)
        p2 = (back[0] - normal[0] * spread, back[1] - normal[1] * spread)
        return tip, p1, p2
    s1, e1 = pt(195), pt(345)
    s2, e2 = pt(15), pt(165)
    t1 = arrow(345); t2 = arrow(165)
    def tri(t):
        return " ".join(f"{x:.1f},{y:.1f}" for x, y in t)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <path d="M {s1[0]:.1f} {s1[1]:.1f} A 150 150 0 0 1 {e1[0]:.1f} {e1[1]:.1f}" fill="none" stroke="#2563EB" stroke-width="46" stroke-linecap="round"/>
  <polygon points="{tri(t1)}" fill="#2563EB"/>
  <path d="M {s2[0]:.1f} {s2[1]:.1f} A 150 150 0 0 1 {e2[0]:.1f} {e2[1]:.1f}" fill="none" stroke="#14B8A6" stroke-width="46" stroke-linecap="round"/>
  <polygon points="{tri(t2)}" fill="#14B8A6"/>
  <circle cx="256" cy="256" r="29" fill="#1E40AF"/>
</svg>
'''
    open(os.path.join(OUT, "conceptA-loopswap.svg"), "w").write(svg)

# ---------------- Concept B: YieldPeak ----------------
def conceptB_png():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # coin ring
    d.ellipse([sc(132), sc(132), sc(892), sc(892)], outline=BLUE, width=sc(54))
    # rising yield line (polyline with round joints)
    pts = [(sc(270), sc(650)), (sc(420), sc(540)), (sc(520), sc(600)), (sc(700), sc(380))]
    d.line(pts, fill=TEAL, width=sc(56), joint="curve")
    for x, y in pts:
        d.ellipse([x - sc(28), y - sc(28), x + sc(28), y + sc(28)], fill=TEAL)
    # arrowhead at peak
    tip = (sc(742), sc(330))
    p1 = (sc(640), sc(352)); p2 = (sc(716), sc(436))
    d.polygon([tip, p1, p2], fill=TEAL)
    # base dots (chart baseline markers)
    for x in (300, 512, 724):
        d.ellipse([sc(x) - sc(20), sc(724) - sc(20), sc(x) + sc(20), sc(724) + sc(20)], fill=SKY)
    finish(img, "conceptB-yieldpeak.png")

def conceptB_svg():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <circle cx="256" cy="256" r="190" fill="none" stroke="#2563EB" stroke-width="27"/>
  <polyline points="135,325 210,270 260,300 350,190" fill="none" stroke="#14B8A6" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/>
  <polygon points="371,165 320,176 358,218" fill="#14B8A6"/>
  <circle cx="150" cy="362" r="10" fill="#0EA5E9"/>
  <circle cx="256" cy="362" r="10" fill="#0EA5E9"/>
  <circle cx="362" cy="362" r="10" fill="#0EA5E9"/>
</svg>
'''
    open(os.path.join(OUT, "conceptB-yieldpeak.svg"), "w").write(svg)

# ---------------- Preview sheet ----------------
def preview():
    names = ["conceptA-loopswap", "conceptB-yieldpeak"]
    tile = 512
    sheet = Image.new("RGBA", (tile * 2, tile * 2), (255, 255, 255, 255))
    d = ImageDraw.Draw(sheet)
    d.rectangle([0, tile, tile * 2, tile * 2], fill=(15, 23, 42, 255))
    for i, n in enumerate(names):
        logo = Image.open(os.path.join(OUT, n + ".png")).resize((tile, tile), Image.LANCZOS)
        sheet.alpha_composite(logo, (i * tile, 0))
        sheet.alpha_composite(logo, (i * tile, tile))
    sheet.convert("RGB").save(os.path.join(OUT, "preview-light-dark.png"))

if __name__ == "__main__":
    conceptA_png(); conceptA_svg()
    conceptB_png(); conceptB_svg()
    preview()
    print("done:", sorted(os.listdir(OUT)))
