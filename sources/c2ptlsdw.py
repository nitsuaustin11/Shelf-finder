#!/usr/bin/env python3
"""POG C2PTLSDW — DEWALT/POWER TOOLS 8FT 7FT 22IN L-R NATIONAL/ELEVATE. CONV. Live 6/19/2026.
UPC pages 8-9 of 14 (Segments 1-2). UPC only.
Top: pegboard hook rows; then the boxed display (boxes overlap on the planogram, so rows 3-4 split them into back/front,
positions approximate); bottom: the lower cabinet (most labels there repeat display items = boxed stock).
Edge strip Seg 1 "65666?" is the left end of 656665 (Seg 2 row 3, dashed left edge).
Lines "upc x1 x2 y1 y2" in photo pixels (approximate)."""
from _rows import build

META = dict(name="DeWalt Power Tools", pog="C2PTLSDW", rowLabelAt="top",
            title="DEWALT/POWER TOOLS 8FT 7FT 22IN L-R NATIONAL/ELEVATE", live="2026-06-19")
CAB = "Two spots: on the display above and boxed in the lower cabinet."


def cab(spec, y1, y2, w=45):
    return "\n".join(f"{u} {int(x) - w} {int(x) + w} {y1} {y2}" for u, x in (p.split(":") for p in spec.split()))


build("c2ptlsdw-seg1", dict(META, segment=1), (155, 330, 1400, 1530), [
  """782333 166 282 340 460
315166 293 411 340 460
963411 422 538 340 460
683289 551 666 340 460
375955 679 795 337 458
782326 806 922 337 458
472760 935 1051 337 458
963374 1061 1177 337 458
307000 1191 1306 337 458""",
  """650724 172 395 495 639
650731 424 651 490 635
878456 682 905 495 637
113601 937 1163 488 628
085328 1182 1351 488 612
656665 1366 1387 640 720""",
  """812085 161 324 755 884
064799 356 538 734 877
325905 543 735 737 874
736299 735 945 729 874
699983 908 1066 726 868
709958 1054 1148 708 847
954136 1205 1338 679 858""",
  """758215 195 295 805 937
904810 317 477 793 932
736435 475 656 801 932
745413 664 795 782 928
738309 1001 1068 782 1000
625142 1075 1180 737 919
262330 1205 1398 820 870
625173 1282 1398 860 955""",
  cab("904810:223 758215:323 812085:407 064799:497 325905:586 745413:671 736435:755 736299:860 699983:962 709958:1107 625142:1228 954136:1339", 1080, 1240)
  + "\n" + cab("625173:1107", 1190, 1235),
  cab("909631:423 738309:1107", 1255, 1350) + "\n" + cab("489171:370 349916:734 820998:1123", 1380, 1515),
 ], strips={"656665"}, notes={
  "656665": "Narrow strip at the right edge: the left end of 656665, which hangs in Segment 2.",
  "262330": "Extends into Segment 2 (mostly hidden behind 954136 on this page).", "625173": "Extends into Segment 2. " + CAB,
  "954136": "Extends into Segment 2 (lower cabinet). " + CAB,
  "904810": CAB, "758215": CAB, "812085": CAB, "064799": CAB, "325905": CAB, "745413": CAB, "736435": CAB,
  "736299": CAB, "699983": CAB, "709958": CAB, "625142": CAB, "738309": CAB,
  "909631": "Boxed in the lower cabinet.", "489171": "Boxed in the lower cabinet.", "349916": "Boxed in the lower cabinet.",
  "820998": "Boxed in the lower cabinet."})

build("c2ptlsdw-seg2", dict(META, segment=2), (135, 320, 1420, 1545), [
  """065818 162 341 358 563
881258 383 448 353 474
880855 480 564 352 472
881272 578 675 350 445
724159 699 925 350 455
433723 983 1157 345 500
242028 1202 1362 335 532""",
  """934534 396 601 495 640
956833 641 823 475 662
551533 823 1073 525 645
637503 1086 1365 538 672""",
  """656665 136 441 660 760
557818 396 628 700 780
262316 633 880 672 810
757133 867 1138 705 787
736633 1088 1396 750 1000""",
  """262330 143 325 830 893
625173 143 352 893 960
262354 336 659 845 950
592239 392 809 900 1015
597173 846 978 885 960
829922 820 905 950 985
532143 1013 1331 855 1015""",
  cab("954136:245 656665:429 829922:598 597173:761 637503:903 557818:1056 757133:1219 262316:1356", 1080, 1255),
  cab("551533:993", 1300, 1400) + "\n" + cab("262330:487 736633:1272", 1385, 1460) + "\n"
  + cab("532143:814 262354:1019 592239:503", 1460, 1530),
 ], notes={
  "656665": "Extends in from Segment 1. " + CAB, "262330": "Extends in from Segment 1. " + CAB, "625173": "Extends in from Segment 1.",
  "954136": "Extends in from Segment 1 (lower cabinet).", "829922": "Mostly hidden behind 597173 on the display. " + CAB,
  "557818": CAB, "262316": CAB, "757133": CAB, "736633": CAB, "551533": CAB, "637503": CAB,
  "262354": CAB, "592239": CAB, "597173": CAB, "532143": CAB,
  "736633": "Large item at the right of the display. " + CAB})
