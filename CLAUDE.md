# Shelf Finder – instructions for Claude

Static site; every push to `main` deploys (each deploy may cost hosting credits — batch changes into as few pushes as possible). No build step.

## Adding a shelf (the main job here)
Austin sends two photos of one planogram segment: the Ace # page and the "LAST 6 DIGITS OF THE UPC #" page.
1. Read the footer: POG ID and Segment → shelf id `<pog lowercase>-seg<n>`, file `shelves/<id>.json`.
2. Orient as the shelf is faced: hook symbol = top of each tag, black bar = base at the bottom. Pages may be photographed sideways.
3. Pick the layout: shelves / hook rows → `"layout": "rows"` (Row from top, Position from left); a pure pegboard of vertical hook stacks → `columns` (Column from left, Spot from top).
4. Write the transcription as a script in `sources/<pog>.py` (see `sources/c3inbulr.py`): per row, UPC labels with x-extents from the UPC page, and the Ace numbers in the same order. It asserts equal counts and writes the shelf files. If counts differ, stop and ask.
5. Zoom into the photos (crop with PIL, rotate sideways pages) to read digits — don't trust the downscaled view.
   Irregular pegboards (see `sources/n3avphdc.py`): give each item an explicit `row` = hook row by hook height, top to bottom, and set `"rowLabelAt": "top"`.
   UPC-only sections are fine (Austin may skip the Ace page): leave `ace` empty. When an Ace page comes later, add the Ace numbers to the same source lines.
   Ace page with a different shape or rotation: rotate it upright, then match each Ace box to the UPC box at the same position.
6. Items that straddle two segments appear on both pages: keep them in both files with an "Extends into/in from Segment N" note. Repeated facings of one item stay as separate entries.
7. Run `python3 tools/shelf.py` — fix every ERROR, review warnings — then commit and push to `main`.
8. Tell Austin which numbers were hard to read, and flag every assumption.
Format of a shelf file is documented at the top of `tools/shelf.py`. Don't edit `shelves/index.json` by hand.
