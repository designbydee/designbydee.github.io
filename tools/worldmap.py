# topojson land -> Mercator SVG path. usage: python3 -I worldmap.py land.json out.txt
import json, math, sys
t = json.load(open(sys.argv[1])); sx, sy = t['transform']['scale']; tx, ty = t['transform']['translate']
arcs = []
for a in t['arcs']:
    x = y = 0; pts = []
    for dx, dy in a: x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
    arcs.append(pts)
W = 1000; LAT0, LAT1 = 84, -58
merc = lambda la: math.log(math.tan(math.pi / 4 + math.radians(la) / 2))
Y0, Y1 = merc(LAT0), merc(LAT1); H = W * (Y0 - Y1) / (2 * math.pi)
def P(lo, la): la = max(min(la, LAT0), LAT1); return ((lo + 180) / 360 * W, (Y0 - merc(la)) / (Y0 - Y1) * H)
def ring(idx):
    pts = []
    for i in idx:
        a = arcs[i] if i >= 0 else arcs[~i][::-1]
        pts += a if not pts else a[1:]
    return pts
out = []
for g in t['objects']['land']['geometries']:
    polys = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]
    for poly in polys:
        for r in poly:
            pts = [P(*p) for p in ring(r)]
            if all(py >= H - 0.5 for _, py in pts): continue  # antarctica sliver
            # split rings that wrap across the antimeridian into separate pieces
            pieces = [[]]
            for j, (px, py) in enumerate(pts):
                if pieces[-1] and abs(px - pieces[-1][-1][0]) > W / 2: pieces.append([])
                pieces[-1].append((px, py))
            for pc in pieces:
                s = []; last = None
                for px, py in pc:
                    q = (round(px, 1), round(py, 1))
                    if q != last: s.append(f"{q[0]:g},{q[1]:g}"); last = q
                if len(s) > 2: out.append('M' + 'L'.join(s) + 'Z')
open(sys.argv[2], 'w').write(json.dumps({'w': W, 'h': round(H, 1), 'd': ''.join(out)}))
print(W, round(H, 1), len(''.join(out)))
