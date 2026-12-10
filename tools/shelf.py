#!/usr/bin/env python3
"""Shelf data tool: validate every shelf file, rewrite it in a compact format,
and rebuild shelves/index.json.

Usage:  python3 tools/shelf.py          (validate + format + rebuild index)
        python3 tools/shelf.py --check  (validate only, no writes)

Shelf file format (shelves/<id>.json):
{
  "id": "s3specbl-seg1",           unique, lowercase, used in the URL (#id)
  "name": "Specialty Bulbs",       short product-category name
  "pog": "S3SPECBL", "segment": 1, planogram ID and segment from the page footer
  "location": "",                  optional aisle/bay, e.g. "Aisle 7 · Bay 3" (sorts the shelf list)
  "title": "...", "live": "YYYY-MM-DD",
  "notes": {"<ace>": "text"},      optional per-item notes
  "size": {"w": 1295, "h": 1270},  drawing units; x right, y down, origin = top-left of pegboard
  "columns": [[x1, x2], ...],      left-to-right hook columns (pegboard layout), or
  "layout": "rows", "rows": [[y1, y2], ...], "rowLabels": [...]   top-to-bottom shelf/hook rows
  "items": [{"ace": "...", "upc": "123456", "x":0,"y":0,"w":0,"h":0}, ...]
            "ace" may be "" for UPC-only sections; rows layout items may carry an explicit "row" (1-based)
}
"""
import json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shelves")
CHECK = "--check" in sys.argv


def fmt(sh):
    head = {k: v for k, v in sh.items() if k not in ("columns", "rows", "items")}
    out = "{\n" + ",\n".join(f" {json.dumps(k)}: {json.dumps(v)}" for k, v in head.items())
    for key in ("columns", "rows"):
        if key in sh:
            out += f',\n "{key}": ' + json.dumps(sh[key], separators=(",", ":"))
    out += ',\n "items": [\n' + ",\n".join("  " + json.dumps(i, separators=(",", ":")) for i in sh["items"]) + "\n ]\n}\n"
    return out


def check(sh, fn):
    errs, warns = [], []
    for k in ("id", "name", "size", "items", "rows" if sh.get("layout") == "rows" else "columns"):
        if k not in sh:
            errs.append(f"missing '{k}'")
    if errs:
        return errs, warns
    if sh["id"] + ".json" != fn:
        errs.append(f"id '{sh['id']}' doesn't match file name")
    if not re.fullmatch(r"[a-z0-9-]+", sh["id"]):
        errs.append("id must be lowercase letters, digits, hyphens")
    W, H = sh["size"]["w"], sh["size"]["h"]
    seen = {}
    for i in sh["items"]:
        a = str(i.get("ace", ""))
        u0 = str(i.get("upc", ""))
        if not a and not u0:
            errs.append("item with neither Ace # nor UPC")
        if a and not a.isdigit():
            errs.append(f"bad ace '{a}'")
        if not a:
            a = "upc:" + u0
        if a in seen:
            warns.append(f"{a} appears more than once on this shelf (extra facing?)")
        seen[a] = i
        u = str(i.get("upc", ""))
        if u and not re.fullmatch(r"\d{6}", u):
            errs.append(f"{a}: upc '{u}' is not 6 digits")
        if not u:
            warns.append(f"{a}: no UPC")
        if "row" in i and sh.get("layout") == "rows" and not (1 <= i["row"] <= len(sh.get("rows", []))):
            errs.append(f"{a}: row {i['row']} out of range")
        if i["x"] < -5 or i["y"] < -5 or i["x"] + i["w"] > W + 5 or i["y"] + i["h"] > H + 5:
            warns.append(f"{a}: outside the shelf area")
    its = sh["items"]
    for p in range(len(its)):
        for q in range(p + 1, len(its)):
            A, B = its[p], its[q]
            ox = min(A["x"] + A["w"], B["x"] + B["w"]) - max(A["x"], B["x"])
            oy = min(A["y"] + A["h"], B["y"] + B["h"]) - max(A["y"], B["y"])
            if ox > 15 and oy > 15:
                warns.append(f"{A['ace'] or A['upc']} overlaps {B['ace'] or B['upc']}")
    return errs, warns


def main():
    files = sorted(f for f in os.listdir(ROOT) if f.endswith(".json") and f != "index.json")
    index, bad, ace_where, upc_where, pair = [], 0, {}, {}, {}
    for fn in files:
        path = os.path.join(ROOT, fn)
        sh = json.load(open(path))
        errs, warns = check(sh, fn)
        for e in errs:
            print(f"ERROR {fn}: {e}")
        for w in warns:
            print(f"warn  {fn}: {w}")
        bad += len(errs)
        for i in sh.get("items", []):
            if not i.get("ace"):
                if i.get("upc"):
                    upc_where.setdefault(str(i["upc"]), []).append(sh["id"])
                continue
            ace_where.setdefault(str(i["ace"]), []).append(sh["id"])
            if i.get("upc"):
                prev = pair.setdefault(str(i["ace"]), (str(i["upc"]), sh["id"]))
                if prev[0] != str(i["upc"]):
                    print(f"ERROR {fn}: Ace {i['ace']} paired with UPC {i['upc']} here but {prev[0]} on {prev[1]}")
                    bad += 1
            if i.get("upc"):
                upc_where.setdefault(str(i["upc"]), []).append(sh["id"])
        if not errs and not CHECK:
            open(path, "w").write(fmt(sh))
        index.append({k: sh.get(k, "") for k in ("id", "name", "pog", "segment", "location")} | {"count": len(sh.get("items", [])), "file": fn})
    for a, w in ace_where.items():
        if len(set(w)) > 1:
            print(f"note  Ace {a} appears on several shelves: {', '.join(w)}")
    for u, w in upc_where.items():
        if len(set(w)) > 1:
            print(f"note  UPC {u} appears on several shelves: {', '.join(w)}")
    try:
        grouped = {p for g in json.load(open(os.path.join(ROOT, "..", "aisles.json")))["groups"] for p in g["pogs"]}
        for p in sorted({x["pog"] for x in index if x["pog"]} - grouped):
            print(f"warn  POG {p} isn't in aisles.json (Freight tool will give it its own group)")
    except (OSError, ValueError, KeyError) as e:
        print(f"warn  aisles.json unreadable: {e}")
    if not CHECK:
        json.dump({"shelves": index}, open(os.path.join(ROOT, "index.json"), "w"), indent=1)
        open(os.path.join(ROOT, "index.json"), "a").write("\n")
    print(f"{len(files)} shelves, {sum(x['count'] for x in index)} items, {bad} errors")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
