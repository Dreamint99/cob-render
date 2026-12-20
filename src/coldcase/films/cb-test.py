import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cb_lib import *
B = Board(of=8)
B.photo("p1", "hanssen_portrait", 700, 700, 460, cap="R. HANSSEN")
B.card("c1", 1500, 520, 620, title="FEB 18, 2001", lines=["Foxstone Park, Vienna VA", "Package under footbridge", "Code name: B"])
B.note("n1", 1500, 1150, 320, lines=["WHO", "IS B?"])
s1 = B.shot([[1100, 800, 0.8], [1150, 820, 0.9]])
B.photo("p2", "hanssen_ellis", 2500, 800, 520, cap="ELLIS drop site")
B.string("p1", "c1"); B.string("c1", "p2")
B.chart("ch", 2600, 1500, 820, title="DAYS BETWEEN DROPS", bars=[["1985", 40], ["1986", 75], ["1999", 22, True]], unit="d")
B.clue("Drop site found")
s2 = B.shot([[1700, 900, 0.62], [1800, 950, 0.66]])
B.stamp("p1", "PRIME SUSPECT")
B.strip("tl", 1800, 1820, 3000, marks=[["1979", "GRU"], ["1985", "KGB letter"], ["2001", "Arrest"]], focus=2)
B.clue("Timeline")
s3 = B.shot([[700, 760, 1.1], [1800, 1500, 0.6]])
SEQ = [opener("CASE FILE 00 · VIENNA, VIRGINIA · 2001", "Test board"),
       vo("t1", "one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen", s1),
       vo("t2", "one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen", s2),
       vo("t3", "one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen", s3),
       vo("t4", "one two three four five six seven eight nine ten eleven twelve", EV("hanssen_package", "The package", dict(item="Q-1", case="65A-1234", date="02/18/2001", desc="trash bag, taped"), sub="Found under the bridge")),
       vo("t5", "one two three four five six seven eight nine ten eleven twelve", SUS("ROBERT P. HANSSEN", [("AGE", "56"), ("JOB", "FBI special agent"), ("LINK", "Access to the files")], img="hanssen_portrait", stamp="CHARGED")),
       vo("t6", "one two three four five six seven eight nine ten", CLUES(["Drop site", "Timeline", "Fingerprints on bag"], 8, sub="Fingerprint match")),
       title("TEST", "board engine")]
save(dict(id="cb-test", title="TEST", seq=SEQ, music=[], sfx=[]))
