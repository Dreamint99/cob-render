"""HOW THEY CAUGHT TED BUNDY — Cold Case Board, Case File 01. Writes src/usdoc/films/cb-bundy.json.
  python src/coldcase/films/cb-bundy.py && python scripts/coldcase_make.py cb-bundy --check
Facts: cb-bundy.facts.md · media licences: cb-bundy.sources.md
Board plan (3600x2000): incidents by state along the top (WA · UT · CO · FL), "Ted" witness notes + VW + tips on the left,
the suspect in the centre (only after the Utah arrest), evidence cards on the right, escapes centre-left, the
"days until caught" chart lower centre, the paper timeline along the bottom.
"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cb_lib import *

# ---------------- credits ----------------
FDOC = "Florida Department of Corrections · public domain"
VWC = "Bundy's 1968 VW Beetle, on museum display · DCTWINKIE5500, CC BY-SA 2.0"
VWC3 = "Bundy's VW Beetle, on museum display · greyloch, CC BY-SA 2.0"
LAKE1 = "Lake Sammamish State Park · Mggkitsap, CC BY 3.0"
LAKEA = "Lake Sammamish State Park · Spicypepper999, CC0"
LAKE2 = "Lake Sammamish State Park · Narasimhan Govindarajan, CC0"
PITK = "Pitkin County Courthouse, Aspen · Vidor, public domain"
PITK2 = "Pitkin County Courthouse · Daniel Case, CC BY-SA 3.0"
GLEN = "Glenwood Springs, Colorado · Margalob, CC BY-SA 4.0"
WILD = "Wildwood Inn walkway, Snowmass · Vidor, public domain"
SLCH = "565 First Avenue, Salt Lake City · Vidor, CC0"
DENT = "Dr. Richard Souviron at trial · Mark T. Foley / AP, public domain (per Commons)"
DUGHI = "Donn Dughi · State Archives of Florida, public domain"
PPD = "Pensacola Police Department · public domain"
FBIC = "FBI · public domain"
WEST = "Florida State University · Ernie Stephens, CC0"
LCITY = "Lake City, Florida · Quintin Soloviev, CC BY 4.0"
DADE = "Dade County Courthouse, Miami · Tamanoeconomico, CC BY-SA 4.0"
SENT = "Bench docket, State of Florida v. Bundy · dbking, CC BY 2.0"
CERT = "State of Florida · public domain"
PDC = "Public domain (per Wikimedia Commons)"
YB = "Woodrow Wilson High School yearbook · public domain"
PENS = "Pensacola, Florida · National Archives, public domain (archive aerial)"
TLH = "Tallahassee · Karl E. Holland, State Archives of Florida, public domain"

# ---------------- places (lon, lat) ----------------
SAMM, SEA = [-122.06, 47.56], [-122.33, 47.61]
SLC, GRANGER, MURRAY, BOUNT = [-111.89, 40.76], [-111.99, 40.69], [-111.89, 40.65], [-111.88, 40.89]
ASPEN, GLENW, SNOW, VAIL, DEN, GJ = [-106.82, 39.19], [-107.32, 39.55], [-106.95, 39.21], [-106.37, 39.64], [-104.99, 39.74], [-108.55, 39.06]
CHI, ANNA, ATL = [-87.63, 41.88], [-83.74, 42.28], [-84.39, 33.75]
TLH_, LAKEC, PNS, MIA, ORL, RAIF = [-84.28, 30.44], [-82.64, 30.19], [-87.22, 30.42], [-80.19, 25.76], [-81.38, 28.54], [-82.24, 29.98]
USA = [[-98, 38.5, 30], [-98, 38.5, 33]]
WEST4 = ["Washington", "Utah", "Colorado", "Florida"]

B = Board(of=8)
SEQ = []
def add(*b): SEQ.extend(b)

# ================= COLD OPEN =================
add(hold(3.4, T(["FEBRUARY 15, 1978 · 1:00 A.M.", "PENSACOLA, FLORIDA"]), id="open", chapter="Cold open"))
add(vo("o01", "One o'clock in the morning, near the Alabama state line. A Pensacola police officer named David Lee is on patrol, when he notices a Volkswagen Beetle. He calls in the plate. The car is stolen.",
       P("bundy_pensacola", [[1.05, 0.5, 0.55], [1.25, 0.55, 0.6]], grade="night", credit=PENS, loc="Pensacola, Florida"),
       P("bundy_vw2", [[1.1, 0.45, 0.55], [1.3, 0.42, 0.58]], grade="night", credit=VWC, label=REP)))
add(vo("o02", "Lee turns on his lights. The driver pulls over. Then he kicks the officer's legs out from under him, and runs. Lee fires warning shots, catches him, and the two men fight over the officer's gun at the side of the road.",
       P("bundy_vw3", [[1.2, 0.5, 0.6], [1.45, 0.5, 0.66]], grade="night", credit=VWC3, label=REP), tail=0.6))
add(vo("o03", "In the car, Lee finds the identity cards of three women students at Florida State University, and twenty-one stolen credit cards. The man refuses to give his name. According to Lee, at one point he said: I wish you had killed me.",
       EV("bundy_vw1", "Inside the stolen Volkswagen", dict(item="1 OF 3", case="PENSACOLA PD", date="02/15/1978", desc="3 FSU student IDs · 21 credit cards"), sub="What Officer David Lee found in the car", head="EXHIBIT · REPRESENTATIVE PHOTO"),
       Q("I wish you had killed me.", "The arrested man, as reported by Officer David Lee"), tail=1.0))
add(vo("o04", "Lee has no idea who he has caught. Five days earlier, the F.B.I. had put this man on its list of the Ten Most Wanted Fugitives in America.",
       P("bundy_fbi360", [[1.0, 0.5, 0.4], [1.12, 0.5, 0.36]], fit="print", credit=FBIC, stamp="FBI TEN MOST WANTED · #360")))
add(vo("o05", "His name was Theodore Robert Bundy. Detectives in three other states had been hunting him for years. He had been arrested before. He had been convicted before. And he had escaped from custody. Twice.",
       P("bundy_pensamug", [[1.0, 0.5, 0.4], [1.1, 0.5, 0.36]], fit="print", grade="bw", credit=PPD, lt=["Theodore Robert Bundy", "Booked in Pensacola, February 1978"]),
       M(USA, geo="usa", hl=WEST4, pins=[dict(ll=SAMM, name="Washington", at=0.1), dict(ll=SLC, name="Utah", at=0.25), dict(ll=ASPEN, name="Colorado", at=0.4), dict(ll=PNS, name="Florida", at=0.55, red=True)], sfx="whoosh")))
add(vo("o06", "So how does one of the most wanted men in the country slip through the hands of investigators in Washington, Utah and Colorado, and end up caught by one patrolman, on a plate check, in the Florida panhandle?",
       P("bundy_leoncourt", [[1.05, 0.5, 0.4], [1.2, 0.5, 0.35]], grade="bw", credit=PDC)))
add(vo("o07", "The answer begins four years earlier, on a crowded beach, with a stranger who told people his first name.",
       P("bundy_lake1", [[1.05, 0.5, 0.5], [1.18, 0.45, 0.5]], credit=LAKE1), tail=1.2))
add(opener("CASE FILE 01 · WASHINGTON · UTAH · COLORADO · FLORIDA · 1974–1978", "The name was in the file from the start"))
add(title("CAUGHT", "How they finally stopped Ted Bundy"))

# ================= CHAPTER 1 · A MAN NAMED TED =================
add(card("Chapter One", "A Man Named Ted", id="ch1"))
add(vo("a01", "In the first half of 1974, young women were disappearing from college towns in Washington and Oregon. One from her basement room. Others on their way across campus at night. Police had no body, no witness, and no name.",
       P("bundy_lake2", [[1.05, 0.5, 0.5], [1.2, 0.55, 0.5]], grade="cool", credit=LAKE2),
       M([[-121, 45.8, 150], [-121.6, 46.2, 190]], geo="usa", hl=["Washington", "Oregon"], pins=[dict(ll=SEA, name="Seattle", at=0.3), dict(ll=[-123.26, 44.56], name="Corvallis", at=0.5, side="l")], sfx="whoosh")))
add(vo("a02", "Then, on Sunday, July fourteenth, the case moved into broad daylight. Lake Sammamish State Park, east of Seattle. A hot summer afternoon. Thousands of people on the beach.",
       T(["SUNDAY, JULY 14, 1974", "LAKE SAMMAMISH STATE PARK"]),
       P("bundy_lakeaerial", [[1.05, 0.5, 0.5], [1.2, 0.45, 0.5]], credit=LAKEA, loc="Issaquah, Washington")))
B.card("c_wa", 470, 330, 560, title="WASHINGTON 1974", lines=["JANICE OTT, 23", "DENISE NASLUND, 19", "Lake Sammamish", "July 14, 1974"])
add(vo("a03", "Two young women vanished from that beach, hours apart. Janice Ott, who was twenty-three. And Denise Naslund, who was nineteen.",
       B.shot([[700, 500, 0.9], [560, 380, 1.25]]), tail=1.0))
B.polaroid("p_ted", 430, 900, 340, cap='"TED"')
B.note("n_wit", 820, 860, 290, lines=["ARM IN A SLING. SAILBOAT?"], size=0.13)
B.string("c_wa", "p_ted"); B.clue("The name: Ted")
add(vo("a04", "But this time, people had seen him. Witnesses described a good-looking young man in white tennis clothes, his left arm in a sling. He asked women to help him unload a sailboat from his car. He told them his name was Ted.",
       B.shot([[650, 700, 0.95], [560, 860, 1.2]])))
B.photo("p_vw", "bundy_vw1", 480, 1420, 470, cap="TAN VW BEETLE")
B.string("p_ted", "p_vw"); B.clue("Tan VW Beetle")
add(vo("a05", "Three women said no. One walked with him to the car, saw there was no sailboat, and left. The car, they said, was a Volkswagen Beetle. Tan, or bronze.",
       B.shot([[560, 1100, 1.0], [480, 1380, 1.35]]),
       P("bundy_vw2", [[1.05, 0.5, 0.55], [1.2, 0.5, 0.6]], credit=VWC, label="HIS VW · TODAY, ON MUSEUM DISPLAY")))
add(vo("a06", "Police published a sketch and the description in the newspapers and on television. In September, the remains of both women were found in the hills near Issaquah, a few miles from the lake.",
       P("bundy_lake1", [[1.15, 0.6, 0.5], [1.3, 0.65, 0.48]], grade="cool", credit=LAKE1),
       T(["SEPTEMBER 6, 1974", "REMAINS FOUND NEAR ISSAQUAH"]), tail=0.8))
add(vo("a06b", "The case landed with the King County police. One of the detectives on it was a young homicide investigator named Robert Keppel. He would spend the next fifteen years of his life on Ted Bundy, right up to the last night.",
       P("bundy_lake2", [[1.2, 0.4, 0.5], [1.35, 0.35, 0.5]], grade="cool", credit=LAKE2), tail=0.6))
add(vo("a07", "Now the King County detectives had a first name, a car and a face, and the public started calling. At the peak, up to two hundred tips came in a day. Among them, at least four people gave the same name.",
       S("tips a day, at the peak of the 1974 search", n=200, srcl="King County investigation, as reported"),
       None))
B.note("n_tips", 900, 1360, 300, lines=["4 TIPS: TED BUNDY"], size=0.14)
B.string("p_ted", "n_tips"); B.clue("Four tips named him")
add(vo("a08", "Ted Bundy. A twenty-seven-year-old with a psychology degree from the University of Washington. One call came from his girlfriend. One from a professor. One from a colleague at a state office. And one from a woman named Ann Rule, a former police officer who had worked beside him at a crisis hotline.",
       B.shot([[700, 1150, 0.9], [880, 1330, 1.35]]),
       P("bundy_yearbook", [[1.0, 0.5, 0.4], [1.1, 0.5, 0.38]], fit="print", grade="bw", credit=YB, lt=["Ted Bundy", "High school yearbook, Tacoma"])))
add(vo("a09", "The name went into the pile. A clean-cut law student, active in politics, with a girlfriend and a bright future. To the detectives sorting thousands of tips, he did not look like a killer.",
       P("bundy_headshot78", [[1.05, 0.5, 0.35], [1.15, 0.5, 0.32]], fit="contain", grade="bw", credit=PDC)))
add(vo("a09b", "And every tip was paper. A card, a name, a phone number, checked by hand. There was no shared computer linking police in different states. A name on a card in Seattle meant nothing in Salt Lake City, or in Colorado.",
       T(["KING COUNTY · 1974", "TIPS CHECKED BY HAND · NO SHARED DATABASE"], left=True, sfx="typewriter"),
       B.shot([[600, 1200, 1.1], [900, 1360, 1.5]], focus=["n_tips"])))
add(vo("a10", "His girlfriend called the police again in November. By then, Ted Bundy was no longer in Washington. In September he had moved more than eight hundred miles away, to start law school in Salt Lake City.",
       M([[-117, 44, 75], [-115, 43.5, 85]], geo="usa", hl=["Washington", "Utah"], pins=[dict(ll=SEA, name="Seattle", at=0.1), dict(ll=SLC, name="Salt Lake City", sub="September 1974", at=0.55, red=True)],
         routes=[dict(pts=[SEA, [-118.5, 45.7], [-113.5, 42.5], SLC], at=0.25, d=0.45, red=True)], sfx="whoosh"),
       P("bundy_slchouse", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.45]], credit=SLCH, loc="Salt Lake City · his rooming house")))
add(vo("a11", "The name that would end the case was already in a King County file. It would take a highway patrolman in another state to pull it back out.",
       B.shot([[1000, 900, 0.62], [880, 1300, 1.0]], focus=["n_tips", "p_ted"]), tail=1.2))

# ================= CHAPTER 2 · THE VOLKSWAGEN =================
add(card("Chapter Two", "The Volkswagen", id="ch2"))
add(vo("b01", "November eighth, 1974. A shopping mall in Murray, just south of Salt Lake City. A man in a sport coat walks up to an eighteen-year-old named Carol DaRonch. He says he is a police officer. Officer Roseland. Someone has tried to break into her car, he tells her, and she needs to come with him.",
       M([[-111.6, 39.6, 120], [-111.8, 40.2, 150]], geo="usa", hl=["Utah"], pins=[dict(ll=MURRAY, name="Murray", sub="Nov. 8, 1974 · Fashion Place Mall", at=0.25, red=True)], sfx="whoosh"),
       T(["FRIDAY, NOVEMBER 8, 1974", "\"OFFICER ROSELAND\""])))
add(vo("b02", "She gets into his car. It's a Volkswagen Beetle. He tries to handcuff her, but snaps both cuffs onto the same wrist. She gets the door open and gets away.",
       P("bundy_vw3", [[1.05, 0.5, 0.5], [1.25, 0.5, 0.42]], grade="cool", credit=VWC3, label="HIS VW · TODAY, ON MUSEUM DISPLAY"), tail=0.6))
B.card("c_ut", 1170, 330, 560, title="UTAH 1974", lines=["CAROL DaRONCH, 18", "  escaped, Nov. 8", "DEBRA KENT, 17", "  Bountiful, Nov. 8"])
B.string("c_ut", "p_vw")
add(vo("b03", "That same evening, about twenty miles north, a seventeen-year-old named Debra Kent left a school play in Bountiful to pick up her brother. She was never seen again.",
       B.shot([[900, 500, 0.85], [1170, 360, 1.25]]), tail=0.8))
add(vo("b03b", "Outside the school auditorium, investigators later found a small key. It unlocked the handcuffs that had been taken off Carol DaRonch's wrist. The two cases were linked. But to what, or to whom, nobody yet knew.",
       T(["VIEWMONT HIGH SCHOOL · BOUNTIFUL", "A HANDCUFF KEY IN THE LOT"], sfx="tick"),
       B.shot([[1170, 330, 1.2], [1170, 330, 1.45]], focus=["c_ut"]), tail=0.6))
B.card("c_co", 1880, 330, 560, title="COLORADO 1975", lines=["CARYN CAMPBELL, 23", "Wildwood Inn,", "Snowmass", "Jan. 12, 1975"])
add(vo("b04", "In January, it happened in Colorado. Caryn Campbell, a twenty-three-year-old nurse, walked down a hallway of the Wildwood Inn at Snowmass, near Aspen, and did not come back.",
       P("bundy_wildwood", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.55]], grade="cool", credit=WILD, loc="Wildwood Inn · Snowmass Village, Colorado"),
       B.shot([[1500, 450, 0.85], [1880, 360, 1.25]])))
add(vo("b05", "Three states now. Separate police forces, separate files. Nobody was looking at all of it together. And then, at three o'clock in the morning on August sixteenth, 1975, a highway patrol sergeant was sitting in his car outside his own house, in a Salt Lake suburb.",
       B.shot([[1200, 500, 0.62], [1200, 520, 0.68]], focus=["c_wa", "c_ut", "c_co"]),
       T(["SATURDAY, AUGUST 16, 1975 · 3:00 A.M.", "GRANGER, UTAH"]), tail=0.6))
add(vo("b06", "His name was Bob Hayward, of the Utah Highway Patrol. He was finishing his shift log when a tan Volkswagen drove past. Minutes later, a radio call sent him out. Leaving the neighborhood, he took a wrong turn, and found the same Volkswagen parked in front of a neighbor's house. He knew the parents were away, and their teenage daughters were home alone.",
       M([[-111.5, 39.7, 120], [-111.8, 40.2, 150]], geo="usa", hl=["Utah"], pins=[dict(ll=GRANGER, name="Granger", sub="Aug. 16, 1975 · 3 a.m.", at=0.3, red=True)], sfx="whoosh"),
       P("bundy_vw1", [[1.1, 0.5, 0.55], [1.3, 0.45, 0.6]], grade="night", credit=VWC, label="HIS VW · TODAY, ON MUSEUM DISPLAY")))
add(vo("b07", "When his headlights hit it, the Beetle took off. Hayward followed it to an abandoned gas station, his gun drawn. The driver put his hands up and said he was lost. He'd been at the drive-in, he said, watching a movie. Hayward knew that movie wasn't playing there. And he noticed that the front passenger seat had been taken out, and was lying in the back.",
       P("bundy_vw2", [[1.3, 0.55, 0.55], [1.55, 0.6, 0.55]], grade="night", credit=VWC, label="HIS VW · TODAY, ON MUSEUM DISPLAY")))
add(vo("b08", "So he looked inside. A ski mask. A second mask, made from pantyhose. A crowbar. Handcuffs. Trash bags. A coil of rope. An ice pick.",
       EV("bundy_vw3", "The bag in the Volkswagen", dict(item="UHP-75", case="GRANGER, UTAH", date="08/16/1975", desc="masks · crowbar · handcuffs · rope"), sub="Found by Sgt. Bob Hayward, Utah Highway Patrol. Pictured: Bundy's own 1968 Beetle, now on museum display", head="EXHIBIT"),
       T(["SKI MASK · PANTYHOSE MASK", "CROWBAR · HANDCUFFS", "TRASH BAGS · ROPE · ICE PICK"], left=True, sfx="tick"), tail=0.6))
add(vo("b09", "The ski mask, the driver said, was for skiing. The handcuffs he had found in a dumpster. Hayward arrested him for evading an officer, and for possession of burglary tools.",
       P("bundy_arrest78", [[1.0, 0.5, 0.3], [1.1, 0.5, 0.25]], fit="print", grade="bw", credit=PDC)))
add(vo("b09b", "Years later, Hayward still thought about that wrong turn. Without that stop, he said, he didn't know how many more Bundy would have killed. I often wonder back, he said, if the Lord sent me in that direction.",
       Q("I often wonder back if the Lord sent me in that direction.", "Sgt. Bob Hayward, Utah Highway Patrol · Deseret News, 2000"), tail=1.0))
B.card("ev_kit", 2640, 840, 560, title="VW · AUG. 16, 1975", lines=["ski mask, crowbar", "handcuffs, rope", "pantyhose mask", "ice pick, bags"])
B.polaroid("p_bundy", 1800, 1000, 420, img="bundy_fbi360", cap="THEODORE R. BUNDY")
B.string("p_bundy", "ev_kit"); B.string("p_bundy", "p_vw"); B.clue("The kit in the car")
add(vo("b10", "The driver's name was Theodore Robert Bundy. Hayward's brother Pete ran the detectives at the Salt Lake County Sheriff's office. And one of those detectives, Jerry Thompson, recognized the name.",
       B.shot([[2300, 900, 0.75], [1800, 960, 1.15]]),
       None))
add(vo("b11", "It was on a report from Seattle, the tip from Bundy's girlfriend. And the man in the Volkswagen looked a lot like the Officer Roseland who had tried to handcuff Carol DaRonch.",
       B.shot([[1300, 900, 0.65], [1300, 800, 0.72]], focus=["p_bundy", "c_ut", "n_tips", "p_ted", "p_vw"])))
add(vo("b12", "Thompson searched his apartment. He found a guide to Colorado ski resorts, with a check mark next to the Wildwood Inn, where Caryn Campbell had disappeared. And a brochure for the play at the school in Bountiful.",
       P("bundy_slchouse", [[1.2, 0.5, 0.55], [1.38, 0.5, 0.6]], credit=SLCH),
       T(["SEARCH · HIS APARTMENT", "SKI GUIDE · CHECK MARK BY THE WILDWOOD INN", "BROCHURE · VIEWMONT HIGH SCHOOL PLAY"], left=True, sfx="tick")))
add(vo("b12b", "Salt Lake City police put Bundy under twenty-four-hour surveillance. Thompson flew to Seattle with two other detectives to interview Bundy's girlfriend. And in September, Bundy sold his Volkswagen to a teenager in Midvale.",
       M([[-117, 44, 75], [-115.5, 44, 80]], geo="usa", hl=["Washington", "Utah"], pins=[dict(ll=SLC, name="Salt Lake City", at=0.1, red=True), dict(ll=SEA, name="Seattle", sub="interview, 1975", at=0.45)],
         routes=[dict(pts=[SLC, [-115.5, 44.5], SEA], at=0.2, d=0.45)], sfx="whoosh"),
       P("bundy_vw3", [[1.15, 0.5, 0.45], [1.3, 0.5, 0.4]], credit=VWC3, label="HIS VW · TODAY, ON MUSEUM DISPLAY")))
B.card("ev_line", 3290, 840, 500, title="LINEUP · OCT. 2, '75", lines=["Carol DaRonch", "picks out", "'Officer Roseland'"])
B.string("ev_line", "p_bundy"); B.string("ev_line", "c_ut"); B.stamp("ev_line", "MATCH"); B.clue("DaRonch picks him out")
add(vo("b13", "On October second, 1975, Carol DaRonch looked at a police lineup. She picked out Ted Bundy as the man who had called himself Officer Roseland.",
       B.shot([[2900, 900, 0.85], [3200, 860, 1.25]])))
add(vo("b14", "For the first time, someone could place him in a car with one of his victims. He was charged with kidnapping. He posted bail, and walked out.",
       B.shot([[1800, 900, 0.62], [1800, 1000, 0.95]]), tail=1.2))

# ================= CHAPTER 3 · THE WALL =================
add(card("Chapter Three", "The Wall", id="ch3"))
add(vo("c01", "In November 1975, the detectives finally sat down together. Jerry Thompson from Utah, Robert Keppel from King County, and Michael Fisher from Colorado gathered in Aspen with about thirty detectives and prosecutors from five states.",
       P("bundy_pitkin2", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], credit=PITK2, loc="Aspen, Colorado"),
       M([[-110, 42, 60], [-108, 41.5, 68]], geo="usa", hl=["Washington", "Utah", "Colorado", "Oregon", "Idaho"], pins=[dict(ll=ASPEN, name="Aspen", sub="November 1975", at=0.3, red=True), dict(ll=SEA, name="King County", at=0.1), dict(ll=SLC, name="Salt Lake", at=0.2)], sfx="whoosh")))
add(vo("c02", "For the first time, the files were in one room. Everyone had a piece. Nobody had enough on their own.",
       B.shot([[1800, 1000, 0.53], [1800, 1000, 0.56]]), tail=0.6))
B.card("ev_gas", 2640, 1250, 560, title="GAS RECEIPTS", lines=["Colorado, 1975", "Grand Junction:", "same day a woman", "went missing"])
B.string("ev_gas", "p_bundy"); B.string("ev_gas", "c_co"); B.clue("Receipts in Colorado")
add(vo("c03", "Bundy's own gas receipts put him in Colorado in 1975. One placed him in Grand Junction on the very day a young woman disappeared from that town.",
       M([[-106.0, 39.0, 150], [-106.8, 39.1, 185]], geo="usa", hl=["Colorado"], pins=[dict(ll=GJ, name="Grand Junction", at=0.3, red=True, side="l"), dict(ll=ASPEN, name="Aspen", at=0.6)], sfx="whoosh"),
       B.shot([[2400, 1150, 0.85], [2700, 1250, 1.3]])))
add(vo("c04", "Robert Keppel, back in Seattle, tried something new. He fed the names from the investigation's lists into a county payroll computer. Thousands of names, checked against each other.",
       T(["KING COUNTY · 1975", "LISTS CROSS-CHECKED BY COMPUTER"], left=True, sfx="tick"),
       B.shot([[700, 1300, 0.9], [900, 1360, 1.3]], focus=["n_tips", "p_bundy"])))
add(vo("c05", "Of all those thousands, just twenty-six names turned up on four lists or more. Ted Bundy was one of the twenty-six.",
       S("names that appeared on four of Keppel's lists — Bundy's was one", n=26, srcl="King County investigation"), tail=0.8))
B.card("ev_hair", 3290, 1250, 500, title="FBI LAB · HAIRS", lines=["from the VW:", "Caryn Campbell", "Melissa Smith", "Carol DaRonch"])
B.string("ev_hair", "p_bundy"); B.stamp("ev_hair", "MATCH"); B.clue("Hairs in the VW")
add(vo("c06", "Utah police impounded the Volkswagen right away, and F.B.I. technicians took it apart. In it, the F.B.I. laboratory found hairs consistent with three young women. Caryn Campbell. Melissa Smith, a seventeen-year-old who had vanished in Utah in October 1974. And Carol DaRonch.",
       P("bundy_vw1", [[1.05, 0.5, 0.5], [1.25, 0.6, 0.55]], credit=VWC),
       B.shot([[3000, 1100, 0.85], [3260, 1250, 1.3]])))
add(vo("c07", "An F.B.I. specialist later described it as a coincidence of mind-boggling rarity.",
       Q("...a coincidence of mind-boggling rarity.", "FBI hair and fiber specialist Robert Neill, as quoted"), tail=1.0))
add(vo("c07b", "Hair comparison under a microscope is not a fingerprint. It can say consistent with, not certain. But three women, one Volkswagen, and a man who had been in Utah and Colorado at the right times. The detectives were sure they had the right man.",
       B.shot([[3260, 1250, 1.2], [2400, 1100, 0.7]], focus=["ev_hair", "ev_gas", "ev_kit", "p_bundy"])))
B.stamp("p_bundy", "PRIME SUSPECT")
add(vo("c08", "On the wall, all the strings now ran to one man. But a pattern isn't proof of murder. What the detectives could prove, in court, was the kidnapping in Murray.",
       B.shot([[1800, 1000, 0.55], [1800, 1000, 1.0]])))
add(vo("c09", "In February 1976, Bundy was tried before a judge in Salt Lake City, without a jury. He was found guilty of kidnapping Carol DaRonch, and in June he was sentenced to one to fifteen years in the Utah State Prison.",
       T(["FEBRUARY 1976 · SALT LAKE CITY", "GUILTY · KIDNAPPING", "JUNE 1976 · 1 TO 15 YEARS"], left=True),
       P("bundy_court", [[1.05, 0.5, 0.4], [1.15, 0.45, 0.35]], grade="bw", credit=DUGHI, label="LATER PHOTO · FLORIDA, 1979")))
add(vo("c09b", "It was the first conviction. It proved he had tried to abduct one young woman. It proved nothing about Janice Ott, or Denise Naslund, or Caryn Campbell. For that, investigators needed a murder trial, and the best case was in Colorado.",
       B.shot([[1200, 450, 0.75], [1880, 380, 1.2]], focus=["c_wa", "c_co", "p_bundy"]), tail=0.6))
add(vo("c10", "That October, Colorado charged him with the murder of Caryn Campbell. In January 1977 he was driven to Aspen to stand trial. It was the strongest case anyone had against him.",
       M([[-109, 40, 130], [-108, 39.6, 170]], geo="usa", hl=["Colorado", "Utah"], pins=[dict(ll=SLC, name="Utah State Prison", at=0.15), dict(ll=ASPEN, name="Aspen", sub="January 1977", at=0.5, red=True)],
         routes=[dict(pts=[SLC, [-109.5, 39.6], ASPEN], at=0.2, d=0.5, red=True)], sfx="whoosh")))
add(vo("c11", "And he had decided to be his own lawyer. That meant fewer chains. It meant books. And it meant a room called the law library.",
       P("bundy_pitkin", [[1.05, 0.5, 0.5], [1.25, 0.5, 0.4]], credit=PITK), tail=1.2))

# ================= CHAPTER 4 · OUT THE WINDOW =================
add(card("Chapter Four", "Out the Window", id="ch4"))
add(vo("d01", "June seventh, 1977. The Pitkin County Courthouse in Aspen. During a break in a preliminary hearing, Bundy was allowed into the law library on the second floor. Out of his guards' sight, behind a bookcase, he opened a window, and jumped.",
       T(["TUESDAY, JUNE 7, 1977", "PITKIN COUNTY COURTHOUSE · ASPEN"]),
       P("bundy_pitkin", [[1.1, 0.5, 0.4], [1.5, 0.48, 0.32]], credit=PITK, loc="Pitkin County Courthouse · Aspen")))
B.photo("p_pitk", "bundy_pitkin", 1200, 920, 440, cap="JUNE 7, 1977: WINDOW")
B.stamp("p_bundy", "ESCAPED")
B.string("p_pitk", "c_co")
add(vo("d02", "He hurt his ankle in the fall, got up, and walked away into the town. By the time anyone noticed, he was gone.",
       B.shot([[1500, 700, 0.85], [1250, 900, 1.25]]), tail=0.6))
add(vo("d02b", "Now it was a manhunt. Roadblocks went up on the roads out of Aspen. Searchers went into the mountains. And for the first time, the F.B.I. had its own reason to look for Ted Bundy: a fugitive, running from a murder charge.",
       P("bundy_pitkin", [[1.3, 0.3, 0.55], [1.45, 0.3, 0.6]], grade="cool", credit=PITK),
       T(["JUNE 1977", "FBI FUGITIVE INVESTIGATION OPENS"], sfx="tick")))
add(vo("d03", "He climbed up onto Aspen Mountain, broke into a hunting cabin, and took food, clothes and a rifle. Then he got lost. For days he wandered in the mountains while roadblocks went up around the town.",
       P("bundy_glenwood", [[1.05, 0.5, 0.5], [1.18, 0.4, 0.45]], grade="cool", credit="Colorado mountains · Margalob, CC BY-SA 4.0", label=REP)))
add(vo("d04", "Six days after the escape, he stole a car. Two Aspen police officers saw it weaving across the lanes, and pulled it over. Bundy was back in custody. In the car were maps of the area, the same ones prosecutors had been using in his case.",
       P("bundy_pitkin2", [[1.15, 0.5, 0.45], [1.3, 0.5, 0.4]], grade="night", credit=PITK2), tail=0.6))
add(vo("d05", "He was moved to the county jail in Glenwood Springs, about forty miles away. And he started again, more carefully this time.",
       M([[-106.2, 39.1, 170], [-106.6, 39.2, 230]], geo="usa", hl=["Colorado"], pins=[dict(ll=ASPEN, name="Aspen", at=0.1), dict(ll=GLENW, name="Glenwood Springs", sub="Garfield County jail", at=0.4, red=True, side="l")],
         routes=[dict(pts=[ASPEN, [-107.05, 39.4], GLENW], at=0.2, d=0.4)], sfx="whoosh"),
       P("bundy_glenwood", [[1.05, 0.5, 0.6], [1.2, 0.5, 0.65]], credit=GLEN, loc="Glenwood Springs, Colorado")))
add(vo("d06", "From other inmates he got a floor plan of the jail, and a hacksaw blade. He lost about thirty-five pounds. And he cut a hole in the ceiling of his cell, about one foot square, just big enough for his body.",
       S("pounds he lost to fit through the hole", n=35, srcl="as reported"),
       T(["HOLE IN THE CEILING", "ABOUT 12 × 12 INCHES"], sfx="tick")))
B.note("n_ceil", 1200, 1420, 300, lines=["DEC. 30, 1977: THE CEILING"], size=0.12)
B.string("n_ceil", "p_pitk")
add(vo("d07", "On the night of December thirtieth, 1977, he piled books under his blanket to look like a sleeping body, climbed into the crawl space, and dropped down into the apartment of the chief jailer. He changed into street clothes, and walked out the front door.",
       T(["FRIDAY, DECEMBER 30, 1977", "GLENWOOD SPRINGS, COLORADO"]),
       B.shot([[1300, 1150, 0.9], [1200, 1400, 1.35]])))
add(vo("d08", "The jail did not discover he was missing until noon the next day. More than seventeen hours. By then Ted Bundy was in Chicago.",
       S("hours before the jail noticed", big="17+", srcl="as reported"), tail=1.0))
add(vo("d08b", "Seventeen hours. In 1977 that was more than enough. There was no camera at the airport checking faces, no alert flashing at every police station. To anyone at the Denver airport, he was one more traveler on New Year's Eve.",
       P("bundy_glenwood", [[1.3, 0.6, 0.6], [1.45, 0.6, 0.65]], grade="night", credit=GLEN), tail=0.6))
add(vo("d09", "He had stolen a car, which broke down on the interstate. A driver gave him a ride to Vail. He took a bus to Denver, and a morning flight to Chicago. Then a train to Ann Arbor, Michigan. Then a stolen car to Atlanta. Then a bus.",
       M([[-96, 37, 34], [-92, 36, 38]], geo="usa", pins=[dict(ll=GLENW, name="Glenwood Springs", sub="Dec. 30", at=0.02, red=True, side="l"), dict(ll=DEN, name="Denver", at=0.15), dict(ll=CHI, name="Chicago", sub="Dec. 31", at=0.35, side="l"), dict(ll=ANNA, name="Ann Arbor", sub="Jan. 2", at=0.5), dict(ll=ATL, name="Atlanta", at=0.65), dict(ll=TLH_, name="Tallahassee", sub="Jan. 8, 1978", at=0.85, red=True, side="l")],
         routes=[dict(pts=[GLENW, VAIL, DEN], at=0.05, d=0.1), dict(pts=[DEN, CHI], at=0.17, d=0.18), dict(pts=[CHI, ANNA], at=0.37, d=0.1), dict(pts=[ANNA, ATL], at=0.5, d=0.15), dict(pts=[ATL, TLH_], at=0.68, d=0.15, red=True)], sfx="whoosh", w=1.4)))
add(vo("d10", "On January eighth, 1978, he got off in Tallahassee, Florida, a city where no one knew his face. He rented a room near the campus of Florida State University, under a false name. Chris Hagen.",
       P("bundy_westcott", [[1.05, 0.5, 0.55], [1.2, 0.5, 0.5]], credit=WEST, loc="Florida State University · Tallahassee"),
       T(["JANUARY 8, 1978", "\"CHRIS HAGEN\""])))
add(vo("d10b", "He lived on stolen credit cards, and drove stolen cars. He was thirty-one, living among college students, under a name that wasn't his. Nobody in Florida was looking for Ted Bundy. Not yet.",
       P("bundy_tlhaerial", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="night", credit=TLH, label="ARCHIVE AERIAL · TALLAHASSEE"), tail=0.6))
B.chart("ch_days", 2000, 1530, 660, title="DAYS UNTIL CAUGHT", bars=[["Utah, 1975", 398], ["Aspen escape", 6], ["Glenwood escape", 47, True]], unit=" d")
add(vo("d11", "After Lake Sammamish, it had taken more than a year, and a sleepless patrolman, to stop him the first time. After Aspen, six days. Now he was on the other side of the country, and the trail was cold.",
       B.shot([[1800, 1300, 0.85], [2000, 1500, 1.25]]), tail=1.2))

# ================= CHAPTER 5 · PENSACOLA =================
add(card("Chapter Five", "Pensacola", id="ch5"))
add(vo("e01", "A week after he arrived, at about a quarter to three in the morning on January fifteenth, a man entered the Chi Omega sorority house on the Florida State campus.",
       T(["SUNDAY, JANUARY 15, 1978 · 2:45 A.M.", "CHI OMEGA HOUSE · TALLAHASSEE"]),
       P("bundy_westcott", [[1.25, 0.4, 0.5], [1.4, 0.4, 0.45]], grade="night", credit=WEST, loc="Florida State University campus")))
B.card("c_fl", 2700, 330, 580, title="FLORIDA 1978", lines=["MARGARET BOWMAN, 21", "LISA LEVY, 20", "KIMBERLY LEACH, 12", "Jan.-Feb. 1978"])
B.string("c_fl", "p_bundy")
add(vo("e02", "Two students, Margaret Bowman and Lisa Levy, were killed. Two other women were badly hurt and survived. That same night, eight blocks away, another student was attacked in her apartment. She survived too. A sorority member had seen a man leaving the house.",
       B.shot([[2400, 500, 0.85], [2700, 360, 1.25]]), tail=1.0))
add(vo("e03", "Three and a half weeks later, on February ninth, a twelve-year-old girl named Kimberly Leach was led away from her junior high school in Lake City, a hundred miles east. Her remains were found about seven weeks later.",
       M([[-83.8, 28.6, 170], [-83.6, 29.4, 220]], geo="usa", hl=["Florida"], pins=[dict(ll=TLH_, name="Tallahassee", at=0.1), dict(ll=LAKEC, name="Lake City", sub="Feb. 9, 1978", at=0.45, red=True)], sfx="whoosh"),
       P("bundy_lakecity", [[1.05, 0.5, 0.5], [1.15, 0.5, 0.45]], grade="cool", credit=LCITY, loc="Lake City, Florida"), tail=0.8))
add(vo("e04", "On February tenth, the F.B.I. added Theodore Robert Bundy to its Ten Most Wanted list. Number three hundred and sixty. Two days later, he stole another car, and drove west, out of Tallahassee.",
       P("bundy_fbi360", [[1.05, 0.5, 0.4], [1.15, 0.5, 0.35]], fit="print", grade="bw", credit=FBIC),
       T(["FEBRUARY 10, 1978", "FBI TEN MOST WANTED · #360"], sfx="tick")))
add(vo("e05", "Which brings us back to one in the morning on February fifteenth, outside Pensacola, and Officer David Lee, and a Volkswagen that didn't belong to the man driving it.",
       M([[-84.5, 29.6, 170], [-86.0, 30.3, 240]], geo="usa", hl=["Florida", "Alabama"], pins=[dict(ll=TLH_, name="Tallahassee", at=0.1), dict(ll=PNS, name="Pensacola", sub="Feb. 15, 1978 · 1 a.m.", at=0.45, red=True)],
         routes=[dict(pts=[TLH_, [-85.6, 30.6], PNS], at=0.15, d=0.4, red=True)], sfx="whoosh"),
       P("bundy_vw2", [[1.25, 0.4, 0.55], [1.45, 0.38, 0.58]], grade="night", credit=VWC, label=REP)))
add(vo("e06", "Lee didn't stop him because of a profile, or a sketch, or a tip. He stopped him because the plate came back stolen. Even after the fight on the roadside, the prisoner wouldn't give his real name.",
       P("bundy_pensamug", [[1.05, 0.5, 0.4], [1.12, 0.5, 0.38]], fit="print", grade="bw", credit=PPD)))
B.polaroid("p_pens", 3320, 360, 300, img="bundy_pensamug", cap="PENSACOLA, FEB. 15")
B.string("p_pens", "c_fl"); B.unstamp("p_bundy"); B.stamp("p_bundy", "CAUGHT")
add(vo("e07", "When they found out who he was, the case went national. The man who had escaped twice in Colorado was in a cell in Florida. This time, the detectives in Tallahassee needed proof.",
       B.shot([[3000, 600, 0.9], [1800, 1000, 0.62]])))
add(vo("e08", "They had the eyewitness from the sorority house. And they had something the killer had left behind on Lisa Levy. A bite mark.",
       P("bundy_dental", [[1.0, 0.5, 0.4], [1.12, 0.5, 0.35]], fit="print", grade="bw", credit=DENT), tail=0.6))
B.card("ev_bite", 3290, 1640, 500, title="BITE MARK", lines=["Chi Omega, Jan. 15", "matched to casts", "of Bundy's teeth"])
B.string("ev_bite", "p_bundy"); B.string("ev_bite", "c_fl"); B.stamp("ev_bite", "MATCH"); B.clue("The bite mark")
add(vo("e09", "Investigators took casts of Bundy's teeth. Two forensic dentists, Richard Souviron and Lowell Levine, compared them with photographs of the wound. Their conclusion was a match.",
       B.shot([[3000, 1400, 0.85], [3260, 1640, 1.3]]),
       CLUES(["The name: Ted", "Tan VW Beetle", "Four tips named him", "The kit in the car", "DaRonch picks him out", "Receipts in Colorado", "Hairs in the VW", "The bite mark"], 8, sub="The evidence that closed the case")))
add(vo("e09b", "Before the trial, Bundy was given a chance to plead guilty, a deal that would have spared him the death penalty. He turned it down. He wanted the trial. And he would get one the whole country could watch.",
       P("bundy_leoncourt", [[1.15, 0.5, 0.35], [1.3, 0.5, 0.3]], grade="bw", credit=PDC, loc="Leaving court · Leon County, Florida"), tail=0.8))
add(vo("e10", "The trial opened in Miami in June 1979. It was the first criminal trial in America to be televised across the country. On July twenty-fourth, the jury deliberated for less than seven hours.",
       P("bundy_dade", [[1.05, 0.5, 0.4], [1.2, 0.5, 0.35]], credit=DADE, loc="Miami, Florida"),
       P("bundy_court", [[1.05, 0.5, 0.45], [1.2, 0.48, 0.4]], grade="bw", credit=DUGHI)))
add(vo("e11", "Guilty of the murders of Margaret Bowman and Lisa Levy, and of attempted murder. Judge Edward Cowart sentenced him to death. Then, in remarks that were widely reported, he told him to take care of himself.",
       P("bundy_sentdoc", [[1.3, 0.5, 0.25], [1.5, 0.5, 0.3]], credit=SENT),
       Q("Take care of yourself, young man.", "Judge Edward Cowart, July 1979 · as widely reported"), tail=0.8))
add(vo("e12", "Bite-mark evidence like this is now heavily disputed by forensic scientists. But it was not the only evidence. In 1980, a second jury in Orlando convicted him of the murder of Kimberly Leach, on fibers from a stolen van that matched his jacket, and an eyewitness at the school.",
       T(["ORLANDO · FEBRUARY 1980", "GUILTY · KIMBERLY LEACH", "THIRD DEATH SENTENCE"], left=True),
       P("bundy_mug80", [[1.0, 0.5, 0.35], [1.1, 0.5, 0.32]], fit="print", grade="bw", credit=FDOC)))
add(vo("e12b", "On death row, Bundy kept talking to the detectives. In 1984 he wrote to the task force hunting a new serial killer in Washington, the Green River killer, offering his help. Robert Keppel went to Florida to interview him. He later wrote a book about those conversations.",
       P("bundy_doc80color", [[1.0, 0.5, 0.35], [1.08, 0.5, 0.32]], fit="print", credit=FDOC),
       T(["1984 · FLORIDA STATE PRISON", "KEPPEL INTERVIEWS BUNDY"], left=True)))
add(vo("e13", "Then came nearly nine years of appeals, and stays of execution. And at the end, the confessions. In his last days, he talked to Robert Keppel, the detective from King County, and to an F.B.I. agent named Bill Hagmaier. He confessed to thirty murders. The true number is unknown.",
       P("bundy_mug88", [[1.0, 0.5, 0.35], [1.1, 0.5, 0.3]], fit="print", grade="bw", credit=FDOC),
       S("murders he confessed to before his execution · the true number is unknown", n=30, srcl="as reported, January 1989")))
add(vo("e14", "Ted Bundy was executed at Florida State Prison on January twenty-fourth, 1989. He died a few minutes after seven in the morning. He was forty-two.",
       P("bundy_deathcert", [[1.1, 0.5, 0.5], [1.3, 0.35, 0.4]], credit=CERT), tail=1.0))
add(vo("e14b", "Behind every card on this wall is a young woman, or a girl, whose family waited years for answers. For some of them, the answer never came. Bundy took the rest of what he knew with him.",
       B.shot([[1800, 330, 0.75], [1800, 330, 0.85]], focus=["c_wa", "c_ut", "c_co", "c_fl"]), tail=1.5))
B.strip("tl", 1800, 1880, 3200, marks=[["JUL 1974", "Sammamish"], ["NOV 1974", "DaRonch"], ["AUG 1975", "Hayward"], ["JUN 1977", "Window"], ["DEC 1977", "Ceiling"], ["JAN 1978", "Chi Omega"], ["FEB 1978", "Pensacola"]], focus=6)
add(vo("e15", "On the wall, it looks inevitable. A name in the first pile of tips. A Volkswagen described on a beach. Strings running from four states into one man.",
       B.shot([[1800, 1400, 0.75], [1800, 1000, 0.53]])))
add(vo("e15b", "In 1974, the name Ted Bundy was a card in a box in Seattle. The detectives in Utah had their own box, and so did Colorado. It took a patrolman's hunch, a lineup, a computer cross-check and a meeting in Aspen to put the boxes together.",
       P("bundy_lake1", [[1.0, 0.5, 0.5], [1.12, 0.5, 0.5]], grade="cool", credit=LAKE1)))
add(vo("e16", "It wasn't. The name sat in a file for a year. Two jails couldn't hold him. What stopped Ted Bundy, both times, wasn't the wall. It was a patrolman, at night, who thought a Volkswagen didn't look right.",
       P("bundy_vw1", [[1.0, 0.5, 0.5], [1.3, 0.5, 0.55]], grade="night", credit=VWC), tail=2.5))
add(end(["CAUGHT · CASE FILE 01", "Sources: court and police records as reported; FBI Ten Most Wanted #360; Salt Lake Tribune; Deseret News; Wikipedia and its cited sources",
         "Photographs: Florida Department of Corrections, FBI, Pensacola Police, State Archives of Florida (public domain) and Wikimedia Commons contributors",
         "Music: Kevin MacLeod (incompetech.com), CC BY 3.0 · Every fact is sourced in the description"]))
add(brand())

MUSIC = [
    dict(at="open", until="o05", src="mu_drone_d", vol=0.45, fin=20),
    dict(at="o05", until="ccb", src="mu_gathering_darkness", vol=0.28, fin=20),
    dict(at="ccb", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="a01", until="a07", src="mu_interloper", vol=0.25),
    dict(at="a07", until="ch2", src="mu_echoes_of_time", vol=0.24),
    dict(at="b01", until="b08", src="mu_dark_walk", vol=0.24),
    dict(at="b09", until="ch3", src="mu_long_note_two", vol=0.25),
    dict(at="c01", until="c07", src="mu_ossuary_air", vol=0.24),
    dict(at="c08", until="ch4", src="mu_long_note_three", vol=0.25),
    dict(at="d01", until="d08", src="mu_phantom_from_space", vol=0.24),
    dict(at="d08", until="ch5", src="mu_static_motion", vol=0.24),
    dict(at="e01", until="e06", src="mu_unseen_horrors", vol=0.22),
    dict(at="e07", until="e13", src="mu_dark_fog", vol=0.22),
    dict(at="e13", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="o02", src="subhum", vol=0.22), dict(at="b06", src="night", vol=0.25), dict(at="d07", src="subhum", vol=0.22), dict(at="e05", src="night", vol=0.22)]

# keep every board camera on the wall (no black beyond the frame)
def _clamp(c):
    x, y, z = c
    hx, hy = 960 / z, 540 / z
    x = min(max(x, hx), BW - hx) if BW > 2 * hx else BW / 2
    y = min(max(y, hy), BH - hy) if BH > 2 * hy else BH / 2
    return [round(x), round(y), z]
for b in SEQ:
    for sh in b.get("shots", []):
        if sh.get("k") == "board": sh["cam"] = [_clamp(c) for c in sh["cam"]]

save(dict(id="cb-bundy", title="CAUGHT", seq=SEQ, music=MUSIC, sfx=SFX))
