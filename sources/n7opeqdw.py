#!/usr/bin/env python3
"""POG N7OPEQDW — (DE)WALT/OUTDOOR POWER EQUIPMENT 8FT 7FT 22IN L-R NATIONAL/ELEVATE (first letters cut off). CORE. Live 9/19/2026.
UPC pages 7-8 of 11 (Segments 1-2). UPC only.
Top: hook rows; middle: large boxed tools hung from the top bar (boxes overlap and some labels are printed twice per box,
one entry each, positions approximate); bottom: one shelf.
Edge strips: Seg 1 "61831?" = left end of 618311 (Seg 2); Seg 2 "?8933" = right end of 818933 (Seg 1).
Lines "upc x1 x2 y1 y2" in photo pixels (approximate)."""
from _rows import build

META = dict(name="DeWalt Outdoor Power Equipment", pog="N7OPEQDW", rowLabelAt="top",
            title="DEWALT/OUTDOOR POWER EQUIPMENT 8FT 7FT 22IN L-R NATIONAL/ELEVATE", live="2026-09-19")
TWICE = "Large boxed item; its label is printed twice on the planogram."

build("n7opeqdw-seg1", dict(META, segment=1), (135, 400, 1340, 1580), [
  """349800 151 436 418 1341
113022 348 630 418 1335
113046 612 889 418 1335
785143 848 1071 406 960
798570 1077 1165 494 629
818933 1165 1312 494 624""",
  """411851 1077 1165 665 747
513104 1175 1312 665 753""",
  """735469 912 1095 859 1376
676526 1001 1321 753 1229
618311 1306 1322 1180 1230""",
  """057500 177 304 1418 1576
011137 312 412 1492 1576
011144 421 521 1492 1576
784085 528 603 1424 1576
618533 610 1336 1492 1576""",
 ], strips={"618311"}, notes={
  "349800": TWICE, "113022": TWICE, "113046": TWICE, "676526": TWICE,
  "785143": "Large boxed item hung behind/right of 113046; its label is printed twice on the planogram (once low on 113046's box).",
  "818933": "Extends into Segment 2.", "618311": "Narrow strip at the right edge: the left end of 618311, which hangs in Segment 2.",
  "618533": "Extends into Segment 2."})

build("n7opeqdw-seg2", dict(META, segment=2), (195, 445, 1310, 1545), [
  """818933 190 203 490 630
339272 231 360 474 636
109308 373 499 480 636
673846 518 584 480 558
633376 587 654 480 558
937351 677 743 488 561
653688 744 812 488 561
742313 812 879 488 561
809573 879 948 488 561
684866 954 1054 491 643
691734 1068 1168 491 702
809597 1181 1281 491 741""",
  """411844 227 366 649 719
948951 501 601 597 694
362801 614 716 597 694
437400 727 829 597 694
470919 840 946 597 694""",
  """618311 203 459 719 1236
798198 434 712 743 1336
994392 699 903 752 1352
838559 879 1092 747 1358
992336 1096 1301 739 1280
716369 1151 1307 999 1358""",
  """618533 203 468 1458 1541
740814 476 1307 1408 1541""",
 ], strips={"818933"}, notes={
  "818933": "Narrow strip at the left edge: the right end of 818933, which hangs in Segment 1.",
  "618311": "Extends in from Segment 1. " + TWICE, "618533": "Extends in from Segment 1.",
  "798198": TWICE, "994392": TWICE + " Upper label is faint.", "838559": TWICE, "992336": TWICE})
