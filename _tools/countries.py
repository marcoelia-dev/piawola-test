import json, sys
src, out, year = sys.argv[1], sys.argv[2], sys.argv[3]
G = {
 "1914": ({"United Kingdom of Great Britain and Ireland": "A", "France": "A", "Kingdom of Italy": "A",
           "German Empire": "X", "Austro-Hungarian Empire": "x", "Belgium": "o", "Luxembourg": "o",
           "Netherlands": "n", "Switzerland": "n", "Denmark": "n", "Sweden": "n", "Spain": "n", "Norway": "n"}, (-14, 43, 16, 58)),
 "1938": ({"United Kingdom": "A", "USSR": "A", "Armenia": "A",
           "Algeria (France)": "a", "Morocco (France)": "a", "Tunisia": "a", "Libya": "a", "Egypt": "a", "Mandatory Palestine (GB)": "a",
           "Israel": "a", "Mesopotamia (GB)": "a", "Syria (France)": "a", "French West Africa": "a", "French Equatorial Africa": "a", "Iran": "a",
           "Germany": "X", "Hungary": "x", "Romania": "x", "Bulgaria": "x", "Finland": "x",
           "France": "o", "Belgium": "o", "Netherlands": "o", "Luxembourg": "o", "Denmark": "o", "Norway": "o", "Poland": "o",
           "Czechoslovakia": "o", "Yugoslavia": "o", "Greece": "o", "Albania": "o", "Estonia": "o", "Latvia": "o", "Lithuania": "o", "Italy": "o",
           "Spain": "n", "Portugal": "n", "Switzerland": "n", "Sweden": "n", "Turkey": "n", "Ireland": "n", "Andorra": "n",
           "Spanish Morocco": "n", "Rio De Oro": "n", "Spanish Sahara": "n", "Saudi Arabia": "n", "Hejaz": "n", "Hail": "n"}, (-32, 24, 75, 66)),
}[year]
groups, (x0, y0, x1, y1) = G
def clip(ring):
    def cut(pts, inside, inter):
        res = []
        for i in range(len(pts)):
            a, b = pts[i - 1], pts[i]
            if inside(b):
                if not inside(a): res.append(inter(a, b))
                res.append(b)
            elif inside(a): res.append(inter(a, b))
        return res
    pts = ring[:-1] if ring[0] == ring[-1] else ring[:]
    for inside, inter in (
        (lambda p: p[0] >= x0, lambda a, b: [x0, a[1] + (b[1] - a[1]) * (x0 - a[0]) / (b[0] - a[0])]),
        (lambda p: p[0] <= x1, lambda a, b: [x1, a[1] + (b[1] - a[1]) * (x1 - a[0]) / (b[0] - a[0])]),
        (lambda p: p[1] >= y0, lambda a, b: [a[0] + (b[0] - a[0]) * (y0 - a[1]) / (b[1] - a[1]), y0]),
        (lambda p: p[1] <= y1, lambda a, b: [a[0] + (b[0] - a[0]) * (y1 - a[1]) / (b[1] - a[1]), y1])):
        if not pts: return []
        pts = cut(pts, inside, inter)
    keep = []
    for p in pts:
        q = [round(p[0], 2), round(p[1], 2)]
        if not keep or abs(q[0] - keep[-1][0]) + abs(q[1] - keep[-1][1]) >= 0.05: keep.append(q)
    if len(keep) < 3: return []
    return keep + [keep[0]]
g = json.load(open(src, encoding="utf-8")); feats = []; skipped = set()
for f in g["features"]:
    n = f["properties"].get("NAME"); geom = f["geometry"]
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    out_p = []
    for poly in polys:
        rings = [r for r in (clip(r) for r in poly) if r]
        if rings and len(rings[0]) >= 4: out_p.append([rings[0]] + rings[1:])
    if not out_p: continue
    if n not in groups: skipped.add(n); continue
    feats.append({"n": n, "g": groups[n], "c": out_p})
json.dump(feats, open(out, "w", encoding="utf-8"), separators=(",", ":"), ensure_ascii=False)
print(year, len(feats), "countries; not coloured:", skipped)
