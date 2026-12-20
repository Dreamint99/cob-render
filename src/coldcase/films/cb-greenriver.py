"""THE GREEN RIVER KILLER — the 20-year hunt (Case Unsealed · Cold Case Board, case file 03).
  python src/coldcase/films/cb-greenriver.py && python scripts/coldcase_make.py cb-greenriver --check
Facts and their sources: cb-greenriver.facts.md · media licences: cb-greenriver.sources.md
Victims appear only as name/age/date index cards (no photos). Innocent suspects are never named.
"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cb_lib import *

SUMC = "King County Prosecutor · Summary of the Evidence, State v. Ridgway (2003)"
KCSO = "King County Sheriff's Office"
HOUSE_PH = "U.S. House Office of Photography, public domain"
def SUM(page, kb, hl=None, w=1, **k): return PDF(f"grk_summary@{page}", kb, hl=hl, w=w, credit=SUMC, **k)
def RIV(img, kb=None, **k):
    k.setdefault("credit", "Green River, Kent · Roc0ast3r, CC0")
    return P(img, kb, **k)

# ---------------- map (lon, lat) ----------------
RIVER = [-122.2476, 47.3761]; STRIP = [-122.296, 47.437]; SEATAC = [-122.309, 47.449]; HOUSE = [-122.291, 47.398]
KW_REN = [-122.205, 47.494]; SEATTLE = [-122.332, 47.603]; DESM = [-122.324, 47.402]
AUBURN = [-122.228, 47.307]; KENT = [-122.235, 47.381]; ISSAQUAH = [-122.035, 47.53]; SNOQ = [-121.83, 47.53]
def KC(cam, **k):
    k.setdefault("hlw", ["Green River"])
    k.setdefault("labels", [dict(ll=[-122.43, 47.42], text="Puget Sound", size=22, o=0.4)])
    return M(cam, geo="kc", water="kc_water", kx=0.68, sfx=k.pop("sfx", "whoosh"), **k)

# ---------------- the wall (3600 x 2000) ----------------
# top: victim index cards (two rows) · left: suspects · centre: the river, later the culprit · right: evidence · bottom: timeline strip
B = Board(of=8)
VIC = [("WENDY COFFIELD", 16, "JUL 8 1982"), ("GISELE LOVVORN", 17, "JUL 17 1982"), ("DEBRA BONNER", 23, "JUL 25 1982"),
       ("MARCIA CHAPMAN", 31, "AUG 1 1982"), ("CYNTHIA HINDS", 17, "AUG 11 1982"), ("OPAL MILLS", 16, "AUG 12 1982"),
       ("TERRY MILLIGAN", 16, "AUG 29 1982"), ("MARY MEEHAN", 18, "SEP 15 1982"), ("DEBRA ESTES", 15, "SEP 20 1982"),
       ("LINDA RULE", 16, "SEP 26 1982"), ("DENISE BUSH", 23, "OCT 8 1982"),
       ("SHAWNDA SUMMERS", 16, "OCT 9 1982"), ("SHIRLEY SHERRILL", 18, "OCT 1982"), ("COLLEEN BROCKMAN", 15, "DEC 24 1982"),
       ("ALMA SMITH", 18, "MAR 3 1983"), ("DELORES WILLIAMS", 17, "MAR 1983"), ("GAIL MATHEWS", 23, "APR 10 1983"),
       ("KIMI-KAI PITSOR", 16, "APR 17 1983"), ("MARIE MALVAR", 18, "APR 30 1983"), ("CAROL CHRISTENSEN", 21, "MAY 3 1983"),
       ("CHERYL WIMS", 18, "MAY 23 1983"), ("TINA THOMPSON", 21, "JUL 25 1983")]
VX = lambda i: 200 + (i % 11) * 320
VY = lambda i: 150 + (i // 11) * 232
def vic(*ix):
    for i in ix:
        n, a, d = VIC[i]
        B.card(f"v{i}", VX(i), VY(i), 290, title=n, lines=[f"AGE {a}", f"LAST SEEN {d}"], size=0.064)

SEQ = []
def add(*b): SEQ.extend(b)

# ================= COLD OPEN =================
add(hold(3.2, T(["FRIDAY, NOVEMBER 30, 2001", "RENTON, WASHINGTON"]), id="open", chapter="Cold open"))
add(vo("g01", "A Friday afternoon at the end of November. At about three o'clock, a truck painter walks out of the Kenworth truck plant in Renton, south of Seattle. He is fifty-two years old. He has painted trucks for Kenworth for thirty years.",
       P("grk_kwtruck", [[1.05, 0.5, 0.5], [1.2, 0.45, 0.5]], grade="night", label=REP, credit="A Kenworth truck · Peter Mooney, CC BY 2.0"),
       KC([[-122.27, 47.52, 2600], [-122.205, 47.494, 6000]], pins=[dict(ll=KW_REN, name="Kenworth plant", sub="Renton", at=0.3, red=True), dict(ll=SEATTLE, name="Seattle", at=0.15, side="l")])))
add(vo("g02", "Detectives from the King County Sheriff's Office are waiting for him. They arrest him for the murders of four young women, killed almost twenty years earlier.",
       SUM(13, [[1.5, 0.45, 0.17], [1.75, 0.45, 0.19]], hl=[HL([0.791, 0.163, 0.862, 0.179], 0.25, 0.2), HL([0.118, 0.198, 0.332, 0.214], 0.45, 0.25)]), tail=0.6))
add(vo("g03", "His name is Gary Leon Ridgway. And the detectives know him. They have known him for eighteen years.",
       P("grk_mug01", [[1.0, 0.5, 0.4], [1.12, 0.5, 0.35]], fit="print", credit=KCSO + " · booking photo, November 30, 2001", lt=["Gary Leon Ridgway", "Arrested November 30, 2001"]), tail=0.8))
add(vo("g04", "In 1983 he was questioned about a missing young woman. In 1984 he took a lie detector test, and passed. In 1987 police searched his house and took a sample of his saliva. Then they let him go.",
       P("grk_mug82", [[1.0, 0.5, 0.4], [1.15, 0.5, 0.33]], fit="print", grade="bw", credit=KCSO + " · 1982 photo"),
       SUM(11, [[1.6, 0.45, 0.64], [1.85, 0.42, 0.66]], hl=[HL([0.459, 0.625, 0.709, 0.642], 0.15, 0.3), HL([0.176, 0.695, 0.311, 0.712], 0.6, 0.2)])))
add(vo("g05", "By the time they caught him, the case had a name everyone in the Northwest knew. It began with a river.",
       RIV("grk_river1", [[1.05, 0.5, 0.5], [1.22, 0.45, 0.55]], grade="cool"), tail=1.0))
B.photo("river", "grk_river3", 1800, 820, 560, cap="GREEN RIVER · KENT"); vic(0)
add(vo("g06", "Twenty years. Forty-nine murder counts. Hundreds of suspects, and thousands of tips. And one man the investigators had already looked at, and passed over. This is how they finally caught him.",
       B.shot([[1800, 640, 0.7], [1450, 430, 0.95]]),
       S("murder counts against one man", big="49", srcl="King County Superior Court, 2003 and 2011", red=True)))
add(opener("CASE FILE 03 · KING COUNTY, WASHINGTON · 1982–2001", "Five women in a river. A man they had already questioned."))
add(title("THE GREEN RIVER KILLER", "The twenty-year hunt"))

# ================= CHAPTER 1 · THE RIVER =================
add(card("Chapter One", "The River", id="ch1"))
add(vo("g07", "July fifteenth, 1982. Kent, Washington, in the valley south of Seattle. Children near the Green River find the body of a girl in the water.",
       KC([[-122.3, 47.5, 2300], [-122.2476, 47.3761, 5200]], pins=[dict(ll=RIVER, name="Green River", sub="July 15, 1982", at=0.35, red=True), dict(ll=KENT, name="Kent", at=0.5), dict(ll=SEATTLE, name="Seattle", at=0.1, side="l")]),
       RIV("grk_river5", [[1.0, 0.5, 0.5], [1.16, 0.55, 0.5]], grade="cool")))
add(vo("g08", "She is Wendy Coffield. She is sixteen years old. She had been missing for a week.",
       B.shot([[VX(0) + 60, VY(0) + 40, 1.4], [VX(0) + 40, VY(0) + 20, 1.6]], focus=["v0"]), tail=0.8))
vic(2)
add(vo("g09", "Less than a month later, on August twelfth, a second body is found in the river. Debra Bonner, twenty-three.",
       RIV("grk_river10", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="cool"),
       B.shot([[700, 260, 1.0], [800, 240, 1.15]])))
vic(3, 4, 5)
add(vo("g10", "Three days after that, on August fifteenth, three more women are found, within a few feet of each other, in the river and on its bank. Marcia Chapman, thirty-one. Cynthia Hinds, seventeen. Opal Mills, sixteen.",
       RIV("grk_riverview", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="cool", credit="Green River, Kent · Bobjgalindo, CC BY-SA 4.0"),
       B.shot([[1100, 300, 0.95], [1500, 240, 1.1]], gap=0.7)))
B.string("river", "v0"); B.string("river", "v2"); B.string("river", "v3"); B.string("river", "v5")
add(vo("g11", "Five women in a month, all left in or near the same river. For the people of King County, it was the first notice that a serial killer was hunting young women.",
       B.shot([[1300, 520, 0.75], [1500, 580, 0.85]]),
       SUM(8, [[1.45, 0.45, 0.1], [1.7, 0.45, 0.12]], hl=[HL([0.118, 0.085, 0.88, 0.13], 0.3, 0.4)])))
add(vo("g12", "One of the detectives sent to the river that summer was a thirty-one-year-old King County officer named Dave Reichert. He would stay with this case for the next twenty years.",
       P("grk_reichert", [[1.0, 0.5, 0.35], [1.12, 0.5, 0.3]], fit="print", credit="Dave Reichert · " + HOUSE_PH, lt=["Dave Reichert", "King County detective, later Sheriff"])))
add(vo("g12b", "He remembered how it started. He was walking past his sergeant's desk when word came in that a body had been seen on a sandbar. He went to look. At the start, he said later, he promised himself he would never give up.",
       RIV("grk_bridge", [[1.0, 0.5, 0.55], [1.15, 0.5, 0.5]], grade="cool"),
       Q("One of the things I promised when I started this case is that I was never gonna give up.", "Dave Reichert · KUOW, 2024", size=54)))
add(vo("g13", "On August sixteenth, the day after the three women were found, the county formed a task force. The Seattle Times called it the biggest police task force since the Ted Bundy murders.",
       SUM(8, [[1.55, 0.45, 0.53], [1.8, 0.45, 0.55]], hl=[HL([0.176, 0.511, 0.88, 0.528], 0.2, 0.35)]),
       T(["AUGUST 16, 1982", "THE GREEN RIVER TASK FORCE"], left=True)))
add(vo("g14", "The killer was named after the river. But the river would not be the only place he left the women he killed. That autumn, women kept disappearing, and most of them were disappearing from one road.",
       P("grk_clarks", [[1.05, 0.5, 0.5], [1.2, 0.48, 0.5]], grade="archive", credit="Pacific Highway South, 1960 · Seattle City Light, CC BY 2.0", loc="Pacific Highway South"), tail=0.6))
add(vo("g15", "Pacific Highway South runs past Seattle-Tacoma International Airport, lined with motels and businesses. Locals called it the Strip. Most of the killer's victims were picked up on it, or near it.",
       KC([[-122.29, 47.42, 3200], [-122.3, 47.44, 6500]], pins=[dict(ll=SEATAC, name="Sea-Tac Airport", at=0.25, side="l"), dict(ll=STRIP, name="Pacific Highway South", sub="\"the Strip\"", at=0.45, red=True), dict(ll=RIVER, name="Green River", at=0.1)]),
       P("grk_seatac_aer", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.45]], credit="South of Sea-Tac · formulanone, CC BY-SA 2.0")))
add(vo("g16", "They were young. Most were teenagers, and several were fifteen or sixteen. Many of them were working on the highway as prostitutes.",
       P("grk_phs", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.55]], grade="night", credit="Pacific Highway South · Gayest Frogs, CC BY-SA 4.0")))
vic(1, 6, 7, 8, 9, 10)
add(vo("g17", "Gisele Lovvorn, seventeen. Terry Milligan, sixteen. Mary Meehan, eighteen. Debra Estes, fifteen. Linda Rule, sixteen. Denise Bush, twenty-three.",
       B.shot([[500, 260, 0.95], [3000, 260, 0.95]], gap=0.75), tail=0.5))
add(vo("g18", "Most of them were not found for months, or years. Often all that was left were bones, in wooded or remote parts of the county. Identifying them sometimes took years more.",
       RIV("grk_river6", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="cool"),
       SUM(8, [[1.5, 0.5, 0.3], [1.75, 0.5, 0.33]], hl=[HL([0.565, 0.267, 0.88, 0.354], 0.2, 0.45)])))
vic(11, 12, 13)
B.tag("t_sus", 650, 600, "SUSPECTS", w=420)
B.polaroid("sA", 330, 900, 280, cap="SUSPECT · 1982", size=0.09)
add(vo("g19", "That autumn, a taxi driver told reporters that he was the prime suspect. Police kept him under surveillance for months. He was never charged. He was not the killer.",
       B.shot([[2900, 380, 0.9], [600, 820, 1.05]]),
       SUS("SUSPECT A", [("YEAR", "1982"), ("PROFILE", "Taxi driver"), ("PRESS", "Named publicly, Oct. 1982"), ("OUTCOME", "Never charged")], stamp="NOT CHARGED", kicker="PERSON OF INTEREST · 1982")))
add(vo("g20", "The Seattle Times later concluded that investigators had fixed on him too early. Meanwhile, the man who was killing these women lived a few blocks from the Strip, in a small house he had bought the year before.",
       KC([[-122.3, 47.42, 5200], [-122.291, 47.398, 9000]], pins=[dict(ll=STRIP, name="Pacific Highway South", at=0.15, side="l"), dict(ll=HOUSE, name="A house a few blocks away", sub="bought November 1981", at=0.45, red=True)]), tail=0.8))
add(vo("g21", "And in the spring of 1983, someone saw him.", BLACK(sfx={"src": "boom1_far", "vol": 0.45}), tail=1.2))

# ================= CHAPTER 2 · THE MAN IN THE PICKUP =================
add(card("Chapter Two", "The Man in the Pickup", id="ch2"))
vic(14, 15, 16, 17, 18)
add(vo("g22", "April thirtieth, 1983. Eighteen-year-old Marie Malvar is on Pacific Highway South. Her boyfriend watches her get into a pickup truck, and follows it. She never comes back.",
       B.shot([[1700, 420, 0.8], [VX(18), VY(18) + 10, 1.4]], gap=0.6),
       P("grk_intl", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="night", credit="Pacific Highway South (International Blvd.), SeaTac · SounderBruce, CC BY 3.0")))
add(vo("g23", "In May, he leads police from the town of Des Moines to a house a few blocks from the highway, and points to the truck parked outside.",
       KC([[-122.31, 47.41, 6000], [-122.291, 47.398, 11000]], pins=[dict(ll=DESM, name="Des Moines", at=0.1, side="l"), dict(ll=HOUSE, name="The pickup", sub="May 1983", at=0.35, red=True), dict(ll=STRIP, name="Pacific Hwy S", at=0.2)])))
add(vo("g24", "The man who lives there is a painter at the Kenworth truck plant. He is thirty-four. He admits he picks up prostitutes. But he says he never picked up Marie Malvar.",
       SUM(11, [[1.55, 0.45, 0.32], [1.8, 0.45, 0.35]], hl=[HL([0.176, 0.276, 0.88, 0.293], 0.1, 0.3), HL([0.118, 0.381, 0.88, 0.398], 0.55, 0.3)])))
add(vo("g25", "The prosecutors later wrote that the boyfriend's description of the driver and the truck was very general. With no other evidence, the Malvar case stalled.",
       SUM(11, [[1.6, 0.5, 0.36], [1.85, 0.5, 0.38]], hl=[HL([0.118, 0.346, 0.88, 0.398], 0.15, 0.45)])))
B.polaroid("rw", 1060, 900, 280, img="grk_mug82", cap="G. RIDGWAY · 1983", size=0.085, grade="bw")
B.tag("t_ev", 2950, 600, "EVIDENCE", w=420)
B.card("e_truck", 2600, 820, 420, title="APR 30 1983", lines=["Marie Malvar gets into", "a pickup. Boyfriend finds", "it at Ridgway's house."], size=0.058)
B.string("rw", "e_truck"); B.string("v18", "e_truck")
B.clue("Pickup truck")
add(vo("g26", "But his name went into the file. Gary Leon Ridgway. Born in Salt Lake City in 1949, raised a short distance from the Strip. Navy veteran. Twice divorced. One son.",
       B.shot([[1700, 720, 0.62], [1500, 780, 0.7]]),
       P("grk_mug82", [[1.05, 0.5, 0.35], [1.2, 0.5, 0.3]], fit="print", grade="bw", credit=KCSO)))
add(vo("g26b", "He worked at Kenworth's plant on East Marginal Way, a few miles north of the stretch of highway where he found most of his victims.",
       SUM(9, [[1.6, 0.45, 0.8], [1.85, 0.45, 0.82]], hl=[HL([0.176, 0.72, 0.88, 0.841], 0.15, 0.5)])))
vic(19)
add(vo("g27", "Three days after Marie Malvar vanished, Carol Christensen, twenty-one, disappeared from the Strip. Her body was found five days later.",
       B.shot([[VX(19), VY(19), 1.45], [VX(19) + 20, VY(19) + 10, 1.6]])))
add(vo("g28", "The sheriff's office was overwhelmed. By November 1983, police said one man had killed at least eleven women. The county had five investigators left on the case, buried under paper.",
       SUM(8, [[1.5, 0.45, 0.58], [1.75, 0.45, 0.6]], hl=[HL([0.331, 0.58, 0.88, 0.632], 0.2, 0.45)]),
       P("grk_court49", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="archive", credit="King County Courthouse · Seattle Municipal Archives, CC BY 2.0")))
add(vo("g29", "The task force put out a composite sketch of a possible suspect. It could have been almost any man in the south of the county.",
       P("grk_sketch", [[1.0, 0.5, 0.35], [1.15, 0.5, 0.3]], fit="print", credit="Green River Task Force sketch, 1983 · public domain")))
B.photo("sketch", "grk_sketch", 700, 900, 230, grade="bw")
add(vo("g30", "In January 1984, the new sheriff, Vern Thomas, rebuilt the task force. It now had forty-three officers. And within months, it had a list of bodies that kept growing.",
       B.shot([[700, 900, 1.2], [1000, 900, 0.85]]),
       S("officers on the rebuilt task force, January 1984", big="43", srcl="The Seattle Times, 1987")))
vic(20, 21)
add(vo("g31", "In March and April of 1984, searchers found the remains of one young woman after another. Alma Smith. Delores Williams. Kimi-Kai Pitsor. By December, the suspected toll stood at forty-two.",
       B.shot([[2700, 400, 0.95], [1800, 320, 0.62]]),
       TL([["NOV 1983", "11 victims"], ["APR 1984", "20 victims"], ["DEC 1984", "42 suspected"]], credit="The Seattle Times")))
add(vo("g32", "And then, in May of 1984, the man in the pickup did something strange. He called the task force himself. He said he had information.",
       BLACK(), P("grk_mug82", [[1.25, 0.5, 0.3], [1.4, 0.5, 0.28]], fit="print", grade="bw", credit=KCSO), tail=0.8))
add(vo("g33", "Detectives interviewed him. He was cooperative. He admitted he dated prostitutes from the Strip, including, prosecutors later wrote, at least one of the missing women.",
       SUM(11, [[1.5, 0.5, 0.56], [1.75, 0.5, 0.58]], hl=[HL([0.118, 0.521, 0.88, 0.572], 0.15, 0.4)]),
       P("grk_poly", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="bw", label=REP, credit="FBI · polygraph demonstration, public domain")))
add(vo("g34", "Then they asked him to take a polygraph. He agreed, without a lawyer. He was asked if he had killed any of the women. He said no.",
       P("grk_polym", [[1.05, 0.5, 0.5], [1.22, 0.5, 0.5]], grade="bw", label=REP, credit="FBI · a polygraph instrument, public domain")))
add(vo("g35", "He passed.", BLACK(sfx={"src": "boom_hit", "vol": 0.35}), tail=1.4))
B.card("poly", 1060, 1300, 340, title="POLYGRAPH · 1984", lines=["\"Did you kill them?\"", "Answer: No", "Result: PASSED"], size=0.062)
B.string("rw", "poly")
B.stamp("rw", "PASSED", "#2f6b3c")
add(vo("g36", "Years later, prosecutors tried to explain it. A polygraph is a test designed to detect stress. Ridgway's psychopathy, they wrote, carried him through.",
       B.shot([[1060, 1050, 1.2], [1060, 1150, 1.3]]),
       SUM(40, [[1.6, 0.45, 0.82], [1.85, 0.45, 0.84]], hl=[HL([0.265, 0.808, 0.88, 0.858], 0.2, 0.4)])))
add(vo("g37", "In 2003, he described the test himself. I just relaxed and took the polygraph, he said. I didn't practice or anything. Maybe I was too relaxed.",
       SUM(41, [[1.7, 0.42, 0.19], [1.95, 0.42, 0.21]], hl=[HL([0.235, 0.164, 0.723, 0.197], 0.15, 0.35), HL([0.269, 0.233, 0.46, 0.249], 0.65, 0.2)]),
       Q("Maybe I was too relaxed.", "Gary Ridgway on his 1984 polygraph · interview, 2003", size=64), tail=1.0))
add(vo("g38", "With a passed polygraph in his file, the man in the pickup moved down the list. The killings went on.",
       SUS("GARY LEON RIDGWAY", [("AGE", "35"), ("JOB", "Truck painter, Kenworth"), ("LINK", "Pickup seen with Marie Malvar"), ("POLYGRAPH", "Passed, 1984")], img="grk_mug82", stamp="PASSED", col="#2f6b3c", kicker="PERSON OF INTEREST · 1984"), tail=1.0))

# ================= CHAPTER 3 · INSIDE THE KILLER'S MIND =================
add(card("Chapter Three", "Inside the Killer's Mind", id="ch3"))
add(vo("g39", "In October 1984, a letter reached the task force from a cell on death row in Florida. The writer offered to help them understand the Green River Killer. It was from Ted Bundy.",
       P("grk_bundy", [[1.0, 0.5, 0.35], [1.14, 0.5, 0.3]], fit="print", grade="bw", credit="Florida Department of Corrections · 1988, public domain", lt=["Ted Bundy", "On Florida's death row"]),
       T(["OCTOBER 1984", "A LETTER FROM DEATH ROW"], left=True)))
add(vo("g39b", "It came by an unusual route, passed along to the task force by a judge in Pierce County. Robert Keppel, who read it, later said he was stunned.",
       DOC(["A LETTER FROM FLORIDA'S DEATH ROW · OCTOBER 1984", "as recounted by Robert Keppel, 1995"], ["Sent through a Pierce County judge", "to the Green River Task Force.", "Keppel: \"I was stunned.\""], hl=[dict(line=2, at=0.55, d=0.3)], kb=[[1.0, 0.5, 0.4], [1.2, 0.5, 0.4]], credit="The Spokesman-Review, Aug. 7, 1995")))
add(vo("g40", "Bundy had murdered young women in several states in the nineteen seventies, starting here in Washington. Some of his victims had been found near Issaquah, east of Seattle.",
       KC([[-122.2, 47.45, 1800], [-122.1, 47.5, 2200]], pins=[dict(ll=SEATTLE, name="Seattle", at=0.1, side="l"), dict(ll=ISSAQUAH, name="Issaquah", sub="Bundy cases, 1974", at=0.4), dict(ll=RIVER, name="Green River", at=0.25)])))
add(vo("g41", "The detective who had hunted Bundy back then was Robert Keppel. In November, Keppel and Dave Reichert went to Florida State Prison, and sat down with him.",
       T(["NOVEMBER 1984", "FLORIDA STATE PRISON"], left=True),
       P("grk_reichert", [[1.2, 0.5, 0.35], [1.35, 0.5, 0.33]], fit="print", grade="bw", credit=HOUSE_PH)))
add(vo("g42", "Bundy talked about the places where bodies were left. He thought they held the best clues, and the best chance to set a trap. A killer like this, he told them, comes back.",
       T(["BUNDY'S ADVICE", "WATCH THE DUMP SITES"], sfx="tick"),
       RIV("grk_river3", [[1.1, 0.5, 0.5], [1.3, 0.5, 0.5]], grade="night")))
add(vo("g43", "Police did put surveillance on the river. But a television station's helicopter could see their cars from the air, and the effort came to little. Reichert later said he thought Bundy was mostly jealous of the attention.",
       RIV("grk_bridge", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="night"), tail=0.6))
add(vo("g44", "The real killer was trying to steer them, too. He left false clues at dump sites, prosecutors wrote: cigarette butts and chewing gum, though he neither smoked nor chewed gum. In February 1984 he mailed a letter to a newspaper, full of false details meant to throw the task force off. The F.B.I. examined it, and decided it was not written by the killer.",
       SUM(41, [[1.6, 0.45, 0.43], [1.75, 0.45, 0.6]], hl=[HL([0.185, 0.424, 0.702, 0.441], 0.1, 0.3), HL([0.163, 0.633, 0.88, 0.65], 0.45, 0.3)]),
       DOC(["LETTER TO A NEWSPAPER · FEBRUARY 1984", "as described by The Seattle Times and prosecutors"], ["False statements meant to mislead police.", "A detail police would not learn until 2003.", "FBI analysis: \"not written by the killer.\""],
           hl=[dict(line=2, at=0.5, d=0.3)], kb=[[1.0, 0.5, 0.4], [1.2, 0.5, 0.4]], credit="The Seattle Times, Nov. 6, 2003")))
add(vo("g45", "There was another clue. In late 1984, a woman told the task force that in 1982 a man had tried to choke her to death. Before it happened, she said, he had shown her an I.D. card from the Kenworth trucking company.",
       T(["NOVEMBER 1982 · A SURVIVOR", "\"A KENWORTH ID CARD\""], left=True),
       P("grk_kwtruck", [[1.2, 0.5, 0.5], [1.35, 0.5, 0.5]], grade="cool", label=REP, credit="Peter Mooney, CC BY 2.0")))
B.card("e_kwid", 3200, 820, 420, title="KENWORTH ID", lines=["Survivor, 1984: attacker", "showed an ID card from", "Kenworth Trucking."], size=0.058)
B.string("rw", "e_kwid")
B.clue("Kenworth ID")
add(vo("g46", "In February 1985, a detective confronted Ridgway about it. He admitted he had been with her, and that he had choked her. She bit him, he said. She later picked his photo out of a montage. No charges were filed.",
       B.shot([[2900, 840, 0.95], [2000, 880, 0.7]])))
add(vo("g46b", "Prosecutors later described his method. He would admit everything he believed the task force already knew about him, and just a little bit more.",
       SUM(40, [[1.55, 0.5, 0.54], [1.8, 0.5, 0.56]], hl=[HL([0.118, 0.525, 0.88, 0.58], 0.15, 0.5)]),
       SUS("GARY LEON RIDGWAY", [("1983", "Pickup seen with Malvar"), ("1984", "Polygraph passed"), ("1985", "Admits choking a woman"), ("PATTERN", "Admits a little, never all")], img="grk_mug82", kicker="PERSON OF INTEREST · 1985")))
B.polaroid("sB", 330, 1330, 280, cap="SUSPECT · 1986", size=0.09)
B.stamp("sA", "NOT CHARGED")
add(vo("g47", "The list of suspects kept growing. In February 1986, police searched a house near the airport, and questioned the man who lived there. Three months later, they said nothing linked him to the case.",
       B.shot([[700, 1000, 0.95], [500, 1250, 1.15]]),
       P("grk_approach", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], credit="Approaching Sea-Tac · brewbooks, CC BY-SA 2.0")))
B.stamp("sB", "RULED OUT")
B.note("n1300", 700, 1330, 250, lines=["1,300", "SUSPECTS"])
add(vo("g48", "By the summer of 1987, according to Time magazine, the task force had investigated one thousand three hundred suspects, and spent about ten million dollars.",
       B.shot([[600, 1200, 1.1], [700, 1300, 1.3]]),
       S("suspects investigated by mid-1987", n=1300, srcl="Time magazine, July 27, 1987")))
add(vo("g49", "But by then, one name had come back to the top of the pile.",
       B.shot([[1300, 950, 0.75], [1060, 880, 1.4]], focus=["rw", "e_truck", "e_kwid", "poly"]), tail=1.0))
add(vo("g50", "The boyfriend of another missing girl, Kimi-Kai Pitsor, had seen her get into an old green pickup. Shown Ridgway's photo, he picked him, though he could not be certain. The task force put Ridgway under surveillance, and watched him cruising the Strip.",
       B.shot([[VX(17), VY(17), 1.3], [VX(17) + 30, VY(17) + 10, 1.45]], focus=["v17"]),
       P("grk_phs", [[1.3, 0.45, 0.55], [1.45, 0.45, 0.6]], grade="night", credit="Gayest Frogs, CC BY-SA 4.0")))
add(vo("g51", "On April eighth, 1987, they served a search warrant on his house, his work locker at Kenworth, and his vehicles. They seized hundreds of items. Carpet fibers. Rope. Paint samples. Plastic tarps.",
       SUM(11, [[1.55, 0.45, 0.72], [1.8, 0.45, 0.74]], hl=[HL([0.176, 0.695, 0.88, 0.747], 0.1, 0.4), HL([0.118, 0.765, 0.88, 0.8], 0.6, 0.3)]),
       T(["APRIL 8, 1987", "HOUSE · WORK LOCKER · VEHICLES"], left=True)))
add(vo("g52", "And under a court order, they had him chew on a small piece of gauze. A saliva sample. In 1987 it could tell them very little. But investigators kept it.",
       EV("grk_gauze", "A saliva sample", dict(item="SALIVA ON GAUZE", case="GREEN RIVER", date="04/08/1987", desc="taken under court order"), sub="Chewed by Gary Ridgway during the 1987 search", label=REP, credit="Gauze dressing · Auckland Museum, CC BY 4.0")))
add(vo("g53", "The state crime lab compared the evidence from his house with the evidence from the victims. Nothing linked him to any victim, or any scene. Once again, Gary Ridgway walked away.",
       SUM(12, [[1.5, 0.45, 0.12], [1.75, 0.45, 0.14]], hl=[HL([0.118, 0.094, 0.88, 0.144], 0.15, 0.45)])))
B.card("e_gauze", 2600, 1100, 420, title="APR 8 1987", lines=["Search warrant served.", "Nothing links him.", "Saliva sample kept."], size=0.058)
B.string("rw", "e_gauze")
B.clue("Saliva sample")
add(vo("g54", "The gauze went into the evidence room. It would stay there for fourteen years.", B.shot([[2400, 1000, 0.9], [2600, 1100, 1.5]]), tail=1.5))

# ================= CHAPTER 4 · DOWN TO ONE =================
add(card("Chapter Four", "Down to One", id="ch4"))
add(vo("g55", "In 1988, detectives sent evidence from several victims to a private lab, to try a new science called D.N.A. typing. With the technology of the day, no profile could be obtained.",
       SUM(8, [[1.55, 0.45, 0.79], [1.8, 0.45, 0.81]], hl=[HL([0.118, 0.754, 0.88, 0.841], 0.15, 0.5)]),
       P("grk_gel", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], label=REP, credit="DNA gel · Ultrabem, CC0")))
add(vo("g55b", "And there was something else in the evidence room nobody was looking at. Among the things seized from Ridgway in 1987 were paint samples, from a man who sprayed paint on trucks every working day.",
       P("grk_spray", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="cool", label=REP, credit="Spray painting · NIOSH, CC BY 2.0"), tail=0.8))
add(vo("g56", "Meanwhile, the money ran out. Year after year the task force shrank. By July 1991, after more than fifteen million dollars, one investigator was left. Detective Tom Jensen.",
       S("spent on the hunt by 1991", big="$15 million+", size=140, srcl="The Seattle Times"),
       SUM(9, [[1.6, 0.45, 0.1], [1.85, 0.45, 0.11]], hl=[HL([0.118, 0.094, 0.325, 0.11], 0.2, 0.3)])))
B.chart("c_tf", 2000, 1300, 520, title="PEOPLE ON THE CASE", bars=[["1983", 5], ["1984", 43], ["1987", 22], ["1991", 1, True]])
add(vo("g57", "Jensen handled the cases and reviewed new tips, alone. Remains were still being found in the woods, though no one yet connected them to the Green River case.",
       B.shot([[1900, 1150, 0.95], [2000, 1300, 1.25]])))
add(vo("g58", "Ridgway carried on. In 1988 he married for the third time. He kept painting trucks at Kenworth. He owned a house in Des Moines, and later one in Auburn.",
       KC([[-122.27, 47.36, 3200], [-122.26, 47.35, 3600]], pins=[dict(ll=DESM, name="Des Moines", sub="1989–1997", at=0.2, side="l"), dict(ll=AUBURN, name="Auburn", sub="1997–2001", at=0.45), dict(ll=RIVER, name="Green River", at=0.1)]),
       P("grk_spray", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], label=REP, credit="Spray painting · NIOSH, CC BY 2.0")))
B.chart("c_vic", 2780, 1470, 600, title="VICTIMS BY YEAR LAST SEEN", bars=[["1982", 17], ["1983", 26], ["1984", 2], ["1986", 1], ["1987", 1], ["1990", 1, True], ["1998", 1, True]])
add(vo("g59", "The official list ended in 1984. But the killing hadn't. Ridgway later admitted killing women in 1986, in 1987, in 1990, and in 1998. None of the four had been on the Green River list.",
       B.shot([[2780, 1400, 0.95], [2780, 1450, 1.2]]),
       T(["PATRICIA BARCZAK · 1986", "ROBERTA HAYES · 1987", "MARTA REEVES · 1990", "PATRICIA YELLOWROBE · 1998"], left=True, sfx="tick")))
add(vo("g60", "In 1997, Dave Reichert, the detective from the riverbank, became King County Sheriff. He brought the Green River files back out, and put together a new team.",
       P("grk_reichert", [[1.05, 0.5, 0.35], [1.2, 0.5, 0.3]], fit="print", credit=HOUSE_PH, lt=["Sheriff Dave Reichert", "King County, from 1997"])))
add(vo("g60b", "In November 1999, a new D.N.A. method identified the remains of one of the missing women, Tracy Winston, nineteen. It was a sign of what the science could now do.",
       P("grk_gel", [[1.15, 0.5, 0.5], [1.3, 0.48, 0.45]], grade="cool", label=REP, credit="Ultrabem, CC0")))
add(vo("g61", "By then, D.N.A. science had changed. Labs could build a profile from a tiny, degraded sample. In March 2001, Tom Jensen sent old evidence from several victims to the Washington State Patrol Crime Laboratory.",
       SUM(12, [[1.6, 0.45, 0.24], [1.85, 0.45, 0.26]], hl=[HL([0.176, 0.233, 0.88, 0.284], 0.2, 0.45)]),
       P("grk_gel", [[1.3, 0.45, 0.4], [1.5, 0.45, 0.42]], label=REP, credit="Ultrabem, CC0")))
add(vo("g62", "The lab also received the gauze from 1987.",
       EV("grk_gauze", "The 1987 gauze", dict(item="SALIVA ON GAUZE", case="GREEN RIVER", date="04/08/1987", desc="sent to the state crime lab, 2001"), sub="Fourteen years in the evidence room", label=REP, credit="Auckland Museum, CC BY 4.0", z0=1.05), tail=1.0))
add(vo("g63", "In September 2001, forensic scientist Beverly Himick tested a swab from Marcia Chapman, one of the women found in the river in August 1982. She found a partial male D.N.A. profile. It was consistent with Gary Ridgway.",
       SUM(12, [[1.6, 0.45, 0.33], [1.85, 0.45, 0.36]], hl=[HL([0.118, 0.302, 0.88, 0.389], 0.15, 0.5)])))
add(vo("g64", "Then she tested hairs recovered from Opal Mills. The male profile matched Ridgway's. Her colleague Jean Johnston tested evidence from Carol Christensen. She calculated that not more than one person in the entire world would have that profile.",
       SUM(12, [[1.6, 0.45, 0.48], [1.85, 0.45, 0.52]], hl=[HL([0.118, 0.407, 0.488, 0.424], 0.05, 0.25), HL([0.236, 0.546, 0.88, 0.598], 0.55, 0.35)])))
B.card("e_dna", 3200, 1100, 420, title="SEPT 2001 · DNA", lines=["Chapman: consistent", "Mills: match", "Christensen: match"], size=0.058)
B.string("e_gauze", "e_dna"); B.string("e_dna", "v3"); B.string("e_dna", "v5"); B.string("e_dna", "v19")
B.stamp("e_dna", "MATCH")
B.clue("DNA match")
add(vo("g65", "Sheriff Reichert remembered the moment Jensen showed him the results. The charts were all the same, he said.",
       B.shot([[2900, 900, 0.75], [3200, 1100, 1.3]]),
       Q("The charts were all the same.", "Sheriff Dave Reichert · The Seattle Times, Dec. 1, 2001"), tail=1.0))
add(vo("g66", "The saliva kept since 1987 had named the man they had questioned in 1983, and passed on a polygraph in 1984.",
       CLUES(["Pickup truck · 1983", "Kenworth ID · 1984", "Saliva sample · 1987", "DNA match · 2001"], 8, sub="Three victims · one profile"), tail=1.0))
add(vo("g67", "They moved carefully. On November sixteenth, 2001, Ridgway tried to pick up an undercover sheriff's officer posing as a prostitute on the Strip. He was arrested for that, booked, and released the same day.",
       SUM(12, [[1.6, 0.5, 0.79], [1.85, 0.5, 0.81]], hl=[HL([0.176, 0.755, 0.88, 0.841], 0.15, 0.45)]),
       P("grk_mug01a", [[1.0, 0.5, 0.4], [1.12, 0.5, 0.35]], fit="print", credit=KCSO + " · booking photo, November 16, 2001")))
add(vo("g68", "At the jail, he asked the officers not to contact his wife. Instead, he told them, you can contact the Green River Task Force. They know me real well.",
       DOC(["KING COUNTY JAIL · NOVEMBER 16, 2001", "as quoted by prosecutors"], ["\"You can contact the Green River Task Force...", "they know me real well.\""], hl=[dict(line=1, at=0.5, d=0.3)], kb=[[1.0, 0.5, 0.4], [1.25, 0.5, 0.4]], credit=SUMC),
       SUM(13, [[1.7, 0.5, 0.11], [1.95, 0.5, 0.12]], hl=[HL([0.355, 0.094, 0.705, 0.11], 0.1, 0.3), HL([0.118, 0.128, 0.157, 0.144], 0.45, 0.15)]), tail=1.2))
add(vo("g69", "Two weeks later, on November thirtieth, at about three in the afternoon, three detectives arrested him outside the Kenworth plant in Renton.",
       KC([[-122.25, 47.5, 4000], [-122.205, 47.494, 9000]], pins=[dict(ll=KW_REN, name="Kenworth plant", sub="Nov. 30, 2001 · about 3 p.m.", at=0.35, red=True), dict(ll=STRIP, name="the Strip", at=0.15, side="l")])))
B.remove("c_tf")
B.photo("culprit", "grk_mug01", 2000, 1290, 330, grade="none", cap="GARY L. RIDGWAY · 2001")
B.string("culprit", "e_dna"); B.string("culprit", "rw")
B.stamp("culprit", "CHARGED")
add(vo("g70", "That day, Sheriff Reichert told reporters: This has got to be one of the most exciting days of my entire career.",
       B.shot([[1900, 1100, 0.7], [2000, 1250, 1.15]]),
       Q("This has got to be one of the most exciting days of my entire career.", "Sheriff Dave Reichert · November 30, 2001")))
add(vo("g70b", "Two weeks later, Reichert assigned eleven investigators to work full time on the case against Ridgway, and to go back through every unsolved file.",
       B.shot([[2400, 1200, 0.7], [2800, 1000, 0.8]])))
add(vo("g71", "On December fifth, prosecutors charged him with four counts of aggravated first-degree murder. Marcia Chapman, Opal Mills, Cynthia Hinds, and Carol Christensen.",
       SUS("GARY LEON RIDGWAY", [("AGE", "52"), ("JOB", "Painter, Kenworth · 30 years"), ("DNA", "Chapman · Mills · Christensen"), ("CHARGED", "4 counts, Dec. 5, 2001")], img="grk_mug01", stamp="CHARGED", kicker="DEFENDANT · 2001")))
add(vo("g72", "But D.N.A. tied him to just three women. The task force believed there were dozens more. And for most of them, there was no D.N.A. at all.",
       B.shot([[1800, 320, 0.75], [1800, 1000, 0.55]]), tail=1.2))

# ================= CHAPTER 5 · THE PAINT =================
add(card("Chapter Five", "The Paint", id="ch5"))
add(vo("g73", "In April 2002, the King County prosecutor, Norm Maleng, gave notice he would seek the death penalty. The court set a deadline for any new charges: March twenty-eighth, 2003.",
       P("grk_court", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], credit="King County Courthouse · Joe Mabel, CC BY-SA 3.0", loc="King County Courthouse, Seattle"),
       SUM(13, [[1.55, 0.45, 0.55], [1.8, 0.45, 0.6]], hl=[HL([0.176, 0.476, 0.88, 0.493], 0.1, 0.3), HL([0.484, 0.685, 0.774, 0.702], 0.55, 0.3)])))
add(vo("g74", "Investigators sent hundreds of items from the old cases to labs around the country. Some went to a private lab in Illinois called Microtrace, and to a microscopist named Skip Palenik.",
       P("grk_micro", [[1.05, 0.5, 0.5], [1.25, 0.5, 0.5]], label=REP, credit="Polarized light micrograph · Juan Carlos Fonseca Mata, CC BY-SA 4.0")))
add(vo("g75", "Palenik went looking for the smallest things on the victims' clothing. Not hairs, not fibers. Particles far too small to see with the naked eye.",
       EV("grk_micro", "Trace particles", dict(item="CLOTHING DEBRIS", case="GREEN RIVER", date="2002–2003", desc="examined at Microtrace"), sub="Too small to see without a microscope", label=REP, credit="Juan Carlos Fonseca Mata, CC BY-SA 4.0")))
add(vo("g76", "On the jeans found with Wendy Coffield, the very first victim, he found tiny spheres of sprayed paint. More on the clothing of Debra Estes. And the same kind of spheres on clothing taken from Gary Ridgway in the nineteen eighties.",
       SUM(13, [[1.6, 0.5, 0.77], [1.85, 0.5, 0.79]], hl=[HL([0.445, 0.72, 0.88, 0.772], 0.1, 0.4), HL([0.118, 0.79, 0.532, 0.807], 0.6, 0.3)]),
       B.shot([[VX(0) + 300, VY(0) + 120, 0.9], [VX(8), VY(8), 1.3]], focus=["v0", "v8"])))
B.card("e_paint", 3330, 1470, 380, title="MARCH 2003 · PAINT", lines=["DuPont Imron spheres", "on Coffield + Estes", "= Kenworth paint shop"], size=0.06)
B.string("e_paint", "v0"); B.string("e_paint", "v8"); B.string("e_paint", "culprit")
B.stamp("e_paint", "MATCH")
B.clue("Imron paint")
add(vo("g77", "The paint was a specialized urethane made by DuPont, called Imron. It was used at the Kenworth plant where Ridgway worked. Palenik later said Kenworth was the only place in the Seattle area using it on a large scale in the early nineteen eighties.",
       B.shot([[3000, 1300, 0.8], [3330, 1470, 1.3]]),
       Q("...the only place in the Seattle area using this spray paint on a large scale in the early 1980s.", "Skip Palenik, Microtrace · to NBC News", size=54)))
add(vo("g78", "He also said something harder to hear. He believed the same test could have been done in the nineteen eighties. He had visited the state lab in 1985, he said, and was told he would be called if they had a suspect. The call never came.",
       P("grk_spray", [[1.2, 0.45, 0.45], [1.35, 0.45, 0.4]], grade="cool", label=REP, credit="Spray painting · NIOSH, CC BY 2.0"), tail=0.8))
B.stamp("v0", "CHARGED"); B.stamp("v2", "CHARGED"); B.stamp("v8", "CHARGED")
add(vo("g79", "On March twenty-seventh, 2003, one day before the deadline, prosecutors added three more counts. Wendy Coffield, Debra Bonner, and Debra Estes. Seven in all. A trial was set for July 2004.",
       SUM(14, [[1.6, 0.45, 0.3], [1.85, 0.45, 0.32]], hl=[HL([0.176, 0.268, 0.88, 0.354], 0.15, 0.45)]),
       B.shot([[1100, 300, 0.8], [1300, 280, 0.95]])))
add(vo("g80", "But forty-two Green River cases were still uncharged, with almost no physical evidence in any of them. Without a confession, prosecutors wrote, they would most likely never be solved.",
       SUM(14, [[1.6, 0.45, 0.71], [1.85, 0.45, 0.73]], hl=[HL([0.827, 0.685, 0.875, 0.702], 0.1, 0.15), HL([0.118, 0.72, 0.88, 0.772], 0.25, 0.45)])))
add(vo("g81", "Then Ridgway's lawyers made an offer. He would confess to every murder, and lead detectives to the women they had never found. In exchange, the state would not seek his death.",
       P("grk_court", [[1.25, 0.5, 0.45], [1.4, 0.5, 0.4]], grade="cool", credit="Joe Mabel, CC BY-SA 3.0"), tail=0.6))
add(vo("g82", "Norm Maleng had always said his office did not bargain with the death penalty. My immediate reaction was no, he later wrote. But he came to a different answer. The justice we could achieve, he wrote, was to uncover the truth.",
       T(["\"MY IMMEDIATE REACTION WAS NO.\""]),
       Q("The justice we could achieve was to uncover the truth.", "Norm Maleng, King County Prosecutor · The Seattle Times, Nov. 7, 2003")))
add(vo("g83", "Starting in June 2003, for five months, detectives questioned Ridgway. Reichert sat across the table from the man he had been chasing since the riverbank, twenty-one years before.",
       P("grk_mug01", [[1.25, 0.5, 0.35], [1.4, 0.5, 0.3]], fit="print", grade="bw", credit=KCSO),
       SUM(14, [[1.0, 0.5, 0.5], [1.15, 0.5, 0.45]])))
add(vo("g84", "He led them into the woods and ravines of King County, to places where he had left women twenty years before. Searchers found remains. In August, Pammy Avent. In September, near Snoqualmie, April Buttram.",
       KC([[-122.2, 47.4, 1700], [-122.1, 47.42, 2000]], pins=[dict(ll=AUBURN, name="Auburn", at=0.2), dict(ll=SNOQ, name="Snoqualmie", sub="April Buttram · 2003", at=0.45, red=True), dict(ll=RIVER, name="Green River", at=0.1, side="l")]),
       RIV("grk_river6", [[1.25, 0.5, 0.5], [1.4, 0.5, 0.5]], grade="night")))
add(vo("g84b", "He admitted he had moved some of the remains to confuse the task force, and had once driven bones to Oregon, to make it look like the killer had moved away.",
       T(["2003 CONFESSION", "REMAINS MOVED TO \"THROW OFF\" THE TASK FORCE"], left=True),
       KC([[-122.3, 47.2, 900], [-122.5, 46.6, 380]], pins=[dict(ll=SEATTLE, name="Seattle", at=0.1, side="l"), dict(ll=[-122.68, 45.52], name="Oregon", sub="bones left to mislead", at=0.45, red=True)])))
add(vo("g85", "And on October second, 2003, from a ravine outside Auburn, investigators identified the remains of Marie Malvar. Twenty years after her boyfriend followed a pickup truck to Ridgway's door.",
       B.shot([[VX(18), VY(18) + 300, 0.9], [VX(18), VY(18) + 10, 1.6]], focus=["v18", "e_truck", "rw"]), tail=1.2))
B.clue("Confession · remains found")
add(vo("g86", "On November fifth, 2003, Gary Ridgway stood in a King County courtroom and pleaded guilty to forty-eight counts of aggravated first-degree murder.",
       CLUES(["Pickup truck · 1983", "Kenworth ID · 1984", "Saliva sample · 1987", "DNA match · 2001", "Imron paint · 2003", "Confession · remains found"], 8, sub="48 counts · guilty"),
       S("counts of aggravated first-degree murder · guilty plea", big="48", srcl="King County Superior Court · Nov. 5, 2003", red=True)))
add(vo("g87", "On December eighteenth, Judge Richard Jones sentenced him to forty-eight life sentences, without the possibility of parole. Relatives of the women he killed stood up in court, one after another, and spoke to him.",
       P("grk_court49", [[1.2, 0.5, 0.5], [1.35, 0.5, 0.45]], grade="bw", credit="Seattle Municipal Archives, CC BY 2.0"),
       T(["DECEMBER 18, 2003", "48 LIFE SENTENCES · NO PAROLE"], left=True)))
add(vo("g88", "In December 2010, a skull was found. It was Rebecca Marrero, twenty, missing since 1982. Her family had waited twenty-eight years. Ridgway had confessed to killing her in 2003. In February 2011, he pleaded guilty to a forty-ninth count.",
       TL([["2001", "4 counts"], ["2003", "7 counts"], ["NOV 2003", "48 · guilty plea"], ["2011", "49 · Rebecca Marrero"]], credit="King County Superior Court")))
add(vo("g89", "In one interview, he claimed seventy-one. The court has convicted him of forty-nine.",
       B.shot([[1800, 1000, 0.53], [1800, 960, 0.56]]), tail=0.8))
B.strip("tl", 1800, 1840, 3300, marks=[["1982", "Five in the river"], ["1983", "The pickup"], ["1984", "Polygraph passed"], ["1987", "Saliva kept"], ["1991", "One detective"], ["2001", "DNA · arrest"], ["2003", "Paint · plea"], ["2011", "49th count"]], focus=1)
add(vo("g90", "Look at the whole wall, and the pieces were there almost from the start. A pickup truck in 1983. A Kenworth I.D. in 1984. A saliva sample in 1987. Spheres of paint on the clothing of the very first victim, in an evidence box since 1982.",
       B.shot([[1800, 1700, 0.75], [1800, 1000, 0.53]], gap=0.4)))
add(vo("g91", "What caught him wasn't one brilliant guess. It was a few people who refused to throw anything away, and who waited for the science to catch up.",
       P("grk_reichert", [[1.15, 0.5, 0.35], [1.3, 0.5, 0.33]], fit="print", grade="bw", credit=HOUSE_PH),
       SUM(9, [[1.5, 0.45, 0.15], [1.7, 0.45, 0.17]], hl=[HL([0.118, 0.094, 0.88, 0.214], 0.2, 0.5)])))
add(vo("g92", "Gary Ridgway remains in prison in Washington State. Some of the women on the task force list have still never been found.",
       P("grk_mug01", [[1.0, 0.5, 0.4], [1.08, 0.5, 0.38]], fit="print", grade="bw", credit=KCSO), tail=1.0))
add(vo("g93", "In Kent, the Green River still runs north through the valley toward Seattle, past the place where, in the summer of 1982, it all began.",
       RIV("grk_river1", [[1.0, 0.5, 0.5], [1.25, 0.5, 0.55]], grade="cool"), tail=3.0))
add(end(["THE GREEN RIVER KILLER", "Documents: King County Prosecutor's Summary of the Evidence, State v. Gary L. Ridgway (2003)",
         "Reporting: The Seattle Times, Time, The Spokesman-Review, NBC News, KUOW · Photographs: King County Sheriff's Office, FBI, U.S. House, Florida DOC (public domain), Wikimedia Commons contributors",
         "Maps: OpenStreetMap contributors (ODbL), Natural Earth · Music: Kevin MacLeod (incompetech.com), CC BY 3.0 · Sources for every fact are in the description"]))
add(brand())

MUSIC = [
    dict(at="open", until="g03", src="mu_drone_d", vol=0.45, fin=30),
    dict(at="g03", until="ccb", src="mu_gathering_darkness", vol=0.26, fin=20),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="g07", until="g14", src="mu_echoes_of_time", vol=0.24),
    dict(at="g14", until="ch2", src="mu_dark_walk", vol=0.24),
    dict(at="g22", until="g32", src="mu_interloper", vol=0.24),
    dict(at="g32", until="ch3", src="mu_long_note_two", vol=0.26),
    dict(at="g39", until="g47", src="mu_darkest_child", vol=0.24),
    dict(at="g47", until="ch4", src="mu_ossuary_air", vol=0.24),
    dict(at="g55", until="g63", src="mu_long_note_three", vol=0.24),
    dict(at="g63", until="g69", src="mu_phantom_from_space", vol=0.24),
    dict(at="g69", until="ch5", src="mu_ossuary_turn", vol=0.24),
    dict(at="g73", until="g81", src="mu_dark_fog", vol=0.22),
    dict(at="g81", until="g90", src="mu_long_note_four", vol=0.24),
    dict(at="g90", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="g05", src="subhum", vol=0.2), dict(at="g35", src="subhum", vol=0.22), dict(at="g07", src="night", vol=0.12), dict(at="g69", src="subhum", vol=0.22)]

save(dict(id="cb-greenriver", title="THE GREEN RIVER KILLER", seq=SEQ, music=MUSIC, sfx=SFX))
