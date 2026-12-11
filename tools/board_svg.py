"""Draws Dartnival's edgeless board (M3-38) as inline SVG, from the game's Config/BoardLayout.asset and
BoardStyleEdgeless.asset numbers (mm). Writes the SVG to stdout."""
import math
ORDER = [20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5]
BULLSEYE, BULL, T_IN, T_OUT, D_IN, D_OUT, BOARD = 6.35, 15.9, 99, 107, 162, 170, 225.5
DARK, LIGHT, RED, MINT, SURROUND, CREAM = "#1B2A5E", "#FFF4E0", "#E0353F", "#3FBFA4", "#101A3E", "#FFE9C2"
WIRE, WIRE_W, OUTLINE_W, NUM_R, NUM_SIZE = "#DDE3EA", 1.3, 3.4, 198, 28

def f(v): return f"{v:.1f}".rstrip("0").rstrip(".")
def pt(r, deg):
    a = math.radians(deg); return f(r * math.sin(a)), f(-r * math.cos(a))
def sector(r1, r2, a0, a1, fill):
    x0, y0 = pt(r2, a0); x1, y1 = pt(r2, a1); x2, y2 = pt(r1, a1); x3, y3 = pt(r1, a0)
    return (f'<path fill="{fill}" d="M{x0} {y0}A{f(r2)} {f(r2)} 0 0 1 {x1} {y1}L{x2} {y2}'
            f'A{f(r1)} {f(r1)} 0 0 0 {x3} {y3}Z"/>')

out = []
v = BOARD + OUTLINE_W / 2 + 1
out.append(f'<svg class="feature-art board" viewBox="{f(-v)} {f(-v)} {f(2*v)} {f(2*v)}" width="132" height="132" role="img" aria-label="Dartnival\'s dartboard">')
out.append('<defs><radialGradient id="shade" r="170" cx="0" cy="0" gradientUnits="userSpaceOnUse">'
           '<stop offset="0.75" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.22"/>'
           '</radialGradient></defs>')
out.append(f'<circle r="{f(BOARD)}" fill="{SURROUND}"/>')
for i, n in enumerate(ORDER):
    a0, a1 = i * 18 - 9, i * 18 + 9
    dark = i % 2 == 0
    seg, ring = (DARK, RED) if dark else (LIGHT, MINT)
    out += [sector(BULL, T_IN, a0, a1, seg), sector(T_IN, T_OUT, a0, a1, ring),
            sector(T_OUT, D_IN, a0, a1, seg), sector(D_IN, D_OUT, a0, a1, ring)]
out.append(f'<circle r="{f(BULL)}" fill="{MINT}"/><circle r="{f(BULLSEYE)}" fill="{RED}"/>')
out.append(f'<circle r="{f(D_OUT)}" fill="url(#shade)"/>')
wires = [f'<circle r="{f(r)}"/>' for r in (BULLSEYE, BULL, T_IN, T_OUT, D_IN, D_OUT)]
for i in range(20):
    x0, y0 = pt(BULL, i * 18 - 9); x1, y1 = pt(D_OUT, i * 18 - 9)
    wires.append(f'<path d="M{x0} {y0}L{x1} {y1}"/>')
out.append(f'<g fill="none" stroke="{WIRE}" stroke-opacity="0.8" stroke-width="{f(WIRE_W)}">' + "".join(wires) + '</g>')
out.append(f'<circle r="{f(BOARD)}" fill="none" stroke="{CREAM}" stroke-width="{f(OUTLINE_W)}"/>')
nums = []
for i, n in enumerate(ORDER):
    x, y = pt(NUM_R, i * 18)
    nums.append(f'<text x="{x}" y="{y}">{n}</text>')
out.append(f'<g fill="{CREAM}" font-family="Bungee, Impact, \'Arial Black\', sans-serif" font-size="{NUM_SIZE}" '
           f'text-anchor="middle" dominant-baseline="central" aria-hidden="true">' + "".join(nums) + '</g>')
out.append('</svg>')
print("".join(out))
