import json, sys, collections
src, out, x0, y0, x1, y1 = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:7])
drop = sys.argv[7].split("|") if len(sys.argv) > 7 else None  # e.g. "France|German Empire|48.5": that border is redrawn by hand
g = json.load(open(src, encoding="utf-8"))
R = lambda c: (round(c[0], 3), round(c[1], 3))
inb = lambda p: x0 <= p[0] <= x1 and y0 <= p[1] <= y1
segs = collections.defaultdict(set)
names = {}
for i, f in enumerate(g["features"]):
    names[i] = f["properties"].get("NAME")
    geom = f["geometry"]
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    for poly in polys:
        for ring in poly:
            pts = [R(c) for c in ring]
            for a, b in zip(pts, pts[1:]):
                if a != b and (inb(a) or inb(b)):
                    segs[frozenset((a, b))].add(i)
shared = [tuple(s) for s, owners in segs.items() if len(owners) >= 2 and len(s) == 2]
if drop:
    shared = [sg for sg in shared if not ({names[o] for o in segs[frozenset(sg)]} == {drop[0], drop[1]} and min(sg[0][1], sg[1][1]) > float(drop[2]))]
pairs = collections.Counter(tuple(sorted(str(names[o]) for o in segs[frozenset(s)])) for s in shared)
# join shared segments into polylines
adj = collections.defaultdict(list)
for a, b in shared: adj[a].append(b); adj[b].append(a)
used = set(); lines = []
def walk(start, nxt):
    line = [start, nxt]; used.add(frozenset((start, nxt)))
    while True:
        cur = line[-1]; cand = [n for n in adj[cur] if frozenset((cur, n)) not in used]
        if len(adj[cur]) != 2 or not cand: return line
        used.add(frozenset((cur, cand[0]))); line.append(cand[0])
for p in [p for p in adj if len(adj[p]) != 2] + list(adj):
    for n in adj[p]:
        if frozenset((p, n)) not in used: lines.append(walk(p, n))
json.dump({"type": "MultiLineString", "coordinates": [[list(p) for p in l] for l in lines]}, open(out, "w"), separators=(",", ":"))
print(len(shared), "shared segments,", len(lines), "lines"); print(pairs.most_common())
