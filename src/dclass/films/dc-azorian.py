"""PROJECT AZORIAN — the CIA, a fake billionaire's mining ship, and a Soviet submarine 16,500 feet down. Writes dc-azorian.json.
  python src/dclass/films/dc-azorian.py && python scripts/dc_make.py dc-azorian --check
Facts and sources: dc-azorian.facts.md · media licences: dc-azorian.sources.md
Highlight rects on the CIA history come from OCR of the scan (work/dclass/dc-azorian/ocr_hist.json, find.py); on the
2012 Studies review from PyMuPDF page.search_for (it has a text layer).
"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from _helpers import *

HISTC = "CIA · \"Project AZORIAN: The Story of the Hughes Glomar Explorer\" · released 2010"
ROBC = "CIA · Studies in Intelligence 56/1 (2012) · review by David Robarge"
MC1 = "White House memorandum of conversation · Feb. 7, 1975 · Gerald R. Ford Library"
MC2 = "White House memorandum of conversation · Mar. 19, 1975 · Gerald R. Ford Library"
COURT = "Text as quoted in Phillippi v. CIA, 546 F.2d 1009 (D.C. Cir. 1976)"
HTXT = "Text as quoted in the CIA history (released 2010)"


def _kb(rects, z0, z1, cx=0.5):
    cy = sum((r[1] + r[3]) / 2 for r in rects) / len(rects)
    return [[z0, cx, min(0.8, max(0.2, cy - 0.04))], [z1, cx, min(0.8, max(0.2, cy))]]


def _hl(rects, at, d):
    return [H(r, round(at + i * (d + 0.05), 2), d) for i, r in enumerate(rects)]


def HIST(page, rects=(), z=(1.35, 1.85), at=0.18, d=0.28, kb=None, **k):
    """a page of the CIA history; rects = OCR line boxes to highlight, one after another"""
    rects = list(rects)
    return D(f"az_ciahist@{page}", kb or (_kb(rects, *z) if rects else [[1.0, 0.5, 0.45], [1.15, 0.5, 0.42]]), hl=k.pop("hl", None) or _hl(rects, at, d),
             tab=k.pop("tab", "CIA · STUDIES IN INTELLIGENCE"), ref=k.pop("ref", f"C05301269 · approved for release 01-04-2010 · page {page} of 50"),
             credit=k.pop("credit", HISTC), **k)


def ROB(page, rects=(), z=(1.6, 2.1), at=0.18, d=0.28, kb=None, cx=None, **k):
    rects = list(rects)
    if cx is None and rects: cx = (rects[0][0] + rects[0][2]) / 2
    return D(f"az_robarge@{page}", kb or _kb(rects, *z, cx=cx or 0.5), hl=k.pop("hl", None) or _hl(rects, at, d), tab=k.pop("tab", "CIA · STUDIES IN INTELLIGENCE · 2012"),
             ref=k.pop("ref", f"Studies in Intelligence Vol. 56, No. 1 · page {24 + page}"), credit=k.pop("credit", ROBC), **k)


def MEMO(doc, page, rects=(), z=(1.35, 1.8), at=0.18, d=0.28, kb=None, **k):
    rects = list(rects)
    return D(f"az_memcon{doc}@{page}", kb or (_kb(rects, *z) if rects else [[1.0, 0.5, 0.45], [1.15, 0.5, 0.42]]), hl=k.pop("hl", None) or _hl(rects, at, d),
             tab=k.pop("tab", "THE WHITE HOUSE · MEMORANDUM OF CONVERSATION"), ref=k.pop("ref", "Gerald R. Ford Library · declassified w/ portions exempted"),
             credit=k.pop("credit", MC1 if doc == "02" else MC2), **k)


def PM(cam, w=1, **k): return M(cam, w=w, geo="pacific", **k)  # Pacific-centred outline (work/dclass/dc-azorian/mkgeo.py)


# places on the Pacific-centred map (lon shifted +360 west of Greenwich)
PETRO, SITE, HAW, LB = [158.65, 53.02], [179.9, 40.1], [202.14, 21.31], [241.8, 33.77]
MIDWAY, LAHAINA, PATROL = [182.63, 28.2], [203.3, 20.9], [210.0, 29.0]
CHESTER, BERMUDA, MAGELLAN, VALPO = [284.6, 39.85], [295.2, 32.3], [289.6, -52.6], [288.4, -33.05]
PAC_WIDE = [200, 38, 24]
SAIL = [CHESTER, BERMUDA, [318, 10], [330, -6], [318, -25], [300, -45], [292, -52.0], MAGELLAN, [285.5, -52.8], [284, -40], VALPO,
        [276, -10], [262, 10], [248, 23], LB]
WHITE = [3, 7, 8, 10, 14, 29, 31, 32]  # pages of the history withheld in full
BUR = "az_v_burial"
BURC = "CIA · burial at sea of six K-129 crewmen, Sept. 4, 1974"

SEQ = [
    # ================= COLD OPEN =================
    hold(3.4, T(["AUGUST 1974", "NORTH PACIFIC OCEAN"]), id="open", chapter="Cold open"),
    vo("a01", "August, 1974. In the middle of the North Pacific, fifteen hundred miles north-west of Hawaii, a strange ship sits dead still on the open sea. Her papers say she is mining the ocean floor for an American billionaire. So why is a Soviet Navy tug circling her, day and night?",
       P("az_ship", [[1.05, 0.5, 0.5], [1.2, 0.55, 0.45]], grade="cool", credit="U.S. Government · Hughes Glomar Explorer"),
       PM([[205, 36, 22], [181, 40, 55]], pins=[dict(ll=SITE, name="40°N · 180°", sub="August 1974", at=0.45, red=True), dict(ll=HAW, name="Hawaii", at=0.15)], sfx="whoosh")),
    vo("a02", "The ship's name is the Hughes Glomar Explorer. Publicly, she belongs to Howard Hughes, and she is here to scoop up lumps of metal from three miles down.",
       PR("az_hughes", "HOWARD HUGHES · 1938", tab="EXHIBIT 1", kb=[[1.0, 0.5, 0.45], [1.1, 0.5, 0.4]]),
       PR("az_nodule", "MANGANESE NODULE · GLOMAR EXPLORER · CIA MUSEUM", tab="EXHIBIT 2")),
    vo("a03", "None of that is true.", dict(k="black"), tail=1.0),
    vo("a04", "Under her hull, hanging from a string of steel pipe three miles long, a giant claw is closing around something the Soviet Union lost six years before, and has never been able to find.",
       RC(dimg="az_model", kb=[[1.0, 0.5, 0.5], [1.6, 0.52, 0.5]], sensor="CIA MODEL OF THE WRECK", coords="16,500 FT", date="AUG 1974",
          boxes=[{"r": [0.18, 0.3, 0.86, 0.72], "at": 0.45, "label": "TARGET OBJECT"}], credit="CIA Museum · model of the sunken K-129")),
    vo("a05", "A submarine armed with nuclear missiles. And the bodies of its crew.",
       PR("az_k129", "PENDANT 722 · GOLF II CLASS · LOST 1968", tab="EXHIBIT 3", stamps=[ST("LOST WITH ALL HANDS", 0.45, 0.16, 0.72, rot=-7)], sfx=[{"src": "stamp", "at": 0.45, "vol": 0.5}]), tail=0.8),
    vo("a06", "The ship is working for the C.I.A. And within days, one of the most ambitious secret operations of the Cold War is going to break apart, more than a mile below the surface.",
       C(BUR, 30.0, label=REP, credit=BURC, crop="600:440:20:20", grade="archive"),
       P("az_painting", [[1.15, 0.62, 0.42], [1.35, 0.64, 0.4]], credit="CIA · painting of the AZORIAN lift, CIA headquarters"), tail=0.6),
    vo("a07", "For decades, Washington would not say what the ship had been doing out there. When people asked, the government gave an answer that has been used ever since, every time a secret agency doesn't want to talk. We can neither confirm, nor deny.",
       P("az_longbeach", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], credit="Hughes Glomar Explorer, Long Beach · TedQuackenbush, CC BY-SA 3.0", grade="cool"),
       T(["\"NEITHER CONFIRMED", "NOR DENIED\""], sfx="tick"), tail=0.8),
    vo("a08", "So what did the C.I.A. pull up from the bottom of the Pacific? Its own secret history of the operation was finally released in 2010. It runs to fifty pages. And a lot of it is blank.",
       HIST(1, [[0.08, 0.066, 0.333, 0.081]], z=(1.0, 1.25), stamps=[ST("SECRET", 0.12, 0.66, 0.07, rot=-8)], sfx=[{"src": "page", "vol": 0.4}, {"src": "stamp", "at": 0.12, "vol": 0.5}]),
       HIST(3, tab="PAGE 3 · WITHHELD IN FULL", kb=[[1.0, 0.5, 0.48], [1.12, 0.5, 0.5]]), tail=1.0),
    opening("CIA · PROJECT AZORIAN · 1968–1975", ref="C05301269 · STUDIES IN INTELLIGENCE"),
    title("PROJECT AZORIAN", "The CIA's secret mission to steal a Soviet submarine"),

    # ================= FILE 01 · THE LOST BOAT =================
    chap("FILE 01", "The Lost Boat", id="ch1"),
    vo("a09", "The file begins with a submarine. Pendant number 722. The Americans called her class Golf-two: a diesel-electric boat carrying three nuclear ballistic missiles, standing upright in her tower.",
       PR("az_golf2", "SOVIET GOLF II CLASS SUBMARINE · U.S. NAVY PHOTO", tab="EXHIBIT 4", kb=[[1.0, 0.5, 0.5], [1.15, 0.55, 0.45]], label=REP),
       HIST(2, [[0.195, 0.904, 0.697, 0.922]], z=(1.5, 1.95))),
    vo("a10", "According to the C.I.A. history, she sailed from Petropavlovsk, on the Kamchatka peninsula, on about the first of March, 1968. Her orders were to take up a patrol station north-east of Hawaii, within range of the United States.",
       PM([PAC_WIDE, [185, 40, 22]], pins=[dict(ll=PETRO, name="Petropavlovsk", sub="sailed ~1 March 1968", at=0.1, red=True), dict(ll=HAW, name="Hawaii", at=0.3),
          dict(ll=PATROL, name="patrol area", sub="approx.", at=0.65)], routes=[dict(pts=[PETRO, [170, 47], SITE, [198, 34], PATROL], at=0.25, d=0.55, red=True)], sfx="whoosh", w=1.3),
       P("az_avacha", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.48]], grade="cool", credit="Petropavlovsk-Kamchatsky, Avacha Bay · Dr.Clang, public domain", loc="Petropavlovsk · Kamchatka")),
    vo("a11", "In Russian records, she was {K one twenty-nine|K-129}. By the usual count, ninety-eight men were aboard. She never reached her station. And she never came home.",
       PR("az_k129", "K-129 · PROJECT 629A · HULL 722", tab="EXHIBIT 3", rot=1.5, kb=[[1.0, 0.5, 0.5], [1.2, 0.45, 0.5]]),
       CNT(98, "crew aboard K-129, by Russian lists", unit="MEN", srcl="as usually reported"), tail=0.8),
    vo("a12", "The history gives her loss a single sentence. The submarine suffered an accident, cause unknown, and sank one thousand, five hundred and sixty miles north-west of Hawaii.",
       HIST(4, [[0.129, 0.184, 0.694, 0.203]], z=(1.6, 2.05), at=0.25, d=0.4)),
    vo("a13", "Moscow searched for two months, from Kamchatka all the way out to the patrol area. The history sums up that search in four words. The Soviet search was fruitless.",
       PM([[185, 42, 22], [182, 41, 26]], areas=[dict(ll=[172, 46], r=11, at=0.1), dict(ll=[195, 36], r=9, at=0.3)], pins=[dict(ll=PETRO, name="Petropavlovsk", at=0.05)]),
       HIST(4, [[0.129, 0.198, 0.694, 0.218], [0.128, 0.228, 0.302, 0.242]], z=(1.7, 2.1), at=0.1, d=0.3)),
    vo("a14", "The Americans, it turns out, had a much better idea where to look. How they knew is not in the history at all. Turn the page, and page three is gone. Withheld in full.",
       HIST(3, tab="PAGE 3 · WITHHELD IN FULL", kb=[[1.0, 0.5, 0.5], [1.3, 0.5, 0.5]], slide="left"), tail=1.0),
    vo("a15", "Other accounts fill the gap. A review in the C.I.A.'s own in-house journal says the first clue came from Air Force hydrophones, underwater microphones laid to listen for nuclear tests. The Navy's {Sosus|SOSUS} network may have heard it too, but too briefly to recognise.",
       ROB(2, [[0.111, 0.629, 0.438, 0.642], [0.111, 0.645, 0.438, 0.658]], z=(1.8, 2.3)),
       RC(ocean=True, ll=SITE, span=[60, 24], coords="NORTH PACIFIC", sensor="AFTAC · HYDROPHONE ARRAYS", date="MAR 1968", label=RECON)),
    vo("a16", "Plotted on a chart, later accounts say, the bearings crossed over one patch of ocean. Roughly forty degrees north, right on the line where one day becomes the next. One hundred and eighty degrees.",
       RC(ocean=True, ll=SITE, span=[30, 3], coords="≈ 40°06′N · 179°54′E (as later reported)", sensor="ACOUSTIC FIX · LINES OF BEARING", date="08 MAR 1968", label=RECON, w=1.4)),
    vo("a17", "That summer, according to later accounts, the Navy sent a specially fitted spy submarine, the U.S.S. Halibut, towing cameras over the bottom. After weeks of searching, she found the wreck. Sixteen thousand, five hundred feet down.",
       P("az_halibut", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.47]], grade="archive", credit="U.S. Navy · USS Halibut, 1965", lt=["USS Halibut (SSN-587)", "U.S. Navy special-projects submarine"]),
       CNT(16500, "feet of water over the wreck", unit="FEET", srcl="CIA history")),
    vo("a18", "On the bottom lay a missile submarine, nuclear warheads, and whatever papers and code equipment had gone down with her. The U.S. Intelligence Board later said the prize would give information which can be obtained from no other source.",
       P("az_model", [[1.1, 0.45, 0.5], [1.3, 0.4, 0.52]], credit="CIA Museum · model of the sunken K-129 made during AZORIAN"),
       HIST(36, [[0.258, 0.582, 0.759, 0.601]], z=(1.6, 2.05))),
    vo("a19", "There was just one problem. Nobody had ever lifted anything that big from anywhere near that deep. The history puts it plainly. No country in the world had ever succeeded in raising an object of this size and weight, from such a depth.",
       HIST(5, [[0.194, 0.748, 0.752, 0.768], [0.194, 0.763, 0.724, 0.781]], z=(1.6, 2.0), at=0.3)),
    vo("a20", "Before this, the C.I.A. journal says, the deepest salvage of a ship had been from two hundred and forty-five feet. The Soviet submarine lay nearly seventy times deeper.",
       BARS("HOW DEEP", [["Deepest ship salvage before AZORIAN", 245], ["K-129 on the sea floor", 16500]], unit="feet", src="CIA, Studies in Intelligence, 2012", hi=1),
       ROB(1, [[0.702, 0.572, 0.876, 0.585], [0.612, 0.588, 0.717, 0.601]], z=(1.8, 2.3), cx=0.75)),
    vo("a21", "And it was heavy. The history estimates the target at seventeen hundred and fifty tons, about the weight of a thousand cars, hanging from the end of a line three miles long.",
       HIST(9, [[0.182, 0.618, 0.738, 0.639], [0.182, 0.632, 0.739, 0.653]], z=(1.6, 2.0)),
       CNT(1750, "estimated weight of the target object", unit="TONS", srcl="CIA history"), tail=1.0),

    # ================= FILE 02 · THE BILLIONAIRE'S SHIP =================
    chap("FILE 02", "The Billionaire's Ship", id="ch2"),
    vo("a22", "On the first of April, 1969, the Deputy Secretary of Defense, David Packard, wrote to the Director of Central Intelligence, Richard Helms. What could be done, he asked, in the next few years, to recover significant components of the sunken submarine?",
       PR("az_helms", "RICHARD HELMS · DIRECTOR OF CENTRAL INTELLIGENCE 1966–73", tab="EXHIBIT 6"),
       HIST(4, [[0.126, 0.388, 0.69, 0.41]], z=(1.6, 2.05))),
    vo("a23", "Helms handed it to the agency's scientists. On the first of July, 1969, a small new office opened, carried in C.I.A. records as the Special Projects Staff. Its chief, John Parangosky, had helped run the U-2 and the A-12 spy plane programs.",
       HIST(5, [[0.196, 0.445, 0.752, 0.462], [0.195, 0.457, 0.754, 0.477]], z=(1.6, 2.0))),
    vo("a24", "The project got a code name: AZORIAN. Its security system got another one: JENNIFER. When the story finally broke, the newspapers used the wrong one.",
       T(["PROJECT · AZORIAN", "SECURITY SYSTEM · JENNIFER"], sfx="tick"),
       HIST(2, [[0.16, 0.786, 0.698, 0.803]], z=(1.6, 2.05))),
    vo("a25", "On paper, the chain ran from the President, through Henry Kissinger's Forty Committee and an executive committee chaired by Packard, down to the Special Projects Staff, and out to a handful of private companies, sworn to secrecy.",
       ORG("WHO RAN AZORIAN", [
           N("pres", "President Nixon", "approved the mission, June 1974", 0.5, 0.17, 0.02),
           N("forty", "40 Committee", "Henry Kissinger · covert-action review", 0.24, 0.42, 0.12),
           N("excom", "Executive Committee", "chair: David Packard, DoD · with DCI Helms", 0.76, 0.42, 0.2, dimg="az_helms"),
           N("sps", "Special Projects Staff", "CIA Science & Technology · John Parangosky", 0.5, 0.62, 0.32),
           N("gmi", "Global Marine", "designed and ran the ship", 0.16, 0.84, 0.45),
           N("lock", "Lockheed", "built the claw", 0.5, 0.84, 0.5),
           N("hughes", "Hughes / Summa Corp.", "the cover story", 0.84, 0.84, 0.58, red=True, dimg="az_hughes")],
           [["pres", "forty"], ["pres", "excom"], ["forty", "sps"], ["excom", "sps"], ["sps", "gmi"], ["sps", "lock"], ["sps", "hughes", {"dash": True}]],
           focus="hughes", focusAt=0.72, w=1.6)),
    vo("a26", "In a room they called the think tank, the engineers weighed everything. Giant floating winches. Buoyancy tanks. Making gas on the sea floor to float the wreck to the top. By the autumn of 1970, they had settled on the most brutal option of all. A ship would simply pull it up.",
       HIST(5, [[0.228, 0.541, 0.75, 0.56]], z=(1.5, 1.9)),
       HIST(9, [[0.182, 0.618, 0.738, 0.639]], z=(1.3, 1.6), at=0.4)),
    vo("a27", "The ship would lower a claw on a string of pipe, close it around the submarine, and haul it up into a well in the middle of her own hull, where no one outside could see.",
       HIST(21, kb=[[1.0, 0.5, 0.45], [1.4, 0.5, 0.5]], tab="FIGURE 5 · SCHEMATIC DRAWING"),
       P("az_ship", [[1.2, 0.5, 0.45], [1.4, 0.5, 0.4]], grade="cool", credit="U.S. Government")),
    vo("a28", "And all of it needed a reason to exist. As the engineering took shape, the history says, a cover story began to form. Deep-ocean mining.",
       HIST(9, [[0.214, 0.511, 0.74, 0.533]], z=(1.6, 2.0))),
    vo("a29", "The deep Pacific floor is littered with lumps of manganese and other metals, called nodules. In those years, mining them was a real idea. All the C.I.A. needed was a man rich enough, and odd enough, to be believed.",
       P("az_nodules", [[1.05, 0.5, 0.5], [1.25, 0.5, 0.5]], credit="NOAA Ocean Exploration · ferromanganese nodules", label=REP)),
    vo("a30", "Howard Hughes. Aviator, film producer, billionaire, by then a recluse that almost nobody saw. His companies were privately owned, with no shareholders to answer to. And he was known for exotic projects. Who would doubt he wanted to mine the ocean?",
       P("az_hughes2", [[1.0, 0.5, 0.35], [1.12, 0.5, 0.3]], fit="print", grade="bw", credit="Howard Hughes, 1938 · public domain", lt=["Howard Hughes", "the cover"]),
       ROB(4, [[0.542, 0.232, 0.581, 0.245]], z=(1.6, 2.0), cx=0.72, hl=[H([0.53, 0.216, 0.895, 0.262], 0.3, 0.35)])),
    vo("a31", "In April 1971, the drilling company Global Marine announced it would build a six-hundred-foot mining ship, for the Hughes Tool Company.",
       HIST(19, [[0.208, 0.537, 0.772, 0.554]], z=(1.6, 2.05))),
    vo("a32", "Inside the government, the odds looked terrible. At an early review, the chance of success was put at about ten percent. The history calls that, quote, a not very assuring number.",
       HIST(11, [[0.338, 0.889, 0.75, 0.906], [0.184, 0.902, 0.752, 0.923]], z=(1.6, 2.0), kb=[[1.5, 0.5, 0.8], [1.95, 0.5, 0.86]])),
    vo("a33", "The number moved. In 1972 a senior Pentagon official put the odds at twenty to thirty percent, and wanted the program killed. By the eve of the mission, the team's own estimate was ninety.",
       BARS("ODDS OF SUCCESS", [["Early estimate, 1970", 10], ["Deputy Defense Secretary, 1972", 25], ["Just before the mission, 1974", 90]], unit="%", src="CIA history (the 1972 figure was 20–30%)", hi=2),
       HIST(17, [[0.183, 0.741, 0.749, 0.758]], z=(1.6, 2.05))),
    vo("a34", "Then there was the money. Almost every time the history gets to the cost, the figure has been cut out. Total cost now was projected to. And then, a white box.",
       HIST(12, [[0.146, 0.898, 0.541, 0.916]], kb=[[1.6, 0.5, 0.82], [2.3, 0.6, 0.9]], at=0.35, d=0.35), tail=1.0),
    vo("a35", "What survives is the growth. In less than a year, it jumped more than fifty percent. On the fourth of August, 1971, Packard opened a meeting by saying he considered it necessary to terminate AZORIAN.",
       HIST(13, [[0.249, 0.903, 0.727, 0.919]], kb=[[1.5, 0.5, 0.8], [1.95, 0.5, 0.86]]),
       HIST(13, [[0.228, 0.275, 0.761, 0.29]], z=(1.6, 2.05))),
    vo("a36", "He was talked out of it. So, in turn, were the chairman of the Joint Chiefs, the Navy and the Defense Intelligence Agency, who argued the prize was worth less than promised, and losing value every year it lay on the bottom. In December 1972, President Nixon ordered the work to go on.",
       HIST(17, [[0.182, 0.357, 0.748, 0.372]], z=(1.6, 2.0)),
       HIST(19, [[0.207, 0.214, 0.772, 0.228], [0.207, 0.229, 0.771, 0.243]], z=(1.6, 2.0))),
    vo("a37", "Later reports put the bill at hundreds of millions of dollars. In the agency's own history, the figure is still blanked out.",
       S("later estimates of the cost, in 1974 dollars", big="up to $500 million", size=120, srcl="later reports · the CIA figure is still withheld"), tail=0.6),
    vo("a38", "The keel was laid on the sixteenth of November, 1971, at Sun Shipbuilding, in Chester, Pennsylvania. Just under a year later she was launched, with champagne, speeches, and a press release. The Hughes Glomar Explorer.",
       P("az_sunship", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="archive", credit="National Archives · Sun Shipbuilding, Chester, Pa. (World War I)", label=REP),
       HIST(15, [[0.181, 0.824, 0.746, 0.843]], z=(1.6, 2.05)),
       PR("az_launch", "LAUNCH · CHESTER, PA. · NOVEMBER 1972", tab="EXHIBIT 7")),
    vo("a39", "She was a strange-looking ship. A derrick two hundred and thirty-six feet above the waterline. A huge A-frame. Docking legs. A well in her belly big enough to swallow a submarine. To anyone who asked, it was all mining gear.",
       P("az_longbeach", [[1.1, 0.5, 0.4], [1.3, 0.5, 0.3]], credit="TedQuackenbush, CC BY-SA 3.0", grade="cool"),
       HIST(25, [[0.275, 0.546, 0.834, 0.564]], z=(1.6, 2.0))),
    vo("a40", "The claw was built somewhere else. Lockheed put it together out of sight, inside a giant covered barge, the {H.M.B. one|HMB-1}, Hughes Mining Barge number one. The engineers nicknamed the claw Clementine.",
       P("az_mothball", [[1.1, 0.6, 0.5], [1.5, 0.62, 0.5]], credit="HMB-1 in Suisun Bay · Loco Steve, CC BY 2.0", loc="HMB-1 · later laid up in Suisun Bay"),
       ROB(3, [[0.275, 0.895, 0.341, 0.905]], z=(1.9, 2.4), cx=0.35)),
    vo("a41", "Off Catalina Island, the barge was submerged in a quiet cove. At night, the ship moved over it, and the claw was lifted up into her belly. According to one later account, she sailed out carrying thousands of squid, drawn in by the lights.",
       P("az_hmb1", [[1.0, 0.5, 0.5], [1.15, 0.5, 0.5]], fit="print", credit="HMB-1 · KateK, CC BY-SA 3.0"),
       ROB(4, [[0.316, 0.377, 0.464, 0.39], [0.37, 0.582, 0.471, 0.595]], z=(1.6, 2.0), cx=0.3)),
    vo("a42", "She was too wide for the Panama Canal. So in the summer of 1973, she went the long way, down the Atlantic and around South America, through the Strait of Magellan. Twelve thousand, seven hundred miles.",
       PM([[275, 0, 10.5], [272, -8, 10]], pins=[dict(ll=CHESTER, name="Chester, Pa.", at=0.05), dict(ll=MAGELLAN, name="Strait of Magellan", at=0.5, side="l"), dict(ll=LB, name="Long Beach", at=0.85, side="l")],
          routes=[dict(pts=SAIL, at=0.1, d=0.8)], sfx="whoosh", w=1.4)),
    vo("a43", "On the twelfth of September, she anchored off Valparaíso, Chile, the day after a military coup. Tanks in the streets, a curfew, technicians stuck in a hotel surrounded by soldiers. A covert American intelligence ship, in port during a coup. It was, the history insists, a bizarre coincidence.",
       PM([[285, -30, 22], [288.4, -33, 40]], pins=[dict(ll=VALPO, name="Valparaíso", sub="12 September 1973", at=0.3, red=True)]),
       HIST(24, [[0.141, 0.579, 0.707, 0.597]], z=(1.6, 2.05))),
    vo("a44", "On the thirtieth of September, 1973, she tied up at Pier E, in Long Beach, California. Soviet merchant ships came and went from a berth four hundred yards across the channel. There's no evidence, the history says, that they ever guessed.",
       P("az_longbeach2", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], credit="Tequask, CC BY-SA 4.0", loc="Pier E · Long Beach, California"),
       HIST(28, [[0.212, 0.403, 0.776, 0.417]], z=(1.6, 2.05))),
    vo("a45", "And still, nothing worked the way it should. The pipe kept jamming. A well gate broke on the first sea trial. A union dispute put a hundred pickets on the pier. In the North Pacific, the weather window ran from July to mid-September. Miss it, and the whole thing slipped a year.",
       HIST(27, [[0.285, 0.645, 0.848, 0.664], [0.285, 0.66, 0.85, 0.679]], z=(1.6, 2.0)),
       HIST(28, [[0.211, 0.185, 0.777, 0.2], [0.212, 0.244, 0.776, 0.257]], z=(1.5, 1.9))),
    vo("a46", "On the seventh of June, 1974, President Nixon approved the mission, with one condition. The recovery must not begin until he was home from a summit in Moscow.",
       HIST(36, [[0.227, 0.663, 0.789, 0.68], [0.227, 0.678, 0.79, 0.694]], z=(1.6, 2.0), stamps=[ST("APPROVED", 0.6, 0.62, 0.55, rot=-10)], sfx=[{"src": "page", "vol": 0.4}, {"src": "stamp", "at": 0.6, "vol": 0.5}]),
       tail=1.0),

    # ================= FILE 03 · THREE MILES DOWN =================
    chap("FILE 03", "Three Miles Down", id="ch3"),
    vo("a47", "On the twentieth of June, 1974, the Hughes Glomar Explorer sailed from Long Beach, with a hundred and seventy-eight men aboard. That was as many as her lifeboats could carry.",
       PM([[220, 34, 24], [200, 38, 26]], pins=[dict(ll=LB, name="Long Beach", sub="20 June 1974", at=0.05, side="l"), dict(ll=SITE, name="target", sub="4 July 1974", at=0.7, red=True)],
          routes=[dict(pts=[LB, [215, 37], SITE], at=0.15, d=0.6)], sfx="whoosh"),
       HIST(25, [[0.276, 0.237, 0.835, 0.256], [0.277, 0.252, 0.837, 0.271]], z=(1.6, 2.0))),
    vo("a48", "On the way, they rehearsed two things. How to handle radioactive wreckage. And how to destroy every classified document on board, in a hurry.",
       HIST(37, [[0.292, 0.209, 0.848, 0.226], [0.584, 0.253, 0.847, 0.27], [0.291, 0.266, 0.65, 0.283]], z=(1.6, 2.0), at=0.12, d=0.22)),
    vo("a49", "On the fourth of July, at one minute past one in the afternoon, she arrived over the target. President Nixon had left Moscow the day before.",
       HIST(37, [[0.289, 0.302, 0.846, 0.32], [0.291, 0.317, 0.848, 0.334]], z=(1.6, 2.05)),
       RC(ocean=True, ll=SITE, span=[8, 1.2], coords="RECOVERY SITE · 16,500 FT", sensor="HGE · STATION KEEPING", date="04 JUL 1974 · 1301", label=RECON)),
    vo("a50", "Then the Pacific got in the way. Fog. A typhoon, then a tropical storm. Cracks in the docking legs that took seventy-two hours to weld. For two weeks, the claw never left the ship.",
       HIST(38, [[0.212, 0.551, 0.773, 0.568], [0.21, 0.623, 0.774, 0.641], [0.21, 0.637, 0.776, 0.654]], z=(1.5, 1.9), at=0.1, d=0.25)),
    vo("a51", "On the seventeenth of July, a warning came in. A Soviet Navy ship was heading their way. The Chazhma, a missile-range tracking ship out of Petropavlovsk, with a helicopter on board.",
       P("az_chazhma", [[1.05, 0.5, 0.5], [1.25, 0.45, 0.5]], grade="cool", credit="U.S. Navy · Soviet missile-range ship Chazhma", lt=["Chazhma", "Soviet missile-range instrumentation ship"]),
       HIST(38, [[0.208, 0.764, 0.772, 0.782]], z=(1.6, 2.05))),
    vo("a52", "The mission director had canvas-covered crates stacked on the helicopter deck, so the Soviet helicopter could not land. He sent crewmen to the bow, in case it tried to lower men down there.",
       HIST(38, [[0.209, 0.823, 0.771, 0.839], [0.208, 0.837, 0.771, 0.854]], z=(1.6, 2.0), kb=[[1.5, 0.5, 0.78], [1.95, 0.5, 0.84]])),
    vo("a53", "And he told the officer in charge to be prepared to order emergency destruction of sensitive material, if the Soviets tried to board. A team was picked to hold the control room long enough to do it. The history adds one more detail. Guns were not issued.",
       HIST(39, [[0.261, 0.466, 0.816, 0.48]], z=(1.6, 2.05)),
       HIST(39, [[0.261, 0.507, 0.504, 0.523]], z=(1.9, 2.3), at=0.3, d=0.3), tail=0.8),
    vo("a54", "For an hour, the Chazhma's helicopter circled, photographing the ship from every angle. Then the Soviets came on the radio.",
       P("az_chazhma", [[1.4, 0.6, 0.45], [1.7, 0.62, 0.42]], grade="cool", credit="U.S. Navy"), tail=0.5),
    vo("a55", "What kind of vessel are you, they asked. A deep-ocean mining vessel. What kind of equipment? Experimental deep-ocean mining equipment. How much time will you be here? Two to three weeks. And then the Soviet ship signed off. I wish you all the best.",
       DT(["RADIO EXCHANGE · 18 JULY 1974", "CHAZHMA and HUGHES GLOMAR EXPLORER"],
          ["CHAZHMA: What kind of vessel are you?", "HGE: A deep-ocean mining vessel.", "HGE: We have experimental deep-ocean mining equipment onboard.",
           "CHAZHMA: How much time will you be here?", "HGE: We expect to finish testing in two to three weeks.", "CHAZHMA: I wish you all the best."],
          hl=[HL(0, 0.05, 0.12), HL(1, 0.2, 0.12), HL(5, 0.82, 0.12)], tab="CIA · STUDIES IN INTELLIGENCE", credit=HTXT, w=1.5),
       HIST(40, [[0.232, 0.151, 0.791, 0.169]], z=(1.7, 2.1), at=0.3)),
    vo("a56", "The Chazhma left that night. Four days later, a Soviet salvage tug arrived. The {S.B. ten|SB-10}. It did not leave. It came within two hundred feet. Its crew lounged on deck in swim trunks, took photographs, and measured the ship with a sextant.",
       HIST(40, [[0.263, 0.328, 0.786, 0.343], [0.262, 0.414, 0.788, 0.431], [0.231, 0.454, 0.788, 0.47]], z=(1.5, 1.9), at=0.1, d=0.22),
       HIST(42, kb=[[1.2, 0.5, 0.75], [1.4, 0.5, 0.8]])),
    vo("a57", "With the tug watching, the pipe went down. Sixty feet at a time, each double length weighing fifteen tons. On the twenty-sixth of July, sonar touched the bottom.",
       CNT(274, "sixty-foot doubles of pipe, 16,440 feet, hanging below the ship", unit="DOUBLES", srcl="CIA history"),
       HIST(40, [[0.263, 0.648, 0.788, 0.662]], z=(1.6, 2.05))),
    vo("a58", "Then, on a screen in the control center, a hump rose out of the flat line of the sea floor. Again, and again. The history quotes one man who was there. It was the submarine hull, for sure. We were on target.",
       HIST(41, [[0.308, 0.533, 0.824, 0.546], [0.306, 0.562, 0.603, 0.575]], z=(1.6, 2.05), at=0.3),
       RC(dimg="az_model", kb=[[1.3, 0.4, 0.5], [1.9, 0.38, 0.52]], sensor="HIGH-RESOLUTION SONAR · TV", coords="16,500 FT", date="JUL 1974", label="CIA MODEL OF THE WRECK",
          boxes=[{"r": [0.2, 0.35, 0.6, 0.65], "at": 0.3, "label": "HULL"}], credit="CIA Museum")),
    vo("a59", "The mission director let the crew file through the control center a few at a time, to see it for themselves. And he had television monitors put up around the ship, so the cooks and divers and drill hands could all watch the lift.",
       HIST(41, [[0.305, 0.624, 0.827, 0.64], [0.305, 0.759, 0.826, 0.776]], z=(1.5, 1.9))),
    vo("a60", "On the first of August, 1974, the claw closed around the submarine. And lifted it off the bottom.",
       HIST(43, [[0.283, 0.16, 0.341, 0.178], [0.316, 0.183, 0.408, 0.197], [0.398, 0.198, 0.554, 0.211]], kb=[[1.6, 0.45, 0.22], [2.2, 0.45, 0.2]], at=0.2, d=0.2), tail=1.2),
    vo("a61", "This is the page where it happens. Lift-off. On the first of August. Lifted from the bottom. Almost everything around those words is withheld.",
       D("az_ciahist@43", [[2.0, 0.45, 0.22], [1.0, 0.5, 0.45]], hl=[H([0.398, 0.198, 0.554, 0.211], 0.05, 0.2)], tab="CIA · STUDIES IN INTELLIGENCE",
         ref="C05301269 · approved for release 01-04-2010 · page 43 of 50", credit=HISTC, slide="none"), tail=1.5),
    hold(2.4, dict(k="black", sfx={"src": "boom1_far", "vol": 0.5})),
    vo("a62", "What the C.I.A. still won't print in its history, its own journal printed in 2012. The claw had been hauled up more than six thousand seven hundred feet, when two of its grabber arms snapped.",
       ROB(3, [[0.131, 0.621, 0.444, 0.634], [0.131, 0.637, 0.39, 0.65]], z=(1.8, 2.3), at=0.35)),
    vo("a63", "Nearly a hundred feet of the submarine broke away, and fell through the gap. Back to the ocean floor went the missile, its fire control system, and possibly the code equipment. One of the most coveted prizes of the whole operation.",
       ROB(3, [[0.131, 0.637, 0.444, 0.65], [0.131, 0.668, 0.486, 0.681], [0.131, 0.684, 0.468, 0.697], [0.131, 0.7, 0.444, 0.729]], z=(1.8, 2.3), at=0.08, d=0.18),
       C(BUR, 813.0, label=REP, credit=BURC, crop="600:440:20:20", grade="archive", rate=0.6)),
    vo("a64", "The engineers later found two causes. The sea floor was harder than expected, so the claw had been driven into it with an extra million pounds of weight. And the steel in the grabbers, very strong, was also brittle. Especially in the cold of the deep ocean.",
       ROB(3, [[0.131, 0.763, 0.444, 0.776]], z=(1.8, 2.3)),
       ROB(3, [[0.537, 0.105, 0.89, 0.135], [0.537, 0.154, 0.89, 0.183]], z=(1.8, 2.3), cx=0.72, at=0.2)),
    vo("a65", "Decades later, one of the ship's lead engineers told the C.I.A., Why the claw broke has continued to haunt me.",
       P("az_painting", [[1.0, 0.5, 0.5], [1.15, 0.45, 0.45]], credit="CIA · engineer Sherman Wetmore at CIA headquarters, 2022"),
       Q("Why the claw broke has continued to haunt me.", "Sherman Wetmore, Global Marine engineer · CIA, 2022"), tail=1.0),
    vo("a66", "What stayed in the claw was the front of the submarine. By the most common account, about thirty-eight feet of it. Still coming up.",
       P("az_model", [[1.4, 0.25, 0.5], [1.6, 0.22, 0.5]], credit="CIA Museum · model of the sunken K-129"),
       S("of the submarine raised, by the most common account", big="≈ 38 ft", size=140, srcl="Sontag & Drew, 1998 · as cited by the National Security Archive")),
    vo("a67", "On the surface, the Soviet tug was still circling. On the sixth of August, it came within seventy-five yards, sounded three long blasts of its whistle, and turned for home. Its crew were waving.",
       HIST(45, [[0.308, 0.418, 0.826, 0.432], [0.277, 0.446, 0.829, 0.462]], z=(1.6, 2.0)),
       HIST(46, [[0.244, 0.111, 0.804, 0.128]], z=(1.7, 2.1))),
    vo("a68", "The history allows itself a small joke. One can only conjecture, it says, the reaction and chagrin of Soviet authorities, when they later realized that two Soviet Navy ships had, in effect, witnessed the recovery of their own lost submarine.",
       HIST(46, [[0.244, 0.206, 0.805, 0.222], [0.245, 0.236, 0.678, 0.25]], z=(1.6, 2.0), at=0.15, d=0.35)),
    vo("a69", "By the eighth of August, the section was inside the ship. Before anything else, a team checked it for radiation. Evidence of plutonium was found.",
       HIST(46, [[0.435, 0.712, 0.802, 0.725]], z=(1.7, 2.15), at=0.5, d=0.25), tail=0.6),
    vo("a70", "The high explosive in one or more of the nuclear torpedoes had gone off, without setting off a nuclear blast. The warheads, the history says, were one point safe.",
       HIST(46, [[0.244, 0.769, 0.805, 0.782]], z=(1.7, 2.15))),
    vo("a71", "Other things came up from three miles down. A jerry can, full of what the crew called torpedo juice, without a drop spilled. And wedged in the hull, manganese nodules. Real ones. As if the cover story had come true.",
       HIST(47, [[0.287, 0.639, 0.814, 0.664]], z=(1.6, 2.0)),
       PR("az_nodule", "MANGANESE NODULE · ENCASED IN LUCITE · CIA MUSEUM", tab="EXHIBIT 8", rot=1.2)),
    vo("a72", "And six men. The remains of six Soviet submariners.", C(BUR, 180.0, label=None, credit=BURC, crop="600:440:20:20", grade="archive", rate=0.8), tail=1.2),
    vo("a73", "On the fourth of September, 1974, the crew of the Glomar Explorer gave them a military burial at sea. The Soviet naval flag and the American flag were hung side by side. The men were lowered into the Pacific in a metal casket. The C.I.A. filmed all of it.",
       C(BUR, 300.0, credit=BURC, crop="600:440:20:20", grade="archive"), C(BUR, 662.0, credit=BURC, crop="600:440:20:20", grade="archive"), tail=1.5),
    vo("a74", "What else they found, what it told them, and whether it was worth it, the history does not say. It follows the mission to Hawaii. And then, as the important task of exploiting the intelligence began, the page goes white.",
       HIST(48, [[0.232, 0.798, 0.763, 0.815], [0.429, 0.814, 0.765, 0.83]], z=(1.5, 1.85), kb=[[1.5, 0.5, 0.78], [1.15, 0.5, 0.7]]),
       HIST(49, kb=[[1.0, 0.5, 0.3], [1.15, 0.5, 0.28]]), tail=1.0),

    # ================= FILE 04 · THE LEAK =================
    chap("FILE 04", "The Leak", id="ch4"),
    vo("a75", "The ship was back in Hawaii by mid-August. The Director of Central Intelligence, William Colby, wanted to go back for the rest. A second mission was planned. Code name, MATADOR.",
       PR("az_colby", "WILLIAM E. COLBY · DIRECTOR OF CENTRAL INTELLIGENCE 1973–76", tab="EXHIBIT 9", kb=[[1.0, 0.5, 0.45], [1.12, 0.5, 0.4]]),
       ROB(5, [[0.253, 0.216, 0.343, 0.229]], z=(1.9, 2.4), cx=0.3)),
    vo("a76", "But the secret was already leaking. And it started with a burglary. In June 1974, weeks before the lift, thieves broke into the Los Angeles headquarters of Hughes's Summa Corporation, and stole documents.",
       HIST(2, [[0.161, 0.554, 0.697, 0.57], [0.129, 0.569, 0.698, 0.585]], z=(1.6, 2.0))),
    vo("a77", "The C.I.A. feared that one of them was a memo to Howard Hughes about a plan to raise a Soviet submarine. To get it back, investigators had to be told why it mattered. And from there, the story reached reporters. The memo, by a later account, had probably never left the building.",
       HIST(2, [[0.129, 0.569, 0.698, 0.585]], kb=[[1.5, 0.5, 0.58], [1.8, 0.5, 0.62]]),
       ROB(4, [[0.098, 0.908, 0.79, 0.922]], z=(1.9, 2.3), cx=0.45, kb=[[1.9, 0.45, 0.86], [2.3, 0.45, 0.9]]), w=1),
    vo("a78", "For months, Colby went to editors in person and asked them to hold the story. On the seventh of February, 1975, in the Oval Office, he had to tell President Ford it hadn't worked.",
       P("az_colbynsc", [[1.05, 0.5, 0.45], [1.2, 0.5, 0.4]], grade="archive", credit="National Archives · Colby at a National Security Council meeting, 1975"),
       MEMO("02", 1, [[0.4141, 0.4078, 0.6413, 0.4224], [0.4219, 0.3332, 0.6823, 0.3473]], z=(1.4, 1.75))),
    vo("a79", "The note-taker wrote down his words. I hate to raise this, but the Los Angeles Times just asked whether we had raised a piece of a Soviet submarine.",
       MEMO("02", 2, [[0.1738, 0.1447, 0.7324, 0.1628], [0.1732, 0.1593, 0.7669, 0.1779]], z=(1.6, 2.0), at=0.15, d=0.35, stamps=[ST("CONFIDENTIAL", 0.05, 0.62, 0.06, rot=-6)])),
    vo("a80", "That same day, the Times put it on the front page. U.S. Reported After Russ Sub. It was garbled. It even placed the operation in the Atlantic. But it was out.",
       T(["U.S. REPORTED AFTER RUSS SUB", "LOS ANGELES TIMES · FEBRUARY 7, 1975"], credit="Headline as quoted by the CIA"),
       ROB(4, [[0.662, 0.38, 0.854, 0.393], [0.803, 0.586, 0.867, 0.599]], z=(1.7, 2.1), cx=0.72)),
    vo("a81", "For five more weeks, Colby held the line. Then the columnist Jack Anderson pieced the whole story together, turned down a personal appeal from Colby, and on the eighteenth of March, 1975, put it out on national television and radio.",
       ROB(4, [[0.587, 0.618, 0.759, 0.631], [0.584, 0.634, 0.791, 0.647]], z=(1.7, 2.1), cx=0.72),
       HIST(2, [[0.162, 0.475, 0.697, 0.491]], z=(1.6, 2.05))),
    vo("a82", "His reason. Navy experts have told us, he said, that the sunken sub contains no real secrets, and that the project, therefore, is a waste of the taxpayers' money.",
       ROB(5, [[0.271, 0.105, 0.477, 0.118], [0.118, 0.121, 0.477, 0.134], [0.118, 0.137, 0.491, 0.15], [0.118, 0.153, 0.3, 0.166]], z=(1.9, 2.4), cx=0.3, at=0.1, d=0.2),
       Q("Navy experts have told us that the sunken sub contains no real secrets...", "Jack Anderson, March 1975 · as quoted by the CIA")),
    vo("a83", "The next morning, the New York Times had it too, and the President's team met in the Cabinet Room. The Defense Secretary, James Schlesinger, sounded almost proud. This episode has been a major American accomplishment, he said. The operation is a marvel. Technically, and with maintaining secrecy.",
       MEMO("03", 1, [[0.4023, 0.3705, 0.6517, 0.3851]], z=(1.4, 1.7)),
       MEMO("03", 1, [[0.166, 0.4909, 0.8053, 0.5066], [0.166, 0.505, 0.806, 0.5237]], z=(1.6, 2.0), at=0.2, d=0.3, stamps=[ST("SECRET / NODIS", 0.05, 0.6, 0.06, rot=-6)])),
    vo("a84", "Schlesinger wanted to admit the bare facts. There is no plausible denial story, he said, so no comment will be taken as a confirmation. Colby disagreed. I go back to the U-2, he said. We should not put the Soviet Union under such pressure to respond.",
       MEMO("03", 1, [[0.168, 0.5665, 0.8053, 0.5817], [0.1673, 0.5822, 0.763, 0.5958], [0.168, 0.5968, 0.8118, 0.6114]], z=(1.6, 2.0), at=0.1, d=0.2),
       MEMO("03", 2, [[0.14, 0.1416, 0.748, 0.1583], [0.1393, 0.1568, 0.4264, 0.1724]], z=(1.6, 2.0), at=0.15, d=0.3)),
    vo("a85", "Colby won. Officially, the government said nothing. The Soviets didn't need to be told. They sent a ship to sit over the wreck. And with the cover blown, the White House cancelled MATADOR. Most of {K one twenty-nine|K-129} is still down there.",
       HIST(49, [[0.291, 0.429, 0.858, 0.453], [0.293, 0.445, 0.857, 0.466]], z=(1.6, 2.0)),
       RC(ocean=True, ll=SITE, span=[6, 1.5], coords="≈ 40°N · 180°", sensor="SOVIET NAVY · SITE WATCH", date="MAR 1975", label=RECON), tail=1.0),

    # ================= FILE 05 · NEITHER CONFIRM NOR DENY =================
    chap("FILE 05", "Neither Confirm Nor Deny", id="ch5"),
    vo("a86", "That silence produced the most famous sentence in American secrecy. A journalist named Harriet Ann Phillippi asked the C.I.A., under the Freedom of Information Act, for its records on the agency's efforts to keep the press from publishing the story.",
       DT(["PHILLIPPI v. CENTRAL INTELLIGENCE AGENCY", "U.S. Court of Appeals, D.C. Circuit · 546 F.2d 1009"],
          ["Appellant, a journalist, filed a Freedom of Information Act request", "for records relating to the CIA's reported attempts", "to persuade the media not to publicize the activities", "of the Hughes Glomar Explorer."],
          hl=[HL(1, 0.3, 0.3)], tab="FEDERAL COURT RECORD", credit="Summary of the request as described in Phillippi v. CIA (1976)")),
    vo("a87", "On the twenty-first of May, 1975, the agency wrote back. In the interest of national security, involvement by the U.S. Government in the activities which are the subject matter of your request can neither be confirmed nor denied.",
       DT(["CENTRAL INTELLIGENCE AGENCY", "21 May 1975 · reply to FOIA request"],
          ["Mr. Duckett has determined that, in the interest of national security,", "involvement by the U.S. Government in the activities", "which are the subject matter of your request", "can neither be confirmed nor denied."],
          hl=[HL(3, 0.55, 0.3)], stamps=[ST("DENIED", 0.8, 0.66, 0.7, rot=-9)], tab="CIA · FOIA", credit=COURT, sfx=[{"src": "type", "vol": 0.3}, {"src": "stamp", "at": 0.8, "vol": 0.55}], w=1.4)),
    vo("a88", "Phillippi sued. In November 1976, a federal appeals court in Washington sent the case back. The agency, the judges said, would have to explain in public why it could not even say whether such records existed. That kind of answer has been accepted by the courts ever since.",
       TL([["JUN 1974", "Summa break-in"], ["FEB 1975", "LA Times story"], ["MAR 1975", "Anderson broadcast"], ["MAY 1975", "\"neither confirmed nor denied\""], ["NOV 1976", "Phillippi v. CIA"]], focus=4),
       P("az_longbeach", [[1.25, 0.45, 0.35], [1.45, 0.45, 0.3]], credit="TedQuackenbush, CC BY-SA 3.0", grade="bw")),
    vo("a89", "Lawyers named it after the ship. The Glomar response. Agencies across the American government use it to this day. We can neither confirm, nor deny.",
       T(["THE \"GLOMAR RESPONSE\"", "WE CAN NEITHER CONFIRM NOR DENY"], sfx="tick"),
       PR("az_patch", "GLOMAR EXPLORER CREW PATCH · SUMMA CORPORATION · CIA MUSEUM", tab="EXHIBIT 10"), tail=0.8),
    vo("a90", "In Russia, the families had been told almost nothing. But in 1992, after the Soviet Union had collapsed, its director, Robert Gates, went to Moscow and handed President Boris Yeltsin a videotape. The burial of the six sailors, eighteen years before.",
       C(BUR, 90.0, credit=BURC + " · given to Russia, 1992", crop="600:440:20:20", grade="archive"),
       C(BUR, 690.0, credit=BURC, crop="600:440:20:20", grade="archive")),
    vo("a91", "And in 2010, after a request from the National Security Archive, the agency released its history of AZORIAN. Approved for release on the fourth of January. Fifty pages long. Eight of them withheld in full.",
       HIST(1, [[0.08, 0.066, 0.333, 0.081]], kb=[[1.0, 0.5, 0.42], [1.5, 0.35, 0.18]], at=0.4, d=0.3),
       FILES([f"PAGE {p}" for p in WHITE], 5, "AZORIAN HISTORY · 50 PAGES · 8 WITHHELD IN FULL"), w=1),
    vo("a92", "On its very first page, the history warns its own readers. It is still firm U.S. Government policy, it says, that nothing further about the project is to be said or acknowledged.",
       HIST(1, [[0.183, 0.365, 0.727, 0.38], [0.182, 0.377, 0.727, 0.393]], z=(1.6, 2.0), at=0.25, d=0.35)),
    vo("a93", "So what did America get? The history weighs it up. To evaluate Project AZORIAN, it says, one must consider not only the immediate intelligence gained. And there, the sentence runs into a white box.",
       HIST(49, [[0.286, 0.684, 0.64, 0.703]], kb=[[1.6, 0.55, 0.66], [2.3, 0.62, 0.7]], at=0.25, d=0.35), tail=1.5),
    vo("a94", "The Hughes Glomar Explorer went on to drill for oil and gas for years, doing at last the kind of work she had only pretended to do. And near forty degrees north, on the line where one day becomes the next, most of a Soviet submarine still lies on the floor of the Pacific, with the men who never came up.",
       P("az_ship", [[1.0, 0.5, 0.5], [1.15, 0.5, 0.5]], grade="cool", credit="U.S. Government"),
       RC(ocean=True, ll=SITE, span=[40, 2], coords="≈ 40°N · 180°", sensor="K-129 · 16,500 FT", date="TODAY", label=RECON), tail=2.5),
    end(["PROJECT AZORIAN",
         "Documents quoted: CIA, \"Project AZORIAN: The Story of the Hughes Glomar Explorer\" (released 2010, via the National Security Archive) · CIA Studies in Intelligence 56/1 (2012) · White House memoranda, Feb. 7 & Mar. 19, 1975 (Gerald R. Ford Library) · Phillippi v. CIA (1976)",
         "Photographs: CIA, U.S. Navy, U.S. Government, National Archives, NOAA (public domain) · Wikimedia Commons: TedQuackenbush (CC BY-SA 3.0), Tequask (CC BY-SA 4.0), KateK (CC BY-SA 3.0), Loco Steve (CC BY 2.0) · Burial film: CIA",
         "Music: Kevin MacLeod (incompetech.com), CC BY 3.0 · Sources for every fact are listed in the description"]),
    brand(),
]

# document ticker: number every document shot in order
DOCS = 0
for b in SEQ:
    for s in b.get("shots", []):
        if s["k"] == "dc_doc":
            DOCS += 1; s["cnt"] = DOCS
for b in SEQ:  # clip helper default label is REP only where set; drop None labels
    for s in b.get("shots", []):
        if "label" in s and s["label"] is None: s.pop("label")

MUSIC = [
    dict(at="open", until="a03", src="mu_drone_d", vol=0.5, fin=30),
    dict(at="a04", until="declass", src="mu_gathering_darkness", vol=0.28, fin=20),
    dict(at="declass", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="a09", until="a15", src="mu_interloper", vol=0.26),
    dict(at="a15", until="ch2", src="mu_echoes_of_time", vol=0.24),
    dict(at="a22", until="a32", src="mu_dark_walk", vol=0.24),
    dict(at="a32", until="a42", src="mu_long_note_two", vol=0.26),
    dict(at="a42", until="ch3", src="mu_phantom_from_space", vol=0.24),
    dict(at="a47", until="a54", src="mu_ossuary_air", vol=0.24),
    dict(at="a54", until="a60", src="mu_long_note_three", vol=0.26),
    dict(at="a60", until="a62", src="mu_drone_d", vol=0.42),
    dict(at="a62", until="a72", src="mu_darkest_child", vol=0.24),
    dict(at="a72", until="ch4", src="mu_heartbreaking", vol=0.28),
    dict(at="a75", until="a83", src="mu_ossuary_turn", vol=0.24),
    dict(at="a83", until="ch5", src="mu_dark_fog", vol=0.22),
    dict(at="a86", until="a93", src="mu_long_note_two", vol=0.22),
    dict(at="a93", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="a03", src="subhum", vol=0.22), dict(at="a60", src="subhum", vol=0.25), dict(at="a72", src="subhum", vol=0.2)]

write(__file__, "dc-azorian", "PROJECT AZORIAN", SEQ, MUSIC, sfx=SFX, docs_total=DOCS, case="AZORIAN")
print("document shots:", DOCS)
