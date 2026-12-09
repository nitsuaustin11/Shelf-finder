# Shelf Finder

Look up any item by Ace # or UPC (or scan its barcode) and see exactly where it hangs on the shelf.

Live site: deployed from the `main` branch by the host connected to this repo (Cloudflare Pages recommended — 500 free deploys/month;
Netlify's free plan allows only ~20). Every push to `main` redeploys automatically, so batch shelf updates into one push.

## Match mode

Set a target barcode (scan it, type the full number or its last 6, or tap "Use as match target" on a search result),
then tap Start matching. The camera keeps scanning: green ✓ MATCH with a high beep when a barcode is the same product,
red ✗ Not it with a low beep otherwise. A last-6 or Ace # target matches any full barcode ending in it (with or without
the check digit); UPC-A and EAN-13 forms of the same code match each other.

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
