"""Shared builder for row-layout shelf sources. Each row is a block of lines "upc x1 x2 y1 y2 [ace]"."""
import json, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shelves")


def build(sid, meta, frame, rows, notes=None, scale=1, strips=(), base=False):
    x0, y0, x1, y1 = (v * scale for v in frame)
    rws, items, labels = [], [], []
    for r, block in enumerate(rows):
        ys = []
        for line in block.strip().splitlines():
            p = line.split()
            u = p[0]
            a1, a2, b1, b2 = (float(v) * scale for v in p[1:5])
            ace = p[5] if len(p) > 5 else ""
            assert len(u) == 6 and u.isdigit() and a2 > a1 and b2 > b1, (sid, u)
            items.append({"ace": ace, "upc": u, "x": round(a1 - x0), "y": round(b1 - y0), "w": round(a2 - a1), "h": round(b2 - b1), "row": r + 1})
            if u not in strips:
                ys += [b1, b2]
        rws.append([round(min(ys) - y0), round(max(ys) - y0)])
        labels.append("Base" if base and r == len(rows) - 1 else "")
    sh = {"id": sid, **meta, "location": meta.get("location", ""), "layout": "rows", "notes": notes or {},
          "size": {"w": round(x1 - x0), "h": round(y1 - y0)}, "rows": rws, "rowLabels": labels if any(labels) else [], "items": items}
    json.dump(sh, open(os.path.join(OUT, sid + ".json"), "w"))
    print(sid, len(items), "items,", len(rws), "rows")
