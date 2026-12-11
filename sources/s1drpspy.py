#!/usr/bin/env python3
"""POG S1DRPSPY — title cut off on the photo (only "...NA NATIONAL" and "...FT 7FT 16IN" visible); name assumed from the POG ID.
CON/COR/SUP. Live 10/7/2026. UPC page 5 of 7 (Segment 1). UPC only.
Top section is pegboard (rows by hook height); shelves follow. Lines "upc x1 x2 y1 y2" in photo pixels (approximate)."""
from _rows import build

META = dict(name="Drop Cloths & Sprayers", pog="S1DRPSPY", rowLabelAt="top",
            title="S1DRPSPY (title cut off on the planogram photo)", live="2026-10-07")

build("s1drpspy-seg1", dict(META, segment=1), (335, 230, 1200, 1590), [
  """295586 345 610 240 550
271153 612 672 262 372
295579 682 765 265 403
167456 776 877 268 395""",
  """115648 338 397 435 595
266944 483 548 435 540
266685 558 613 437 522
266692 628 683 437 523
266722 688 765 438 558
167449 768 857 435 595
300778 862 1170 358 595""",
  """185337 343 405 735 835
274185 410 528 655 830
295609 535 648 643 830
297290 655 800 650 838
313471 805 1007 628 838
300761 1012 1180 640 835""",
  """228387 345 740 822 1018
854346 750 935 945 1015
256212 943 1180 905 1015""",
  """228356 345 552 1070 1210
256182 560 718 1075 1210
215509 720 905 1110 1205
119975 908 1180 1075 1205""",
  """228417 345 515 1270 1395
228349 520 728 1285 1395
900197 735 925 1280 1395
009696 932 1185 1250 1395""",
  """228295 345 545 1470 1575
275190 550 680 1450 1575
119982 683 1188 1465 1575""",
 ], notes={"295586": "Large item hanging at the top left; smaller items hang in front of it.",
           "228387": "Two facings side by side (one label).", "228349": "Two facings side by side (one label).",
           "228295": "Two facings side by side (one label).", "119982": "Two facings side by side (one label).",
           "215509": "Label is faint on the planogram."})
