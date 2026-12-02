# Shelf Finder – instructions for Claude

Static site on Netlify; every push to `main` deploys. No build step.

## Adding a shelf (the main job here)
Austin sends two photos of one planogram segment: the Ace # page and the "LAST 6 DIGITS OF THE UPC #" page.
1. Read the footer: POG ID and Segment → shelf id `<pog lowercase>-seg<n>`, file `shelves/<id>.json`.
2. Orient as the shelf is faced: hook symbol = top of each tag, black bar = base at the bottom. Pages may be photographed sideways.
3. Transcribe every tag's number and box (x, y, w, h) in drawing units, origin top-left of the pegboard area. Define `columns` as the left→right hook columns.
4. Pair Ace # ↔ UPC by identical position: same column, same order top→bottom. Column item counts must match on both pages; if not, stop and ask.
5. Run `python3 tools/shelf.py` — fix every ERROR, review warnings — then commit and push to `main`.
6. Tell Austin which numbers were hard to read, and flag every assumption.
Format of a shelf file is documented at the top of `tools/shelf.py`. Don't edit `shelves/index.json` by hand.
