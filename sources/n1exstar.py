#!/usr/bin/env python3
"""POG N1EXSTAR — EXTERIOR STAIN/WATERPROOFING 12FT 7FT 16IN R-L NATIONAL. CON/COR. Live 7/2/2026.
UPC page 9 of 16 (Segment 3 only so far). UPC only. Rows are shelves top to bottom (row 1 = items standing on top of the unit).
Items with a dashed right edge continue into the next segment. Lines "upc x1 x2 y1 y2" in photo pixels (approximate)."""
from _rows import build

META = dict(name="Exterior Stain/Waterproofing", pog="N1EXSTAR", title="EXTERIOR STAIN/WATERPROOFING 12FT 7FT 16IN R-L NATIONAL", live="2026-07-02")
NEXT = "Extends into Segment 4."

build("n1exstar-seg3", dict(META, segment=3), (150, 330, 1370, 1545), [
  """241048 158 378 433 500
101007 385 518 393 500
241116 525 855 333 500
367604 860 1072 430 500
360049 1078 1285 432 500
362517 1293 1337 433 500""",
  """938719 155 318 610 755
928710 320 482 608 755
918711 482 645 608 755
000690 645 990 585 755
987513 990 1340 533 750""",
  """778620 152 322 843 1010
918315 330 665 865 1010
918711 665 828 865 1010
918612 830 1165 862 1010
360278 1167 1347 785 1008""",
  """928314 152 492 1100 1275
928710 492 662 1100 1275
928611 662 995 1097 1275
367543 995 1180 1040 1275
367666 1180 1360 1040 1275""",
  """938313 152 490 1385 1535
938719 492 660 1383 1535
938610 663 1000 1380 1535
367543 1005 1188 1300 1535
360018 1190 1365 1300 1535""",
 ], notes={"362517": NEXT, "987513": NEXT + " Two facings (one label).", "367666": NEXT, "360018": NEXT,
           "241048": "Two facings side by side (one label), on top of the unit.", "101007": "Two facings side by side (one label), on top of the unit.",
           "241116": "Two facings side by side (one label), on top of the unit.", "367604": "Two facings side by side (one label), on top of the unit.",
           "360049": "Two facings side by side (one label), on top of the unit.", "000690": "Two facings side by side (one label).",
           "918315": "Two facings side by side (one label).", "918612": "Two facings side by side (one label).",
           "928314": "Two facings side by side (one label).", "928611": "Two facings side by side (one label).",
           "938313": "Two facings side by side (one label).", "938610": "Two facings side by side (one label).",
           "938719": "Two spots: row 2 (left end) and row 5.", "928710": "Two spots: row 2 and row 4.",
           "918711": "Two spots: rows 2 and 3.", "367543": "Two spots: rows 4 and 5."})
