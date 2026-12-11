#!/usr/bin/env python3
"""POG S2CMUTLR — (L)EVELS/MARKING/PRECISION 8FT 7FT 16IN R-L NATIONAL (first letter cut off). COR/SUP. Live 9/17/2026.
ACE NUMBER pages 5-6 of 13 (Segments 1-2). ACE ONLY so far: no UPC page was sent, so "upc" is empty (add UPCs to these lines later).
Seg 1 was photographed sideways; coordinates are on the page turned upright (1932 x 2576 px). Seg 2 is in photo pixels.
Irregular pegboard: rows are hook rows by hook height, top to bottom (labels drawn at the top); the base/kick plate is the last row.
Left out (labels overlap on the planogram and can't be read whole): Seg 1 "27?36" behind 2008382; Seg 2 "?857498" and "2586133"
(two labels printed over each other), "27?36" again, "...097" and "20..." hidden under base labels.
Lines "ace x1 x2 y1 y2" (approximate)."""
import json, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shelves")
META = dict(name="Levels/Marking/Precision Tools", pog="S2CMUTLR", rowLabelAt="top",
            title="LEVELS/MARKING/PRECISION 8FT 7FT 16IN R-L NATIONAL", live="2026-09-17")


def build_ace(sid, meta, frame, rows, notes=None, strips=(), base=False):
    """Same as _rows.build, but each line is "ace x1 x2 y1 y2" (Ace-only planogram)."""
    x0, y0, x1, y1 = frame
    rws, items, labels = [], [], []
    for r, block in enumerate(rows):
        ys = []
        for line in block.strip().splitlines():
            p = line.split()
            a = p[0]
            a1, a2, b1, b2 = (float(v) for v in p[1:5])
            assert a.isdigit() and 5 <= len(a) <= 7 and a2 > a1 and b2 > b1, (sid, a)
            items.append({"ace": a, "upc": "", "x": round(a1 - x0), "y": round(b1 - y0), "w": round(a2 - a1), "h": round(b2 - b1), "row": r + 1})
            if a not in strips:
                ys += [b1, b2]
        rws.append([round(min(ys) - y0), round(max(ys) - y0)])
        labels.append("Base" if base and r == len(rows) - 1 else "")
    sh = {"id": sid, **meta, "location": "", "layout": "rows", "notes": notes or {},
          "size": {"w": round(x1 - x0), "h": round(y1 - y0)}, "rows": rws, "rowLabels": labels if any(labels) else [], "items": items}
    json.dump(sh, open(os.path.join(OUT, sid + ".json"), "w"))
    print(sid, len(items), "items,", len(rws), "rows")


def s2(block):  # seg 1 coordinates were read on a half-size view; double them
    return "\n".join(" ".join([p[0]] + [str(int(v) * 2) for v in p[1:5]]) for p in (l.split() for l in block.strip().splitlines()))


EDGE = "Narrow strip at the left edge of Segment 2's page / right edge of Segment 1's page; listed on both."

build_ace("s2cmutlr-seg1", dict(META, segment=1), (150, 490, 1820, 2240), [
  s2("""2133429 85 170 268 395
21453 168 230 268 378
20970 236 303 268 395
20990 305 372 270 395
22018 373 440 272 345
2108520 442 508 272 338
21895 512 574 272 405
2007466 577 642 272 400
2037081 657 730 295 358
20967 740 757 285 660
20286 762 795 270 775
2008391 870 905 268 345"""),
  s2("""20999 92 172 410 515
2392918 183 275 412 540
2058683 284 330 412 505
26329 330 388 412 505
22013 384 432 358 410
2395853 452 500 345 410
22009 384 432 432 480
2108546 452 500 420 480
2093425 512 578 425 550
2037082 652 735 390 490
21227 722 738 400 660"""),
  s2("""2139046 88 105 520 700
2189892 113 160 530 585
26327 183 230 540 608
21005 233 316 540 640
2004281 320 365 520 610
2102275 384 432 505 553
2108553 452 500 495 550
2056689 662 720 487 575
20474 888 896 520 550"""),
  s2("""2058687 320 365 625 712
2102267 384 432 578 628
22019 452 500 580 628
2100030 512 575 570 690
20860 578 648 612 700
23573 655 733 612 700
2454148 885 896 640 680
2008361 885 896 680 720
2008366 855 885 680 722"""),
  s2("""2301190 108 188 600 955
21003 186 232 630 870
2058080 236 320 665 760
2102259 384 432 652 700
22021 452 500 652 700
24772 503 613 715 795
28002 620 733 715 795"""),
  s2("""2058084 236 320 775 870
29066 335 348 760 800
29064 348 362 760 800
2058664 335 358 725 975
2058668 362 378 725 975
29285 390 400 760 800
29067 400 410 760 800
2058667 395 410 800 975
2058666 425 440 725 975
29065 420 432 800 840
29068 432 445 800 840
2058692 455 470 725 975
29284 478 488 800 840
29284 488 498 800 840
2058665 485 500 840 975
2467231 515 613 812 890
2196491 620 733 812 890
2058490 738 783 825 895
2008382 805 892 810 860
2008384 805 892 860 900"""),
  s2("""20877 226 292 885 945
2008393 518 578 905 1005
2001535 580 640 905 1005
2467033 645 705 905 1010
2138758 712 770 905 1000
2196384 778 835 905 1000"""),
  s2("""2135317 100 192 965 1045
25272 224 332 948 1045
2301695 333 372 975 1040
20865 381 420 975 1040
28976 427 468 975 1040
20864 475 515 975 1040
20912 518 578 1005 1045
20927 580 640 1005 1045
20931 645 680 1005 1045
27910 683 708 1005 1045
2008394 765 792 1000 1045
2138774 795 835 1000 1045
2138766 838 892 975 1045"""),
  s2("""9121425 95 115 1095 1115
9124193 190 210 1095 1115
9126127 250 270 1095 1115"""),
 ], base=True, strips={"2139046", "20474", "2454148", "2008361", "20967", "20286", "21227", "2058664", "2058668", "2058667", "2058666", "2058692", "2058665"},
 notes={"2139046": "Narrow vertical strip at the left edge (likely a sign or label holder).",
        "20474": EDGE, "2454148": EDGE, "2008361": EDGE, "2008366": "Extends into Segment 2.", "2008391": "Extends into Segment 2.",
        "21227": "Long thin item beside 20967; extends into Segment 2.",
        "20967": "Long thin item hanging down the right side.", "20286": "Long thin item hanging down the right side.",
        "2008382": "Partly hidden behind other items; extends into Segment 2.", "2008384": "Partly hidden behind other items; extends into Segment 2.",
        "29284": "Two facings on one pair of hooks.",
        "2058664": "Long item in the middle hook bank.", "2058668": "Long item in the middle hook bank.", "2058667": "Long item in the middle hook bank.",
        "2058666": "Long item in the middle hook bank.", "2058692": "Long item in the middle hook bank.", "2058665": "Long item in the middle hook bank.",
        "9121425": "Small label on the base / kick plate.", "9124193": "Small label on the base / kick plate.", "9126127": "Small label on the base / kick plate."})

build_ace("s2cmutlr-seg2", dict(META, segment=2), (95, 360, 1370, 1615), [
  """2008391 100 475 510 600
25794 515 580 510 875
2008372 590 655 510 880
2453843 675 730 510 870
2008364 745 815 520 1125
25793 830 890 510 1230
2008360 905 975 505 1230
2453801 985 1055 505 1230
2008368 1075 1130 485 1215
2008363 1130 1185 485 1215
2008367 1195 1255 365 1545
2008375 1285 1335 480 1495""",
  """27097 158 470 615 705
2117562 155 368 710 770""",
  """21227 108 320 800 865
20474 108 320 865 930
25865 340 500 797 912
2365823 535 578 890 1025
27093 610 655 890 1025
2008379 680 740 885 1065
2008362 760 820 880 1120""",
  """2008366 120 165 1050 1150
2454148 205 300 1035 1100
2008361 300 390 1035 1100
27243 435 512 1025 1205
2117497 530 665 1045 1210
2008370 690 795 1140 1212""",
  """2037762 125 240 1250 1500
2054027 330 440 1230 1290
2008382 360 440 1260 1300
2008384 360 440 1300 1340
27094 330 440 1340 1400
2054006 330 440 1400 1500
2117471 660 720 1220 1310
2008390 735 805 1220 1330
20431 815 880 1235 1350
24539 895 965 1235 1320
28939 1060 1200 1235 1365""",
  """2058688 245 335 1395 1510
2054001 440 540 1390 1505
2001660 665 735 1365 1470
2809770 750 860 1365 1470
2053317 870 930 1365 1455
2008835 945 1035 1380 1545
2008836 1050 1135 1380 1515
2053999 1155 1210 1380 1495""",
  """2444651 730 780 1465 1600
2036279 785 830 1455 1600
2408680 838 945 1520 1600
2003887 950 1055 1535 1600
2032852 1060 1135 1555 1600
27219 1142 1218 1550 1600
28139 1225 1365 1495 1600""",
  """20854 215 240 1530 1600
2007154 255 285 1530 1600
20851 300 325 1530 1600
2198562 445 470 1530 1600
2008396 555 575 1530 1600
2008397 585 600 1530 1600
2400158 600 612 1530 1600
2109692 612 640 1530 1600""",
 ], base=True, strips={"2008367", "2008375"},
 notes={"2008391": "Extends in from Segment 1.", "21227": "Extends in from Segment 1.", "20474": "Extends in from Segment 1.",
        "2008366": "Extends in from Segment 1.", "2454148": "Extends in from Segment 1.", "2008361": "Extends in from Segment 1. Label is partly cut off on this page.",
        "2008382": "Several labels overlap here on the planogram; position approximate. Extends in from Segment 1.",
        "2008384": "Several labels overlap here on the planogram; position approximate. Extends in from Segment 1.",
        "2054027": "Label partly overlapped by another label on the planogram.", "27094": "In the cluster of overlapping labels (position approximate).",
        "2054006": "In the cluster of overlapping labels (position approximate).",
        "2008379": "Drawn faint/dashed on the planogram.", "2008362": "Drawn faint/dashed on the planogram.",
        "2008367": "Very long item hanging the full height on the right.", "2008375": "Very long item hanging the full height at the far right.",
        "2032852": "Small label (hard to read).",
        "20854": "Small label on the base / kick plate.", "2007154": "Small label on the base / kick plate (another label overlaps it).",
        "20851": "Small label on the base / kick plate.", "2198562": "Small label on the base / kick plate.",
        "2008396": "Small label on the base / kick plate.", "2008397": "Small label on the base / kick plate.",
        "2400158": "Tiny label on the base / kick plate.", "2109692": "Small label on the base / kick plate."})
