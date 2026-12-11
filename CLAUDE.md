# Shelf Finder – instructions for Claude

Static site; every push to `main` deploys on Netlify and costs hosting credits. No build step.

## Branches — READ FIRST
- New shelves go on the `pending` branch: `git fetch origin pending && git checkout pending`.
- Commit with `[skip netlify]` in the message and push only `pending` (`git push origin pending`). If the push is rejected, `git pull --rebase origin pending` and push again.
- NEVER push to `main` or merge into `main` unless Austin says "publish". Publish = `git checkout main && git pull && git merge --no-ff pending -m "Publish shelves"` (no skip tag), run `python3 tools/shelf.py`, push `main` once, then `git checkout pending && git merge main && git push origin pending`.
- Full guide: https://claude.ai/artifact/3jWKViZHDPNeb8VxHsaAGT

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
   Shared row builder: `sources/_rows.py` `build(sid, meta, frame, rows, notes, strips=...)`; see `sources/n2ddcpta.py` for an `even()` helper (evenly spaced runs of equal tags), trays, and stacked bins.
   Thin edge strips (sign/label holders cut by the page edge): piece the number together from both neighbouring pages, list it in both files, put it in `strips` so it doesn't stretch row bands.
   One script per POG. If more segments of an existing POG arrive later, add them to that POG's script.
6. Items that straddle two segments appear on both pages: keep them in both files with an "Extends into/in from Segment N" note. Repeated facings of one item stay as separate entries.
7. Run `python3 tools/shelf.py` — fix every ERROR, review warnings — then commit (with `[skip netlify]`) and push to `pending`.
8. Tell Austin which numbers were hard to read, and flag every assumption.
Format of a shelf file is documented at the top of `tools/shelf.py`. Don't edit `shelves/index.json` by hand.

## Aisle groups (Freight tool)
`aisles.json` maps each POG to an aisle group (shelves that sit in the same aisle). When you add a NEW POG, add it to the best-fitting group (POG department digit helps: 1 = paint, 2 = tools, 3 = electrical, 7 = outdoor power), or create a new group if nothing fits. `tools/shelf.py` warns about POGs that aren't listed. Mention the group you picked in your report so Austin can correct it.
