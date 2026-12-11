#!/usr/bin/env python3
"""POG TNR1CNSP — SPECIALTY PAINT 4FT 7FT 16IN NA OTC II/CARB07/UTAH/SCAQMD. CON/COR. Live 11/5/2025.
UPC page 5 of 7 (Segment 1). UPC only. Rows are shelves top to bottom; the top "OVERSTOCK SHELF" has no items and is not a row.
Lines "upc x1 x2 y1 y2" in photo pixels (approximate)."""
from _rows import build

META = dict(name="Specialty Paint", pog="TNR1CNSP", title="SPECIALTY PAINT 4FT 7FT 16IN NA OTC II/CARB07/UTAH/SCAQMD", live="2025-11-05")

build("tnr1cnsp-seg1", dict(META, segment=1), (370, 330, 1150, 1590), [
  """241062 372 638 497 695
425654 650 765 445 695
140465 775 890 445 695
357252 900 1015 443 695
357238 1027 1140 440 695""",
  """364238 372 488 738 990
364207 505 618 735 990
364221 635 750 735 990
275136 767 880 735 990
286132 897 1012 735 990
159719 1012 1030 690 965
209131 1030 1145 730 990""",
  """364139 372 487 1030 1280
364153 505 620 1030 1280
364184 637 752 1030 1280
364177 768 882 1030 1280
000691 900 1150 1025 1280""",
  """027119 372 492 1325 1580
027614 505 620 1325 1580
366263 637 752 1325 1580
366287 770 885 1325 1580
366294 905 1020 1325 1580
366614 1038 1150 1325 1580""",
 ], strips={"159719"}, notes={
  "241062": "Two facings side by side (one label).", "000691": "Two facings side by side (one label).",
  "159719": "Narrow vertical strip between 286132 and 209131 (likely a sign or label holder)."})
