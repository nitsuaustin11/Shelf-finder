#!/usr/bin/env python3
"""POG S2TBXTBL — TOOLBELTS/TOOLBOXES 8FT 8FT 22IN NA NATIONAL/ELEVATE. Live 8/30/2024.
UPC pages 7-8 of 12 (Segments 1-2). UPC only. Lines "upc x1 x2 y1 y2" in photo pixels (approximate).
Seg 1 is an irregular pegboard: rows are hook rows by hook height (row labels drawn at the top), then the floor items."""
from _rows import build

META = dict(name="Toolbelts/Toolboxes", pog="S2TBXTBL", title="TOOLBELTS/TOOLBOXES 8FT 8FT 22IN NA NATIONAL/ELEVATE", live="2024-08-30")

build("s2tbxtbl-seg1", dict(META, segment=1, rowLabelAt="top"), (170, 375, 1470, 1700), [
  """206610 190 725 580 768
206634 740 975 600 805
405051 1010 1075 600 710
145018 1090 1143 600 735
031106 1175 1278 605 772
011047 1315 1453 610 720""",
  """012457 187 563 828 970
016202 577 920 840 1048
004179 995 1085 815 948
004643 1130 1270 815 935
315015 1307 1467 763 925""",
  """011009 305 490 1008 1150
004391 932 1038 1002 1100
050237 1058 1275 975 1147
011191 1275 1450 975 1175""",
  """671031 195 280 1070 1670
813371 305 437 1208 1675
703559 467 1080 1200 1685
834925 1122 1450 1190 1690""",
 ], notes={"206610": "Wide item hung on two hooks.", "671031": "Tall item standing at the far left, bottom section."})

build("s2tbxtbl-seg2", dict(META, segment=2), (190, 395, 1465, 1675), [
  """012297 225 390 598 768
012303 395 588 603 790
003677 605 792 612 782
003615 835 1022 617 785""",
  """829488 205 450 805 888
829495 487 1000 793 893
015632 1033 1443 730 895""",
  """243854 203 226 930 1125
829730 228 510 945 1015
829747 567 945 950 1018
816884 1002 1447 927 1018""",
  """357605 230 388 1085 1142
357605 423 608 1115 1145
357599 643 828 1088 1143
357599 863 1050 1117 1145
382577 1083 1450 1088 1145""",
  """276098 196 475 1170 1458
276104 515 1025 1178 1458
276081 1067 1455 1193 1460""",
  """276036 191 495 1518 1662
275985 500 925 1550 1665
816624 932 1458 1508 1665""",
 ], strips={"243854"}, notes={"243854": "Narrow strip on the left edge, rows 3–4 (likely a sign or label holder). First digit slightly clipped — read as 2.",
        "357605": "Two facings side by side in row 4.", "357599": "Two facings side by side in row 4."})
