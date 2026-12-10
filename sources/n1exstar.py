#!/usr/bin/env python3
"""POG N1EXSTAR — EXTERIOR STAIN/WATERPROOFING 12FT 7FT 16IN R-L NATIONAL. CON/COR. Live 7/2/2026.
UPC pages 9-11 of 16 (Segments 3, 2, 1 — drawn left to right in that order, traffic flow right-left). UPC only.
Rows are shelves top to bottom (row 1 = items standing on top of the unit). Items with a dashed edge continue into the neighbouring segment. Lines "upc x1 x2 y1 y2" in photo pixels (approximate)."""
from _rows import build

META = dict(name="Exterior Stain/Waterproofing", pog="N1EXSTAR", title="EXTERIOR STAIN/WATERPROOFING 12FT 7FT 16IN R-L NATIONAL", live="2026-07-02")
NEXT = "Extends into Segment 2."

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

build("n1exstar-seg2", dict(META, segment=2), (155, 270, 1365, 1470), [
  """362517 158 328 288 355
361701 337 540 285 355
418068 550 757 283 355
418013 765 972 283 355
810251 980 1188 280 355
810381 1195 1300 280 355""",
  """987513 158 170 400 635
987544 170 530 400 635
987520 535 890 395 635
810244 895 1253 395 630
810374 1255 1340 393 630""",
  """360261 160 340 675 910
362524 345 702 672 910
118012 705 1060 668 905
118067 1065 1345 668 905""",
  """367666 160 350 940 1185
360056 352 715 937 1185
812125 715 1080 935 1182
134609 1085 1355 935 1180""",
  """360018 162 355 1220 1460
361718 358 725 1218 1460
812019 725 1090 1215 1458
001130 1092 1360 1212 1455""",
 ], strips={"987513"}, notes={
  "362517": "Extends in from Segment 3. On top of the unit.", "987513": "Extends in from Segment 3 (only a sliver on this page).",
  "367666": "Extends in from Segment 3.", "360018": "Extends in from Segment 3.",
  "810381": "Extends into Segment 1. On top of the unit.", "810374": "Extends into Segment 1.", "118067": "Extends into Segment 1.",
  "134609": "Extends into Segment 1.", "001130": "Extends into Segment 1.",
  "361701": "Two facings side by side (one label), on top of the unit.", "418068": "Two facings side by side (one label), on top of the unit.",
  "418013": "Two facings side by side (one label), on top of the unit.", "810251": "Two facings side by side (one label), on top of the unit.",
  "987544": "Two facings side by side (one label).", "987520": "Two facings side by side (one label).", "810244": "Two facings side by side (one label).",
  "362524": "Two facings side by side (one label).", "118012": "Two facings side by side (one label).",
  "360056": "Two facings side by side (one label).", "812125": "Two facings side by side (one label).",
  "361718": "Two facings side by side (one label).", "812019": "Two facings side by side (one label)."})

build("n1exstar-seg1", dict(META, segment=1), (188, 330, 1380, 1590), [
  """810381 188 262 455 520
000416 265 395 410 520
000409 400 530 405 515
000393 535 665 400 512
000379 670 800 398 510
180033 805 980 340 500
180026 985 1155 338 498
811425 1160 1335 335 495""",
  """810374 190 455 555 765
811432 460 810 540 760
180033 815 990 565 750
180026 995 1170 562 745
811425 1172 1345 558 742""",
  """118067 190 278 800 1015
108129 283 640 795 1012
108068 642 1000 790 1010
108013 1000 1355 785 1008""",
  """134609 192 282 1052 1270
134593 287 645 1050 1268
134586 648 1005 1045 1265
134005 1008 1365 1040 1262""",
  """001130 192 285 1308 1528
812798 290 650 1305 1525
812774 652 1015 1300 1522
812767 1018 1380 1298 1520""",
  """791765 1145 1180 1565 1585
791802 1345 1378 1562 1582""",
 ], base=True, notes={
  "810381": "Extends in from Segment 2. On top of the unit.", "810374": "Extends in from Segment 2.", "118067": "Extends in from Segment 2.",
  "134609": "Extends in from Segment 2.", "001130": "Extends in from Segment 2.",
  "000416": "Two facings side by side (one label), on top of the unit.", "000409": "Two facings side by side (one label), on top of the unit.",
  "000393": "Two facings side by side (one label), on top of the unit.", "000379": "Two facings side by side (one label), on top of the unit.",
  "180033": "Two spots: on top of the unit and on the top shelf.", "180026": "Two spots: on top of the unit and on the top shelf.",
  "811425": "Two spots: on top of the unit and on the top shelf.", "811432": "Two facings side by side (one label).",
  "108129": "Two facings side by side (one label).", "108068": "Two facings side by side (one label).", "108013": "Two facings side by side (one label).",
  "134593": "Two facings side by side (one label).", "134586": "Two facings side by side (one label).", "134005": "Two facings side by side (one label).",
  "812798": "Two facings side by side (one label).", "812774": "Two facings side by side (one label).", "812767": "Two facings side by side (one label).",
  "791765": "Small label on the base / kick plate.", "791802": "Small label on the base / kick plate."})
