# Shelf Finder

Look up any item by Ace # or UPC (or scan its barcode) and see exactly where it hangs on the shelf.

Live site: deployed by Netlify from the `main` branch. Every push to `main` redeploys automatically.

## Layout

- `index.html` – the app. Loads `shelves/index.json`, then every shelf file listed there.
- `shelves/<id>.json` – one file per shelf segment (format documented in `tools/shelf.py`).
- `shelves/index.json` – generated list of shelves. Don't edit by hand.
- `sources/<pog>.py` – transcription source per planogram; run it to regenerate that planogram's shelf files.
- `tools/shelf.py` – validates all shelf files, formats them, rebuilds `index.json`.

## Adding a shelf

1. Photograph both planogram pages for the segment: the Ace # page and the "last 6 digits of the UPC" page.
2. Send both photos to Claude, plus the aisle/bay location if you want it shown.
3. Claude transcribes them into `shelves/<pog>-seg<n>.json`, pairs Ace # ↔ UPC by position,
   runs `python3 tools/shelf.py`, and pushes to `main`.
4. Netlify redeploys; the shelf appears in the Shelf list and in search.

## Coordinates

Shelf-style segments (rows):
- Row = shelf or hook row, counted top → bottom.
- Position = counted left → right on that row.

Pegboard-style segments (columns):
- Column = hook column, counted left → right facing the shelf.
- Spot = position within the column, counted top → bottom.
- Items wider than one column report a column range; spot is counted in the leftmost column.
