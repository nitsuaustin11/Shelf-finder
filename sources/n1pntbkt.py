#!/usr/bin/env python3
"""POG N1PNTBKT — (P)AINTERS BUCKETS 4FT 7FT 16IN NA NATIONAL (first letter cut off). CON/COR. Live 9/5/2026.
UPC page 5 of 7. The Segment box is blank on the planogram; this is a single 4 ft section, so it is filed as Segment 1. UPC only.
Rows are shelves top to bottom. Lines "upc x1 x2 y1 y2" in photo pixels (approximate)."""
from _rows import build

META = dict(name="Painters Buckets", pog="N1PNTBKT", title="PAINTERS BUCKETS 4FT 7FT 16IN NA NATIONAL", live="2026-09-05")

build("n1pntbkt-seg1", dict(META, segment=1), (310, 280, 1130, 1615), [
  """111535 325 482 360 532
088363 482 910 310 662
088363 910 1122 280 662""",
  """000619 325 437 882 1010
000301 437 452 660 1010
387077 452 518 715 1010
212096 518 625 755 880
212096 518 625 880 1010
212089 625 773 735 870
212089 625 773 870 1010
149750 773 1122 708 1010""",
  """111012 312 418 1190 1228
409454 418 503 1085 1228
350565 503 615 1060 1228
351067 615 763 1080 1228
355515 763 922 1060 1230
355560 922 1130 1100 1230""",
  """000155 318 405 1280 1430
015007 405 505 1280 1430
025006 505 600 1325 1430
025204 600 693 1285 1430
693157 693 1125 1295 1435""",
  """115225 318 418 1550 1605
115232 425 530 1525 1605
093011 535 640 1570 1605
543103 645 728 1512 1605
543103 730 810 1560 1605
099037 815 965 1510 1605
099051 970 1115 1505 1605""",
 ], strips={"000301"}, notes={
  "088363": "Two spots on the top shelf; the left one is two facings wide.",
  "000301": "Narrow vertical strip between 000619 and 387077 (likely a sign or label holder).",
  "212096": "Printed twice on the planogram (two stacked facings).", "212089": "Printed twice on the planogram (two stacked facings).",
  "149750": "Two facings side by side (one label).", "693157": "Two facings side by side (one label).",
  "543103": "Two spots side by side (tall one, then short one)."})
