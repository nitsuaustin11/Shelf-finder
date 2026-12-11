#!/usr/bin/env python3
"""POG S1POLYST — POLY SHEETING 8FT 7FT 16IN NA NATIONAL. SUPER. Live 1/20/2023.
UPC pages 7-8 of 11 (Segments 1-2). UPC only. Rows are shelves top to bottom.
Seg 1 row 2 shows "582?" on the upright at the right edge: the cut-off end of 582052, whose box in Seg 2 row 2 has a dashed left edge.
Lines "upc x1 x2 y1 y2" in photo pixels (approximate)."""
from _rows import build

META = dict(name="Poly Sheeting", pog="S1POLYST", title="POLY SHEETING 8FT 7FT 16IN NA NATIONAL", live="2023-01-20")

build("s1polyst-seg1", dict(META, segment=1), (135, 340, 1425, 1560), [
  """582052 140 530 360 505
582090 530 890 372 505
543015 893 1278 380 510
001744 1278 1350 420 505""",
  """001768 150 1000 610 705
450016 1035 1320 528 695
582052 1340 1356 520 700""",
  """001805 160 1020 790 920
543022 1052 1375 775 915""",
  """002048 165 1005 1030 1120
543022 1030 1390 975 1115""",
  """002086 170 1075 1180 1325
912507 1175 1405 1235 1325""",
  """002192 172 1050 1385 1540
914006 1135 1420 1440 1540""",
 ], strips={"582052"}, notes={
  "582052": "Two spots: top shelf, and a sliver at the right end of row 2 that extends into Segment 2.",
  "001744": "Extends into Segment 2.", "543022": "Two spots (rows 3 and 4); both extend into Segment 2.",
  "912507": "Extends into Segment 2.", "914006": "Extends into Segment 2."})

build("s1polyst-seg2", dict(META, segment=2), (125, 255, 1430, 1540), [
  """001744 128 800 340 465
350019 805 1052 330 465
350026 1055 1385 340 465""",
  """582052 135 525 505 660
582090 565 940 512 660
543015 980 1390 515 655""",
  """543022 145 240 735 880
550839 272 655 688 880
501701 685 1400 730 880""",
  """543022 148 210 945 1090
551553 232 715 920 1090
501824 735 1410 965 1090""",
  """912507 152 325 1215 1300
501770 428 1415 1120 1305""",
  """914006 155 385 1420 1510
501848 470 1420 1320 1510""",
 ], notes={
  "001744": "Extends in from Segment 1.", "582052": "Extends in from Segment 1.",
  "543022": "Two spots (rows 3 and 4); both extend in from Segment 1.",
  "912507": "Extends in from Segment 1.", "914006": "Extends in from Segment 1."})
