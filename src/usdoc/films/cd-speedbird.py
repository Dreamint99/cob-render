"""COUNTDOWN · SPEEDBIRD 9 — British Airways Flight 9, 24 June 1982: the night a volcano stopped all four engines of a 747.
  python src/usdoc/films/cd-speedbird.py && python scripts/cd_make.py cd-speedbird [--no-vo] [--check]
Facts and their sources: cd-speedbird.facts.md · media licences: cd-speedbird.sources.md
"""
import sys; sys.path.insert(0, "src/countdown")
from cdlib import *

FID = "cd-speedbird"
JAVA = lambda cam, w=1, **k: MAP("java", cam, w, **k)
CC = lambda who, lic: f"{who} · {lic}"
CR_LHR = "G-BDXH at Heathrow · G B_NZ, CC BY-SA 2.0"
CR_CM = "G-BDXH, photographed in 2007 · Clive R Martin, CC BY-SA 4.0"
CR_KF = "G-BDXH, 2003 · Ken Fielding, CC BY-SA 3.0"
CR_BLADE = "Flight 9 engine parts, Auckland Museum · Nova13, CC BY-SA 3.0"
CR_GAL = "Galunggung, 1982 · R. Hadian, U.S. Geological Survey"
CR_ICAO = "ICAO Doc 9691, Manual on Volcanic Ash"

# places (lon, lat)
KUL, PER, HLP, JKT = [101.55, 3.13], [115.97, -31.94], [106.891, -6.266], [106.85, -6.2]
GAL, BDG, ENC, SEA = [108.058, -7.25], [107.61, -6.91], [106.8, -7.95], [106.75, -8.6]
ROUTE = [KUL, [104.2, -1.2], [106.6, -6.1], [106.8, -8.0], [109.5, -16.0], PER]

# ---- terrain cross-section along 106.95 E (SRTM 90 m), x = km north of 8.5 S, y = thousands of feet ----
_SRTM = [(-8.0, 0), (-7.452, 0), (-7.423, 22), (-7.394, 28), (-7.366, 127), (-7.337, 212), (-7.308, 171), (-7.279, 246), (-7.25, 185), (-7.221, 259), (-7.193, 528),
         (-7.164, 578), (-7.135, 678), (-7.106, 764), (-7.077, 868), (-7.048, 1023), (-7.02, 778), (-6.991, 612), (-6.962, 517), (-6.933, 582), (-6.904, 717),
         (-6.875, 912), (-6.847, 1162), (-6.818, 1392), (-6.789, 2354), (-6.76, 2604), (-6.731, 1436), (-6.702, 1044), (-6.674, 896), (-6.645, 1084), (-6.616, 966),
         (-6.587, 443), (-6.558, 291), (-6.529, 213), (-6.501, 206), (-6.472, 169), (-6.443, 96), (-6.414, 62), (-6.385, 73), (-6.356, 47), (-6.328, 46), (-6.299, 38), (-6.27, 28)]
TERR = [[round((la + 8.5) * 111, 1), round(m * 3.281 / 1000, 2)] for la, m in _SRTM]
XC = TERR[1][0]                     # the south coast on this line (~116 km)
XH = TERR[-1][0]                    # Halim (~247 km)
GROUND = [[0, 0]] + TERR + [[262, 0.03]]
LAND = dict(pts=[[XC - 1, 0]] + TERR[1:] + [[262, 0.03], [262, -2.5], [XC - 1, -2.5]], fill="rock", stroke="dim", sw=1)
SEAP = dict(pts=[[-30, 0], [XC, 0], [XC, -2.5], [-30, -2.5]], fill="water", op=0.75)
BANDS = [dict(y=11.5, label="11,500 FT · MINIMUM SAFE ALTITUDE OVER THE MOUNTAINS"), dict(y=37, label="37,000 FT"), dict(y=28, label="28,000 FT · HIGHEST RECOMMENDED RESTART ALTITUDE")]
GLIDE = [[-5, 37], [10, 36.6], [30, 33], [50, 25], [70, 19], [88, 15], [100, 13.2]]
AFTER = [[100, 13.2], [110, 14.4], [118, 15], [128, 13.4], [140, 12], [200, 12], [228, 7], [XH, 0.1]]
PIN_PEAK = dict(p=[193.4, 8.54], name="Highest ground on this line", sub="about 8,500 ft · Pangrango peak nearby 9,900 ft", at=0.25, up=True, side="l")
PIN_HLP = dict(p=[XH, 0], name="Halim · Jakarta", at=0.3, side="l")
PIN_COAST = dict(p=[XC, 0], name="South coast of Java", at=0.15)


def ENG(at, which=(4, 2, 1, 3), v0="RUNNING", v1="FLAMEOUT", step=0.09, **k):
    rows = []
    for n in (1, 2, 3, 4):
        i = which.index(n) if n in which else None
        rows.append([f"ENGINE {n} · RB211", v0, v1, at + i * step if i is not None else None, True])
    return BOARD("Speedbird 9 · engine status", rows, **k)


SEQ = [
    # ================= COLD OPEN =================
    hold(4.0, T(["24 JUNE 1982 · 20:43 LOCAL TIME", "37,000 FEET · SOUTH OF JAVA · BRITISH AIRWAYS FLIGHT 9"], sfx=[{"src": "subhum", "vol": 0.35}]), id="open", chapter="Cold open"),
    vo("c01", "Thirty-seven thousand feet above the Indian Ocean, at night. On the flight deck of a British Airways Boeing 747, the flight engineer is watching the engine gauges unwind.",
       P("stelmo_ws", [[1.05, 0.5, 0.5], [1.25, 0.5, 0.45]], grade="night", label=REP, credit="St. Elmo's fire on a windshield · BabyNuke, CC BY-SA 4.0"),
       P("ck_fe", [[1.05, 0.5, 0.5], [1.3, 0.45, 0.45]], grade="night", label=REP, credit="Boeing 747-200 flight engineer's panel · Leftright, public domain")),
    vo("c02", "One engine has already stopped. Now the second one goes. Then the third. Then the fourth. Inside a minute, all four engines are dead.",
       ENG(0.08, step=0.17, sub="Inside about a minute"), tail=0.9),
    vo("c03", "Two hundred and sixty-three people are on board. Nothing shows on the weather radar. There is just a glow around the windows, and a smell like sulphur.",
       P("stelmo_kc10", [[1.05, 0.5, 0.5], [1.22, 0.5, 0.45]], grade="night", label=REP, credit="St. Elmo's fire on a flight deck · U.S. Air Force, public domain"),
       S("people on board · 248 passengers, 15 crew", n=263, srcl="British Airways Flight 9")),
    vo("c04", "A 747 with no engines is a glider. A very heavy one. The crew work out they have about twenty-three minutes before they reach the water. And between them and the nearest runway is a wall of mountains.",
       GAUGE("Speedbird 9 · 20:43", [g("Altitude", 37000, 36000, "ft", mx=40000, danger=11500, below=True), g("Engines running", 4, 0, "of 4", mx=4, style="tank", danger=0.5, below=True, at=0.05, d=0.2), g("Time to the sea", 23, 23, "min", mx=30, note="the crew's estimate · 91 nautical miles")],
             src="Times and figures: Wikipedia / Tootell (1985); ICAO Doc 9691"),
       tail=0.6),
    vo("c05", "Nobody on that aircraft knows what has just happened to them. The answer was sitting a hundred miles away, in the dark.",
       P("galung_lt", [[1.05, 0.5, 0.5], [1.25, 0.5, 0.4]], grade="none", credit=CR_GAL), tail=1.4),
    hold(3.2, OPEN(), id="ident"),
    hold(7.5, dict(k="title", title="SPEEDBIRD 9", sub="The night all four engines stopped", sfx=[{"src": "boom_hit", "vol": 0.6, "at": 0.3}, {"src": "riser", "vol": 0.25, "at": 0}]), id="title"),

    # ================= CHAPTER 1 · CITY OF EDINBURGH =================
    card("Chapter One", "City of Edinburgh", id="ch1"),
    vo("b01", "British Airways Flight 9 was one of the longest routes in the world. London to Auckland, with stops on the way. Bombay. Kuala Lumpur. Perth. Melbourne. Its radio callsign was Speedbird 9.",
       JAVA([[110, -10, 14], [108, -12, 22]], pins=[dict(ll=KUL, name="Kuala Lumpur", at=0.15), dict(ll=JKT, name="Jakarta", at=0.35, side="l"), dict(ll=PER, name="Perth", at=0.7)],
            routes=[dict(pts=ROUTE, at=0.2, d=0.6)], labels=[dict(ll=[97.5, -14], text="Indian Ocean", at=0.3, size=22)], sfx="whoosh", w=1.3),
       P("bdxh_lhr", [[1.04, 0.5, 0.5], [1.18, 0.55, 0.5]], grade="archive", credit=CR_LHR)),
    vo("b02", "On the twenty-fourth of June, 1982, the aircraft on the route was a Boeing 747-236B, registration Golf Bravo Delta X-ray Hotel, named City of Edinburgh. It was just three years old. It had four Rolls-Royce RB211 engines.",
       P("bdxh_lhrc", [[1.05, 0.5, 0.5], [1.3, 0.7, 0.5]], grade="archive", credit=CR_LHR),
       DOC(["AIRCRAFT · BRITISH AIRWAYS FLIGHT 9", "24 JUNE 1982 · KUALA LUMPUR – PERTH"], ["TYPE:          BOEING 747-236B", "REGISTRATION:  G-BDXH", "NAME:          CITY OF EDINBURGH", "DELIVERED:     MARCH 1979", "ENGINES:       4 × ROLLS-ROYCE RB211", "ON BOARD:      248 PASSENGERS · 15 CREW"],
           hl=[dict(line=1, at=0.25, d=0.08), dict(line=4, at=0.55, d=0.08)], kb=[[1.0, 0.5, 0.35], [1.2, 0.5, 0.4]], credit="Summary card · sources in the description")),
    vo("b03", "A fresh flight crew joined in Kuala Lumpur for the leg south to Perth. Captain Eric Moody, forty-one. Senior First Officer Roger Greaves, thirty-two. And the Senior Engineer Officer, Barry Townley-Freeman, forty. Three men, a flight engineer's panel full of dials, and about five hours of night ahead of them.",
       P("ck_swiss1", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="bw", label=REP, credit="A 747 flight engineer at work, 1970s · Swissair / ETH-Bibliothek, CC BY-SA 4.0"),
       T(["CAPTAIN ERIC MOODY", "SENIOR FIRST OFFICER ROGER GREAVES", "SENIOR ENGINEER OFFICER BARRY TOWNLEY-FREEMAN"], sfx="tick"),
       P("ck_speyer", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.55]], grade="night", label=REP, credit="Boeing 747-200 flight deck · Snowdog, public domain")),
    vo("b03b", "Moody had wanted to fly since he was seven, watching the last flying boats at Southampton. He had learned to glide as a cadet, before he was old enough to drive. By 1982 he was a senior 747 captain. Nothing in his training had prepared him for what was about to happen, because nobody had ever seen it before.",
       P("bdxh_lhr", [[1.2, 0.35, 0.5], [1.4, 0.3, 0.5]], grade="archive", credit=CR_LHR),
       T(["CAPTAIN ERIC MOODY", "BOAC / BRITISH AIRWAYS PILOT SINCE THE 1960s"], sfx="tick")),
    vo("b04", "Two hundred and forty-eight passengers were on board. About a hundred of them were New Zealanders, heading home. Many were asleep by the time the 747 levelled off at thirty-seven thousand feet and settled in for the crossing.",
       P("bdxh_man", [[1.04, 0.5, 0.5], [1.16, 0.45, 0.5]], grade="archive", credit=CR_KF),
       S("New Zealanders on board, flying home", n=100, pre="about ", srcl="RNZ, 2022", size=150)),
    vo("b05", "The route took them south, across Java, and out over the Indian Ocean towards Australia. The weather that night was clear. The radar showed nothing.",
       JAVA([[106.5, -6.5, 70], [106.7, -7.6, 120]], pins=[dict(ll=JKT, name="Jakarta", at=0.1, side="l"), dict(ll=HLP, name="Halim airport", at=0.25)],
            routes=[dict(pts=ROUTE[1:5], at=0.15, d=0.7)], labels=[dict(ll=[106.0, -8.9], text="Indian Ocean", at=0.4, size=22), dict(ll=[107.6, -7.0], text="Java", at=0.3, size=24)], sfx="whoosh", w=1.2),
       P("java_lights", [[1.1, 0.5, 0.5], [1.3, 0.55, 0.55]], grade="none", label=REP, credit="Java at night, seen from the ISS · NASA, public domain")),
    vo("b06", "What it couldn't show was something about a hundred miles to the east. In the mountains of West Java, a volcano called Galunggung had been erupting, on and off, since April.",
       JAVA([[107.2, -7.0, 120], [107.8, -7.2, 200]], pins=[dict(ll=GAL, name="Galunggung", sub="erupting since 5 April 1982", at=0.3, red=True), dict(ll=JKT, name="Jakarta", at=0.1, side="l")], sfx="whoosh"),
       P("galung_usgs", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.5]], grade="archive", credit="Galunggung, August 1982 · Jack Lockwood, USGS"), tail=1.0),

    # ---- the encounter: clock starts ----
    vo("n01", "At about twenty to nine, local time, the crew had just made contact with air traffic control in Jakarta. Then the windscreen began to glow.",
       P("stelmo_ws", [[1.2, 0.5, 0.5], [1.4, 0.5, 0.48]], grade="night", label=REP, credit="St. Elmo's fire on a windshield · BabyNuke, CC BY-SA 4.0"), tail=0.6),
    vo("n02", "It looked like St. Elmo's fire, the static discharge pilots sometimes see near thunderstorms. Little sparks danced over the glass. It crept along the front edges of the engine housings. And from inside the engines, through the fan blades, came a strange light, like a searchlight shining out.",
       P("stelmo_kc10", [[1.1, 0.5, 0.5], [1.3, 0.55, 0.45]], grade="night", label=REP, credit="St. Elmo's fire · U.S. Air Force, public domain"),
       PDF("icao9691@2", [[1.3, 0.5, 0.31], [1.55, 0.5, 0.34]], hl=hl([0.118, 0.315, 0.882, 0.328], [0.118, 0.329, 0.882, 0.342], [0.118, 0.343, 0.882, 0.356], at=0.25, step=0.15), credit=CR_ICAO + " · Foreword", w=1.2),
       P("ba_gbdxm", [[1.1, 0.75, 0.6], [1.35, 0.78, 0.62]], grade="night", label=REP, credit="A British Airways 747-200 · Aero Icarus, CC BY-SA 2.0")),
    vo("n03", "But there were no storms on the radar. The crew switched on the engine anti-ice and the seat-belt signs, just in case.",
       P("ck_phbuk", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="night", label=REP, credit="747-200 flight deck, PH-BUK · Felix Stember, CC BY-SA 3.0")),
    vo("n04", "Captain Moody had stepped out to the lavatory. Coming back, he saw smoke drifting into the cabin through the vents in the floor. Some passengers smelled something like sulphur. In the cockpit, the crew noticed an acrid, electrical smell, and what looked like very fine dust in the air.",
       SPLIT([pan("ba_gbdxe", "The cabin", "20:41", "Smoke from the floor vents; a smell like sulphur", grade="night", rep=REP), pan("ck_speyer", "The flight deck", "20:41", "An acrid, electrical smell; a fine dust in the air", grade="night", rep=REP)], head="SAME MOMENT"),
       tail=0.5),
    vo("n05", "At about twenty forty-two, engine number four surged, and flamed out.",
       ENG(0.2, which=(4,), sub="Number four · the outer engine on the right wing"), tail=0.8),
    vo("n06", "The crew ran the drill and shut it down. It took them about thirty seconds. They had barely finished when engine number two surged too. Then number one. Then number three.",
       ENG(0.05, which=(4, 2, 1, 3), step=0.2), tail=0.6),
    vo("n07", "By the crew's own account, the flight engineer turned to the others and said the words that became the title of the book written about that night. All four engines have failed.",
       P("ck_fe", [[1.2, 0.5, 0.5], [1.5, 0.45, 0.45]], grade="night", label=REP, credit="747-200 flight engineer's panel · Leftright, public domain"), tail=0.8),
    hold(4.5, T(["20:43 LOCAL", "“ALL FOUR ENGINES HAVE FAILED.”"], sfx=[{"src": "hit", "vol": 0.35, "at": 0.1}]), id="h_allfour"),

    # ================= CHAPTER 2 · THE GLIDE =================
    card("Chapter Two", "Twenty-Three Minutes", id="ch2"),
    vo("g01", "A Boeing 747 doesn't fall out of the sky when its engines stop. It glides. From thirty-seven thousand feet, the crew worked out they had about twenty-three minutes in the air, and about ninety-one nautical miles of distance, before they ran out of height.",
       CHART("Speedbird 9 · altitude, if nothing restarts", [0, 26], [0, 40000], [dict(pts=[[2, 37000], [25, 0]], col="dim", unit="", label="the crew's estimate: 23 minutes", val=False, at=0.15, d=0.5, lin=True)],
             yt=[[0, "0"], [10000, "10,000 ft"], [20000, "20,000"], [30000, "30,000"], [37000, "37,000"]], xt=[[0, "20:40"], [2, "20:42"], [10, "20:50"], [20, "21:00"], [25, "21:05"]],
             lines=[dict(y=11500, label="11,500 ft · mountains of Java", at=0.55)], src="Reconstruction from the crew's estimate (Wikipedia / Tootell)", w=1.4),
       tail=0.4),
    vo("g02", "That sounds like a lot of time. It isn't. They were south of Java, over the Indian Ocean, heading away from land. The nearest big runway was at Halim, in Jakarta, back behind them. And to get there, they would have to cross the mountains along Java's south coast.",
       JAVA([[106.8, -7.2, 150], [106.9, -7.0, 190]], pins=[dict(ll=HLP, name="Halim · Jakarta", at=0.2), dict(ll=ENC, name="Speedbird 9", sub="approximate position", at=0.05, red=True, side="l")],
            areas=[dict(ll=[107.2, -7.0], r=0.35, at=0.5)], labels=[dict(ll=[107.25, -7.0], text="mountains", at=0.55, size=18), dict(ll=[106.6, -8.6], text="Indian Ocean", at=0.3, size=20)], sfx="whoosh", w=1.2),
       PROF([-20, -3, 265, 40], head="Java · south coast to Jakarta · cross-section", tag=RECON, vex=3.2, bg="sky", polys=[SEAP, LAND], bands=BANDS[:1],
            pins=[PIN_COAST, PIN_PEAK, PIN_HLP], drift=0.04)),
    vo("g03", "The lowest safe height for crossing those mountains was eleven and a half thousand feet. So the crew set themselves a limit. If they couldn't hold twelve thousand feet by the time they reached the coast, they would turn back out to sea, and try to put a 747 down on the water. At night. No 747 crew had ever done it.",
       PROF([-20, -3, 265, 40], head="The limit", tag=RECON, vex=3.2, bg="sky", polys=[SEAP, LAND], bands=[dict(y=12, label="12,000 FT · TURN-BACK LINE  ·  11,500 FT MINIMUM SAFE")],
            pins=[PIN_COAST, PIN_PEAK, PIN_HLP], cam=[[120, 18, 1.0], [150, 10, 1.6]], w=1.3),
       P("java_air124", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.6]], grade="night", label=REP, credit="Java's south coast · Jeromi Mikhael, CC0"),
       S("747 ditchings attempted before that night", n=0, srcl="Wikipedia / Tootell (1985)", size=150)),
    vo("g04", "They turned back toward Java, and started trying to restart the engines.",
       DEC("Decision point 1", "≈ 20:44", "Four engines out, south of Java, at night. Which way do they point the aircraft?", ["Hold the course, out over the open ocean", "Turn back toward Jakarta, and the mountains"], 1, note="They turned back toward land and began the restart drills."),
       tail=0.4),
    vo("g05", "At twenty forty-four, First Officer Greaves put out a mayday call. All four engines had failed.",
       P("halim", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="night", credit="Halim Perdanakusuma airport, Jakarta · Matobisar, CC BY-SA 4.0", label=REP), tail=0.3),
    vo("g06", "But that isn't what Jakarta heard. The radio was crackling with interference. The controller understood that Speedbird 9 had lost one engine, number four. It took the crew of a nearby Garuda Indonesia flight to relay the real message. The crew set their transponder to seven-seven-zero-zero, the code for an emergency. Even so, the controllers couldn't find them on radar.",
       SPLIT([pan("ck_phbuk", "Speedbird 9 · 37,000 ft", "20:44", "Mayday: all four engines failed", grade="night", rep=REP), pan("halim", "Jakarta Area Control", "20:44", "What it heard: one engine out, number four", grade="night", rep=REP)]),
       DOC(["SPEEDBIRD 9 · TRANSPONDER"], ["SQUAWK:   7700  (EMERGENCY)", "", "JAKARTA RADAR:   NO CONTACT", "MAYDAY RECEIVED AS:   ENGINE 4 FAILURE", "RELAYED BY:   A GARUDA INDONESIA FLIGHT"], hl=[dict(line=0, at=0.2, d=0.08), dict(line=2, at=0.45, d=0.08), dict(line=3, at=0.65, d=0.08)],
           kb=[[1.0, 0.5, 0.4], [1.2, 0.5, 0.45]], credit="Summary card · Wikipedia / Tootell (1985)")),
    vo("g07", "So the 747 was gliding through the dark, with a single generator and the batteries keeping the instruments alive. Down below was the ocean. Somewhere ahead were the mountains. And on the ground, nobody quite understood what was happening.",
       P("iss_java2", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.55]], grade="night", credit="Java from orbit · NASA, public domain", label=REP),
       GAUGE("Speedbird 9 · 20:45", [g("Altitude", 36000, 33000, "ft", mx=40000, danger=11500, below=True, lin=True), g("Engines running", 0, 0, "of 4", mx=4, style="tank", danger=0.5, below=True), g("Electrical generators", 1, 1, "of 4", mx=4, style="tank", note="plus the batteries")],
             src="Wikipedia / Tootell (1985)")),
    vo("g08", "The restart drill for an RB211 said not to try it above twenty-eight thousand feet. The air is too thin. The crew tried anyway, again and again, all the way down. Each attempt took time. Each one failed.",
       CHART("Altitude · restart attempts", [0, 26], [0, 40000], [dict(pts=[[2, 37000], [5, 33000], [7.5, 28000]], col="amber", unit=" ft", at=0.05, d=0.6, lin=True)],
             yt=[[0, "0"], [10000, "10,000"], [20000, "20,000"], [28000, "28,000"], [37000, "37,000"]], xt=[[0, "20:40"], [2, "20:42"], [6, "20:46"], [10, "20:50"], [20, "21:00"]],
             lines=[dict(y=28000, label="highest recommended restart altitude", col="amber", at=0.1), dict(y=11500, label="minimum safe altitude over Java", at=0.2)], src="Reconstruction · times and heights approximate", w=1.2),
       ENG(0.3, which=(), v0="FLAMEOUT", v1="FLAMEOUT", sub="Relight attempts · no response")),
    hold(3.0, P("ba_gbdxo", [[1.1, 0.5, 0.5], [1.25, 0.5, 0.5]], grade="night", label=REP, credit="A British Airways 747-200 · Ken Fielding, CC BY-SA 3.0", sfx=[{"src": "wind", "vol": 0.3}]), id="h_dark"),

    # ---- the cabin ----
    vo("g09", "In the cabin, the engines had gone quiet. Through the windows, passengers could see the engines lit up, as if they were on fire. The smoke was getting thicker. Then, with nothing left to keep the cabin pressurised, the oxygen masks dropped out of the ceiling.",
       P("ba_gbdxb", [[1.1, 0.3, 0.5], [1.3, 0.25, 0.5]], grade="night", label=REP, credit="A British Airways 747-200 · FotoNoir, CC BY-SA 2.0"),
       P("stelmo_ws", [[1.3, 0.55, 0.5], [1.5, 0.55, 0.5]], grade="night", label=REP, credit="BabyNuke, CC BY-SA 4.0")),
    vo("g10", "And then the captain came on the public address. Eric Moody's announcement is still quoted in aviation, word for word.",
       P("ck_swiss2", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="bw", label=REP, credit="Swissair / ETH-Bibliothek, CC BY-SA 4.0"), tail=0.5),
    hold(15.0, Q("Ladies and gentlemen, this is your captain speaking. We have a small problem. All four engines have stopped. We are doing our damnedest to get them going again. I trust you are not in too much distress.", "Captain Eric Moody · cabin announcement, 24 June 1982", size=54), id="h_pa"),
    vo("g11", "A small problem. One passenger, Betty Tootell, later remembered the darkness, the masks, the smoke, and the aircraft shuddering now and then. When a flight attendant asked if she was all right, she said she was fine. She wasn't. Some passengers prayed. One man took a photograph of his wife in her oxygen mask.",
       P("bdxh_bhx", [[1.04, 0.5, 0.5], [1.18, 0.4, 0.5]], grade="night", credit="G-BDXH in 2002 · Simon Butler, CC BY 2.0"),
       T(["BETTY TOOTELL, PASSENGER", "LATER WROTE THE BOOK “ALL FOUR ENGINES HAVE FAILED” (1985)"], sfx="tick")),

    vo("g11b", "Moody also asked for the senior cabin crew member to come up to the flight deck. Among crews, everyone knew what that meant. Get the cabin ready for an emergency landing. Or a landing on water. Down the aisles, the cabin crew began checking life jackets.",
       SPLIT([pan("ck_phbuk", "The flight deck", "20:47", "Restart drills · the ditching checklist", grade="night", rep=REP), pan("ba_gbdxb", "The cabin", "20:47", "Masks down · life jackets checked", grade="night", rep=REP)], head="SAME MOMENT"),
       tail=0.4),
    # ---- oxygen ----
    vo("g12", "Up front, there was a new problem. When First Officer Greaves pulled his oxygen mask on, it came apart. It was broken. And at that height, without oxygen, a pilot has only a short time before he can't think straight.",
       P("ck_phbuk", [[1.3, 0.4, 0.55], [1.5, 0.38, 0.6]], grade="night", label=REP, credit="Felix Stember, CC BY-SA 3.0"), tail=0.5),
    vo("g13", "So Moody pushed the nose down. Hard. The 747 went down at almost six thousand feet a minute, trading away the height they needed, to get to air that Greaves could breathe.",
       GAUGE("Speedbird 9 · the oxygen dive", [g("Rate of descent", 1500, 5900, "ft/min", mx=7000, danger=4000, at=0.1, d=0.4), g("Altitude", 30000, 21000, "ft", mx=40000, danger=11500, below=True, at=0.1, d=0.8, lin=True)],
             sub="Height they couldn't get back", src="Rate: Wikipedia / Tootell (1985) · altitudes approximate"),
       CHART("Altitude", [0, 26], [0, 40000], [dict(pts=[[2, 37000], [5, 33000], [7, 30000], [9, 21000], [11, 19000]], col="red", unit=" ft", at=0.05, d=0.8)],
             yt=[[0, "0"], [10000, "10,000"], [20000, "20,000"], [30000, "30,000"]], xt=[[0, "20:40"], [5, "20:45"], [10, "20:50"], [15, "20:55"]],
             lines=[dict(y=11500, label="minimum safe altitude over Java", at=0.1)], src="Reconstruction · times and heights approximate")),
    vo("g14", "Once the mask was fixed, he eased off again. But every thousand feet they lost was a thousand feet they would never get back. Without power, a glider only goes one way.",
       PROF([-20, -3, 265, 40], head="Height is time", tag=RECON, vex=3.2, bg="sky", polys=[SEAP, LAND], bands=BANDS, pins=[PIN_COAST, PIN_HLP],
            paths=[dict(pts=GLIDE, col="amber", w=3, at=0.05, d=0.85, head=True)], marker=dict(path=0, at=0.05, d=0.85, label="SPEEDBIRD 9"))),
    vo("g15", "The flight engineer worked through the relight procedure. Fuel. Ignition. Wait. Nothing. Again. Fuel. Ignition. Wait. Nothing. The altimeter kept unwinding. Twenty thousand. Eighteen. Sixteen.",
       GAUGE("Speedbird 9 · 20:52", [g("Altitude", 19000, 15500, "ft", mx=40000, danger=12000, below=True, lin=True, d=0.9), g("Engines running", 0, 0, "of 4", mx=4, style="tank", danger=0.5, below=True)],
             sub="Twelve thousand is the line", src="Altitudes approximate"),
       ENG(0.3, which=(), v0="NO RELIGHT", v1="NO RELIGHT", sub="Relight attempt after relight attempt")),
    vo("g16", "In the cockpit, the crew began preparing for a landing on water. Fourteen thousand feet. The coast was close now. So was the line they had drawn for themselves.",
       PROF([-20, -3, 265, 40], head="Fourteen thousand feet", tag=RECON, vex=3.2, bg="sky", polys=[SEAP, LAND], bands=[dict(y=12, label="12,000 FT · TURN BACK FOR THE SEA  ·  11,500 FT MINIMUM SAFE")], pins=[PIN_COAST],
            paths=[dict(pts=GLIDE, col="amber", w=3, at=0.0, d=0.6)], marker=dict(path=0, at=0.0, d=0.95, label="14,000 FT", lin=True), cam=[[60, 18, 1.4], [100, 13, 2.4]]),
       P("java_air117", [[1.04, 0.5, 0.5], [1.2, 0.6, 0.5]], grade="night", label=REP, credit="The coast of Java from the air · Jeromi Mikhael, CC0"), tail=0.5),
    vo("g17", "Thirteen and a half thousand.",
       DEC("Decision point 2", "≈ 20:55 · 13,500 FT", "Below twelve thousand feet, the mountains are out of reach. Keep trying, or turn south for the sea?", ["Turn now, and ditch a 747 in the ocean at night", "One more restart, down to the line"], 1,
           note="No airliner of this size had ever ditched. They kept trying."), tail=1.2),

    # ================= CHAPTER 3 · THIRTEEN THOUSAND FEET =================
    card("Chapter Three", "Thirteen Thousand Feet", id="ch3"),
    vo("r01", "And then, at about thirteen thousand feet, engine number four caught. It was four minutes to nine. The engine that had failed first, fourteen minutes earlier, was the first one to come back.",
       BOARD("Speedbird 9 · engine status", [["ENGINE 1 · RB211", "FLAMEOUT", "FLAMEOUT", None, False], ["ENGINE 2 · RB211", "FLAMEOUT", "FLAMEOUT", None, False], ["ENGINE 3 · RB211", "FLAMEOUT", "FLAMEOUT", None, False], ["ENGINE 4 · RB211", "FLAMEOUT", "RELIGHT", 0.25, False, "g"]], sub="20:56 local · about 13,000 ft"),
       tail=1.0),
    vo("r02", "Moody used it to slow the descent. Then number three came back. Then one, and two. Within a few minutes, Speedbird 9 had four engines again. The St. Elmo's fire was gone.",
       BOARD("Speedbird 9 · engine status", [["ENGINE 1 · RB211", "FLAMEOUT", "RELIGHT", 0.5, False, "g"], ["ENGINE 2 · RB211", "FLAMEOUT", "RELIGHT", 0.65, False, "g"], ["ENGINE 3 · RB211", "FLAMEOUT", "RELIGHT", 0.25, False, "g"], ["ENGINE 4 · RB211", "RELIGHT", "RUNNING", 0.1, False, "g"]]),
       CHART("Speedbird 9 · altitude", [0, 26], [0, 40000], [dict(pts=[[2, 37000], [5, 33000], [7, 30000], [9, 21000], [11, 19000], [14, 14500], [16, 13000], [17.5, 14400]], col="amber", unit=" ft", at=0.0, d=0.7)],
             yt=[[0, "0"], [10000, "10,000"], [20000, "20,000"], [30000, "30,000"], [37000, "37,000"]], xt=[[0, "20:40"], [2, "20:42"], [10, "20:50"], [16, "20:56"], [20, "21:00"]],
             lines=[dict(y=11500, label="minimum safe altitude over Java", at=0.1)], marks=[dict(x=2, label="no. 4 out", col="red", at=0.1), dict(x=16, label="no. 4 relights", col="green", at=0.6, dy=40)],
             src="Reconstruction · times from Wikipedia / Tootell; intermediate heights approximate")),
    vo("r03", "Inside the cabin, people heard the engines wind up again. The noise was the best thing they had ever heard.",
       P("bdxh_lhrc", [[1.3, 0.3, 0.5], [1.5, 0.25, 0.5]], grade="night", credit=CR_LHR), tail=0.6),
    vo("r04", "But they still had to get over the mountains. The crew climbed, aiming to clear them with room to spare. At around fifteen thousand feet, the glow came back on the windscreen.",
       PROF([-20, -3, 265, 40], head="Over the mountains", tag=RECON, vex=3.2, bg="sky", polys=[SEAP, LAND], bands=BANDS[:1], pins=[PIN_COAST, PIN_PEAK],
            paths=[dict(pts=GLIDE, col="dim", w=2, at=0.0, d=0.05), dict(pts=AFTER[:4], col="amber", w=3, at=0.05, d=0.6, head=True)], marker=dict(path=1, at=0.05, d=0.6, label="15,000 FT"), cam=[[110, 13, 2.0], [125, 13, 2.2]]),
       P("stelmo_ws", [[1.1, 0.5, 0.5], [1.3, 0.48, 0.5]], grade="night", label=REP, credit="BabyNuke, CC BY-SA 4.0")),
    vo("r05", "Engine number two began to surge, banging and shaking. The crew shut it down for good. And they went back down, out of whatever this was, and held twelve thousand feet. Five hundred feet above the minimum. On three engines.",
       BOARD("Speedbird 9 · engine status", [["ENGINE 1 · RB211", "RUNNING", "RUNNING", None, False, "g"], ["ENGINE 2 · RB211", "RUNNING", "SURGE · SHUT DOWN", 0.25, True], ["ENGINE 3 · RB211", "RUNNING", "RUNNING", None, False, "g"], ["ENGINE 4 · RB211", "RUNNING", "RUNNING", None, False, "g"]]),
       DEC("Decision point 3", "≈ 21:00", "The glow is back and number two is surging. Climb on for more margin, or go back down?", ["Keep climbing, through the glow", "Shut down number two, descend, hold 12,000 ft on three"], 1)),
    vo("r06", "Twelve thousand feet over ground that rises to nearly ten thousand. In the dark. On instruments. They crossed the mountains of West Java and headed for Jakarta.",
       PROF([-20, -3, 265, 40], head="Twelve thousand feet", tag=RECON, vex=3.2, bg="sky", polys=[SEAP, LAND], bands=[dict(y=12, label="12,000 FT HELD  ·  11,500 FT MINIMUM SAFE")], pins=[PIN_PEAK, PIN_HLP],
            paths=[dict(pts=AFTER[3:], col="amber", w=3, at=0.05, d=0.8, head=True)], marker=dict(path=0, at=0.05, d=0.8, label="3 ENGINES"), cam=[[140, 10, 1.6], [220, 7, 1.6]], w=1.3),
       P("gede_aerial", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="night", credit="Mount Gede-Pangrango · Afrogindahood, CC BY-SA 4.0")),
    hold(3.5, P("java_air81", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="night", label=REP, credit="West Java from the air · Jeromi Mikhael, CC0", sfx=[{"src": "wind", "vol": 0.25}]), id="h_mtn"),

    # ---- the approach ----
    vo("a01", "Jakarta was reporting good visibility. But as the lights of the city came up, the pilots found they could barely see out. The windscreen in front of them had gone almost completely opaque, as if it had been frosted.",
       P("halim2", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="night", label=REP, credit="Halim Perdanakusuma airport · Erlyndita Setyawardani, CC BY-SA 4.0"),
       P("stelmo_ws", [[1.5, 0.5, 0.5], [1.7, 0.5, 0.5]], grade="grayscale(1) blur(6px) brightness(0.7)", label=REP, credit="BabyNuke, CC BY-SA 4.0")),
    vo("a02", "There was one small strip near the edge that was still clear. About two inches wide, by one account. That was the only way he could see the runway lights.",
       PDF("icao9691@2", [[1.3, 0.5, 0.34], [1.55, 0.5, 0.37]], hl=hl([0.118, 0.343, 0.882, 0.356], [0.118, 0.357, 0.882, 0.370], [0.118, 0.370, 0.52, 0.384], at=0.2, step=0.15), credit=CR_ICAO + " · Foreword"), tail=0.4),
    vo("a03", "And there was more. The instrument landing system at Halim normally gives a pilot two things: a beam that lines him up with the runway, and a glide slope that brings him down at the right angle. That night, the glide slope wasn't working.",
       GAUGE("Halim · runway approach aids", [g("Localizer", 1, 1, "on", mx=1, style="tank", note="left–right guidance"), g("Glide slope", 1, 0, "on", mx=1, style="tank", danger=0.5, below=True, at=0.4, d=0.1, note="up–down guidance · not working")],
             src="Wikipedia / Mentour Pilot (2022)")),
    vo("a04", "So Roger Greaves built one by hand. He watched the distance to the runway, and called out the height they should be at, mile after mile, while Moody flew. The landing lights didn't seem to be working either. The ash had sandblasted their covers.",
       PROF([0, -1, 40, 4], head="Building a glide slope by hand", tag=RECON, vex=4, bg="dark", polys=[dict(pts=[[30, 0], [40, 0], [40, -0.3], [30, -0.3]], fill="metal")],
            paths=[dict(pts=[[0, 3.0], [10, 2.25], [20, 1.5], [30, 0.75], [38, 0.15]], col="dim", w=2, dash="8 10", at=0.0, d=0.1), dict(pts=[[0, 3.0], [10, 2.3], [20, 1.48], [30, 0.78], [38, 0.18]], col="amber", w=3, at=0.1, d=0.8, head=True)],
            pins=[dict(p=[10, 2.3], name="Distance → height", sub="called out", at=0.25, up=True), dict(p=[20, 1.48], name="Distance → height", at=0.45, up=True), dict(p=[30, 0.78], name="Distance → height", at=0.65, up=True), dict(p=[38, 0], name="Runway", at=0.1, side="l")],
            bands=[dict(y=0, label="RUNWAY LEVEL")], w=1.3),
       P("halim", [[1.15, 0.5, 0.5], [1.35, 0.5, 0.5]], grade="night", label=REP, credit="Matobisar, CC BY-SA 4.0")),
    vo("a05", "They came down the approach, through that one clear strip of glass, and put the 747 on the runway at Halim. On three engines. Nobody was hurt.",
       P("halim2", [[1.2, 0.5, 0.5], [1.4, 0.5, 0.5]], grade="night", label=REP, credit="Erlyndita Setyawardani, CC BY-SA 4.0"),
       P("bdxh_2", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="night", credit=CR_CM)),
    vo("a06", "Then they found they couldn't taxi. The floodlights on the apron lit up the scratched windscreen like frosted glass. The crew stopped where they were, and waited to be towed.",
       P("bdxh_3", [[1.04, 0.5, 0.5], [1.2, 0.45, 0.5]], grade="night", credit=CR_CM), tail=1.0),
    vo("a06b", "The passengers were taken to hotels in Jakarta. Some spent the next days sightseeing. In the cockpit, the crew were still trying to understand what had just happened. They had done everything right, and they had no idea why the engines had stopped.",
       P("bdxh_lhrc", [[1.2, 0.5, 0.5], [1.4, 0.5, 0.5]], grade="night", credit=CR_LHR), tail=0.6),
    hold(4.0, T(["SPEEDBIRD 9 · ON THE GROUND", "263 ON BOARD · NO INJURIES"], sfx=[{"src": "hit", "vol": 0.3, "at": 0.1}]), id="h_safe"),

    # ================= CHAPTER 4 · THE CLOUD =================
    card("Chapter Four", "The Cloud", id="ch4"),
    vo("v01", "In daylight, the aircraft told its own story. The front edges of the wings, the engine intakes, the nose, the cockpit windows. All of it looked sandblasted.",
       P("bdxh_3", [[1.04, 0.4, 0.5], [1.25, 0.35, 0.5]], grade="archive", credit=CR_CM),
       PDF("icao9691@2", [[1.3, 0.5, 0.23], [1.55, 0.5, 0.26]], hl=hl([0.118, 0.245, 0.882, 0.258], [0.118, 0.259, 0.882, 0.272], [0.118, 0.273, 0.873, 0.286], at=0.2, step=0.15), credit=CR_ICAO + " · Foreword")),
    vo("v02", "Inside the engines, there was no mechanical damage, and nothing wrong with the fuel. But on the blades and vanes at the hot end of each engine, inspectors found heavy deposits of something hard and glassy.",
       P("blades", [[1.04, 0.5, 0.5], [1.3, 0.5, 0.5]], grade="archive", credit=CR_BLADE),
       P("blades", [[1.4, 0.4, 0.45], [1.7, 0.38, 0.45]], grade="archive", credit=CR_BLADE)),
    vo("v03", "It was rock. Melted rock. Speedbird 9 had flown into the ash cloud of Galunggung, the volcano about a hundred miles away.",
       P("galung_lt", [[1.04, 0.5, 0.5], [1.3, 0.55, 0.45]], grade="none", credit=CR_GAL), tail=0.6),
    vo("v04", "Galunggung had been quiet for about a century before 1982. That spring it came back to life. By mid-July it had erupted thirteen times. Ninety thousand people were moved out of the area. Ash fell as far away as Jakarta. On the night of the twenty-fourth of June, the ash went more than sixteen kilometres into the sky. Flight 9 met it about a hundred and fifty kilometres from the volcano.",
       JAVA([[107.4, -7.4, 150], [107.4, -7.6, 160]], pins=[dict(ll=GAL, name="Galunggung", sub="2,168 m", at=0.05, red=True), dict(ll=HLP, name="Halim · Jakarta", at=0.2, side="l"), dict(ll=ENC, name="The encounter", sub="about 150 km downwind", at=0.6, side="l")],
            areas=[dict(ll=[107.4, -7.6], r=0.75, at=0.4, red=True)], routes=[dict(pts=[GAL, ENC], at=0.45, d=0.3, red=True)], sfx="whoosh", w=1.3),
       P("galung_lahar", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="archive", credit="Lahar at Galunggung · Robin Holcomb, USGS"),
       S("people evacuated around Galunggung by July 1982", n=90000, srcl="UPI, 14 July 1982")),
    vo("v05", "Why didn't the radar see it? Because weather radar looks for water. A volcanic ash cloud is dry. At night, from the cockpit, it looked like nothing at all.",
       P("raung_modis", [[1.04, 0.5, 0.5], [1.25, 0.55, 0.45]], grade="none", credit="Ash plume over Java (Raung, 2015) · NASA MODIS, public domain", label=REP)),
    vo("v06", "And why did the engines stop? Volcanic ash is mostly tiny shards of glassy rock. That glass melts at around eleven hundred degrees Celsius. A jet engine running at normal power is hotter than that, about fourteen hundred. So the ash melted inside the engines, and stuck to the turbine like glaze on pottery, choking the flow until the engines surged and went out.",
       GAUGE("Inside the hot section", [g("Ash melts", 1100, 1100, "°C", mx=1600), g("Engine at normal thrust", 0, 1400, "°C", mx=1600, danger=1100, at=0.25, d=0.4)], src=CR_ICAO + ", §4.2"),
       PROF([0, 0, 100, 40], head="RB211 · how the ash stops an engine", tag=RECON, bg="dark",
            polys=[dict(pts=[[5, 14], [30, 18], [70, 16], [95, 14], [95, 26], [70, 24], [30, 22], [5, 26]], fill="metal", op=0.7), dict(pts=[[55, 16.5], [72, 16], [72, 24], [55, 23.5]], fill="hot", at=0.2, d=0.2)],
            pins=[dict(p=[10, 26], name="Fan · ash goes in", at=0.1, up=True), dict(p=[62, 24], name="Combustion · 1,400 °C", sub="the glass melts", at=0.35, up=True, col="red"), dict(p=[80, 14], name="Turbine", sub="melted ash fuses on the vanes", at=0.6)],
            paths=[dict(pts=[[0, 20], [40, 20], [70, 20], [100, 20]], col="dim", w=2, dash="4 8", at=0.05, d=0.7)], w=1.2)),
    vo("v07", "So how did they restart? Gliding down, the 747 had dropped out of the ash and into clean air. With the engines cold, the glassy crust went brittle. When they tried again, some of it cracked and broke away. Enough to let number four breathe.",
       PROF([-20, -3, 265, 40], head="Out of the cloud", tag=RECON, vex=3.2, bg="sky", polys=[dict(pts=[[-20, 40], [140, 40], [140, 17], [-20, 20]], fill="#6b6257", op=0.22), SEAP, LAND], bands=BANDS[:1],
            paths=[dict(pts=GLIDE, col="amber", w=3, at=0.05, d=0.8, head=True)], pins=[dict(p=[20, 30], name="Ash cloud", sub="extent approximate", at=0.1)], marker=dict(path=0, at=0.05, d=0.8, label="SPEEDBIRD 9"))),
    vo("v07b", "Inspectors found the signs all through the engines. The compressor blades were worn down at the tips, as if someone had taken sandpaper to them. That kind of damage doesn't heal. Engines one, two and three were replaced in Jakarta. Number four was replaced in London. Even the fuel tanks had to be cleaned of ash.",
       P("blades", [[1.2, 0.6, 0.55], [1.5, 0.62, 0.6]], grade="archive", credit=CR_BLADE),
       BOARD("G-BDXH · after Jakarta", [["ENGINES 1, 2, 3", "ASH DAMAGE", "REPLACED · JAKARTA", 0.2, False, "g"], ["ENGINE 4", "ASH DAMAGE", "REPLACED · LONDON", 0.35, False, "g"], ["WINDSCREEN", "OPAQUE", "REPLACED", 0.5, False, "g"], ["FUEL TANKS", "ASH", "CLEANED", 0.65, False, "g"]], src="Wikipedia / Tootell (1985)")),
    vo("v08", "None of this was a secret. Galunggung had been erupting for weeks. Back in April, an Indonesian airliner, a Garuda DC-9, had already run into its ash. But there was no system for turning an eruption into a warning for pilots. And after Speedbird 9, the air routes over West Java stayed open.",
       P("galung_82", [[1.04, 0.5, 0.45], [1.15, 0.5, 0.4]], grade="archive", credit="Galunggung, 1982 · public domain", fit="print"),
       TL([["5 APR", "Galunggung erupts · Garuda DC-9 meets ash"], ["17 MAY", "Eruption"], ["24 JUN", "Speedbird 9"], ["14 JUL", "?"]], 2, w=0.9), tail=0.6),

    # ---- the second 747 ----
    vo("s01", "Less than three weeks later, it happened again.",
       TL([["5 APR", "Galunggung erupts"], ["17 MAY", "Eruption"], ["24 JUN", "Speedbird 9"], ["14 JUL", "Singapore Airlines 747"]], 3), tail=0.6),
    vo("s02", "In the early hours of the fourteenth of July, a Singapore Airlines 747, bound for Melbourne, flew into a Galunggung ash plume about seven miles high. About two hours after an eruption. Two hundred and thirty people were on board.",
       JAVA([[107.4, -7.2, 120], [107.4, -7.3, 130]], pins=[dict(ll=GAL, name="Galunggung", sub="erupting again", at=0.1, red=True), dict(ll=HLP, name="Halim · Jakarta", at=0.3, side="l")], areas=[dict(ll=[107.6, -7.3], r=0.6, at=0.2, red=True)], sfx="whoosh"),
       S("people on board the Singapore Airlines 747", n=230, srcl="UPI, 14 July 1982")),
    vo("s03", "According to its captain, three of the four engines stalled. The jet dropped eight thousand feet before one restarted. It landed at Halim, the same airport, on two engines. Again, nobody was hurt. And again, the warning never reached the controllers. They told reporters they had no report of an eruption.",
       BOARD("Singapore Airlines 747 · 14 July 1982", [["ENGINE 1", "RUNNING", "STALLED", 0.15, True], ["ENGINE 2", "RUNNING", "STALLED", 0.25, True], ["ENGINE 3", "RUNNING", "STALLED", 0.35, True], ["ENGINE 4", "RUNNING", "RUNNING", None, False, "g"], ["ALTITUDE LOST", "—", "8,000 FT", 0.55, True]],
             sub="As reported by its captain to UPI · ICAO's manual says two engines", src="UPI, 14 July 1982"),
       DOC(["UPI · 14 JULY 1982"], ["SINGAPORE AIRLINES 747 · SINGAPORE – MELBOURNE", "ASH PLUME ABOUT 7 MILES HIGH", "THREE OF FOUR ENGINES STALLED (CAPT. NICHOLAS EVANS)", "DROPPED 8,000 FT BEFORE A RESTART", "LANDED AT HALIM ON TWO ENGINES · NO INJURIES", "CONTROLLERS: NO REPORT OF THE ERUPTION"],
           hl=[dict(line=2, at=0.3, d=0.08), dict(line=5, at=0.65, d=0.08)], kb=[[1.0, 0.5, 0.35], [1.2, 0.5, 0.42]], credit="Summary card · UPI archive")),
    vo("s04", "Two jumbo jets, the same volcano, three weeks apart. After the second one, Indonesia closed the airspace around Galunggung and moved the air routes. The question now was how to stop it happening anywhere else.",
       P("galung_lt", [[1.2, 0.5, 0.4], [1.45, 0.5, 0.35]], grade="none", credit=CR_GAL), tail=1.0),

    # ================= CHAPTER 5 · THE WATCH =================
    card("Chapter Five", "The Watch", id="ch5"),
    vo("w01", "The International Civil Aviation Organization moved fast, by its standards. First came interim guidance: how to pass news of an eruption to pilots, and how to send aircraft around the ash. Then came the formal rules, adopted in March 1987. They became the framework for something called the International Airways Volcano Watch.",
       PDF("icao9691@2", [[1.3, 0.5, 0.63], [1.55, 0.5, 0.66]], hl=hl([0.118, 0.621, 0.883, 0.635], [0.118, 0.635, 0.882, 0.649], [0.118, 0.677, 0.882, 0.690], [0.118, 0.691, 0.463, 0.704], at=0.15, step=0.15), credit=CR_ICAO + " · Foreword"),
       TL([["1982", "Galunggung · two 747s"], ["1987", "ICAO rules adopted"], ["1989", "KLM 867"], ["1991", "Pinatubo"], ["1998", "VAACs in ICAO rules"]], 1)),
    vo("w02", "It was still being built when the next one came. In December 1989, a KLM 747 with two hundred and thirty-one passengers flew into ash from Redoubt volcano in Alaska. All four engines failed. It fell from nearly twenty-eight thousand feet to about thirteen thousand before the crew got them running again. The repairs cost eighty million dollars.",
       P("redoubt", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="none", credit="Redoubt Volcano erupting, 1990 · R. Clucas, USGS"),
       CHART("KLM 867 · 15 December 1989", [0, 6], [10000, 30000], [dict(pts=[[0, 27900], [5, 13300]], col="red", unit=" ft", at=0.1, d=0.7)], yt=[[13300, "13,300"], [20000, "20,000"], [27900, "27,900"]], xt=[[0, "flameout"], [5, "≈ 5 min"]],
             src="USGS Fact Sheet 030-97", sub="Four engines out over the Talkeetna Mountains"), tail=0.3),
    vo("w03", "In 1991, the ash cloud from Pinatubo in the Philippines crossed more than five thousand miles in under three days, and damaged more than twenty aircraft. By the late 1990s, the U.S. Geological Survey counted eighty encounters between jets and volcanic ash since 1980.",
       P("pinatubo", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.4]], grade="none", credit="Pinatubo, 12 June 1991 · Dave Harlow, USGS"),
       S("jet aircraft encounters with volcanic ash, 1980 – 1997", n=80, srcl="USGS Fact Sheet 030-97")),
    vo("w03b", "In all of those encounters, nobody died. That's partly luck. The ash melts and blocks an engine, but the cooling air can crack it free. Each time, the crew had enough height to fall out of the cloud first.",
       S("deaths in jet encounters with volcanic ash, to the late 1990s", n=0, srcl="USGS Fact Sheet 030-97", size=150), tail=0.5),
    vo("w04", "The answer was a network. Nine Volcanic Ash Advisory Centres, run by weather services in eight countries, watching the whole planet around the clock. From Darwin to London, Anchorage to Buenos Aires. When a volcano erupts, they track the cloud by satellite, forecast where it will drift, and tell the people who issue warnings to pilots.",
       MAP("world", [[60, 10, 4.6], [80, 5, 5.2]], pins=[dict(ll=[-149.9, 61.2], name="Anchorage", at=0.05), dict(ll=[-73.6, 45.5], name="Montreal", at=0.1), dict(ll=[-77.0, 38.9], name="Washington", at=0.15, side="l"),
            dict(ll=[-58.4, -34.6], name="Buenos Aires", at=0.2), dict(ll=[-0.1, 51.5], name="London", at=0.25, side="l"), dict(ll=[1.44, 43.6], name="Toulouse", at=0.3), dict(ll=[139.7, 35.7], name="Tokyo", at=0.35),
            dict(ll=[130.8, -12.5], name="Darwin", at=0.4, red=True), dict(ll=[174.8, -41.3], name="Wellington", at=0.45, side="l")], areas=[dict(ll=GAL, r=3, at=0.5, red=True)], sfx="whoosh", w=1.3),
       S("Volcanic Ash Advisory Centres · eight countries · 24 hours a day", n=9, srcl="ICAO Doc 9691")),
    vo("w05", "Their job was written into the international rules in 1998. Pilots are now trained for the signs that Moody's crew had no name for. The glow on the windscreen. The smell of sulphur. The smoke. And in 2010, when an Icelandic volcano spread ash over Europe, much of the continent's airspace was shut down.",
       PDF("icao9691@3", [[1.3, 0.5, 0.2], [1.55, 0.5, 0.22]], hl=hl([0.118, 0.203, 0.883, 0.216], [0.118, 0.217, 0.882, 0.230], [0.118, 0.231, 0.687, 0.244], at=0.2, step=0.15), credit=CR_ICAO + " · Foreword"),
       P("eyja16", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="none", credit="Eyjafjallajökull ash plume, 16 April 2010 · NASA, public domain")),

    vo("w05b", "ICAO's own manual admits the system's weak point. It depends on a chain of people: volcano watchers, weather offices, air traffic controllers. Eruptions are rare in any one country, so the procedures can sit unused for years. In 1982, that chain didn't exist. On the night of June the twenty-fourth, it was just a glow on the windscreen, and three men working it out for themselves.",
       PDF("icao9691@3", [[1.3, 0.5, 0.4], [1.55, 0.5, 0.43]], hl=hl([0.118, 0.384, 0.882, 0.397], [0.118, 0.398, 0.883, 0.411], [0.118, 0.440, 0.883, 0.453], [0.118, 0.454, 0.882, 0.467], at=0.2, step=0.15), credit=CR_ICAO + " · Foreword"),
       P("ck_speyer", [[1.1, 0.5, 0.5], [1.3, 0.5, 0.45]], grade="night", label=REP, credit="Snowdog, public domain")),
    # ---- after ----
    vo("x01", "Eric Moody received the Queen's Commendation for Valuable Service in the Air. So did the cabin manager, Graham Skinner. The passengers and crew started a club, and named it the Galunggung Gliding Club. They met for reunions for years.",
       P("bdxh_lhr", [[1.04, 0.5, 0.5], [1.2, 0.6, 0.5]], grade="archive", credit=CR_LHR),
       T(["THE GALUNGGUNG GLIDING CLUB", "PASSENGERS AND CREW OF SPEEDBIRD 9"], sfx="tick")),
    vo("x02", "City of Edinburgh got new engines and a new windscreen, and flew on for another twenty years. It was broken up at Bournemouth in 2009. Its cockpit survives, in a museum in South Wales. Eric Moody retired in 1996, with more than seventeen thousand hours in the air. He died in March 2024. He was eighty-two.",
       P("bdxh_man", [[1.15, 0.6, 0.5], [1.3, 0.62, 0.5]], grade="archive", credit=CR_KF),
       P("bdxh_4", [[1.04, 0.5, 0.5], [1.18, 0.6, 0.5]], grade="archive", credit=CR_CM),
       P("bdxh_scrap", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.5]], grade="archive", credit="G-BDXH being scrapped, Bournemouth · GLakin, CC BY-SA 4.0")),
    vo("x03", "For a quarter of an hour, over the dark sea south of Java, a planeload of people waited for an answer nobody on board could give them. Today, there is a watch on every volcano that could do it again.",
       P("stelmo_ws", [[1.04, 0.5, 0.5], [1.3, 0.5, 0.45]], grade="night", label=REP, credit="BabyNuke, CC BY-SA 4.0"),
       P("galung_sun", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="cool", credit="Galunggung today · Ocyid X, CC BY-SA 4.0")),
    vo("x04", "It began with four words on a flight engineer's panel. And a captain who called it a small problem.",
       P("ck_fe", [[1.04, 0.5, 0.5], [1.4, 0.45, 0.45]], grade="night", label=REP, credit="Leftright, public domain"), tail=2.5),
    hold(9.0, dict(k="end", lines=["SPEEDBIRD 9", "Records: ICAO Doc 9691 · USGS Fact Sheet 030-97 · Smithsonian Global Volcanism Program · UPI (1982) · Tootell, All Four Engines Have Failed (1985)",
                                   "Photos: USGS, NASA, U.S. Air Force, Wikimedia Commons contributors (CC BY / CC BY-SA, credited on screen) · Terrain: SRTM / NASA",
                                   "Music: Kevin MacLeod (incompetech.com), CC BY 3.0 · Sources for every fact are listed in the description"]), id="end"),
    hold(6.0, dict(k="brand", sub="Secret cases. Hidden truths.", sfx=[{"src": "boom1_far", "vol": 0.35, "at": 0.3}]), id="brand"),
]

MUSIC = [
    dict(at="open", until="ident", src="mu_drone_d", vol=0.45, fin=20),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="b01", until="n01", src="mu_echoes_of_time", vol=0.22),
    dict(at="n01", until="h_allfour", src="mu_gathering_darkness", vol=0.24),
    dict(at="g01", until="h_dark", src="mu_static_motion", vol=0.22),
    dict(at="g09", until="h_pa", src="mu_long_note_two", vol=0.22),
    dict(at="g11", until="ch3", src="mu_unseen_horrors", vol=0.22),
    dict(at="r01", until="h_mtn", src="mu_lightless_dawn", vol=0.26),
    dict(at="a01", until="ch4", src="mu_phantom_from_space", vol=0.22),
    dict(at="v01", until="s01", src="mu_dark_walk", vol=0.22),
    dict(at="s01", until="ch5", src="mu_ossuary_turn", vol=0.22),
    dict(at="w01", until="x01", src="mu_echoes_of_time", vol=0.22),
    dict(at="x01", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="c02", src="static", vol=0.15), dict(at="n05", src="subhum", vol=0.25), dict(at="g05", src="static", vol=0.25), dict(at="g06", src="static", vol=0.18),
       dict(at="g09", src="cabin", vol=0.2), dict(at="r01", src="swell", vol=0.25), dict(at="a05", src="hit", vol=0.25), dict(at="x04", src="subhum", vol=0.22)]

L = dict(fmt="hms", label="Java local time · reconstructed")
CLK = [("open", hms(20, 43, 5), L), ("c03", hms(20, 43, 40)), ("ident", None),
       ("n01", hms(20, 40, 0), L), ("n04", hms(20, 41, 0)), ("n05", hms(20, 42, 0)), ("n06", hms(20, 42, 10)), ("n07", hms(20, 43, 20)), ("ch2", None),
       ("g01", hms(20, 43, 30), L), ("g05", hms(20, 44, 0)), ("g07", hms(20, 44, 50)), ("g09", hms(20, 46, 30)), ("g12", hms(20, 48, 0)), ("g14", hms(20, 50, 0)),
       ("g15", hms(20, 51, 30)), ("g16", hms(20, 54, 0)), ("g17", hms(20, 55, 20)), ("ch3", None),
       ("r01", hms(20, 56, 0), dict(fmt="hms", label="Java local time")), ("r02", hms(20, 56, 30)), ("r04", hms(20, 58, 0), dict(fmt="hms", label="Java local time · approximate")), ("r06", hms(21, 1, 0)), ("a01", None)]
TLB = dict(a=hms(20, 40), b=hms(21, 2), l0="20:40", l1="21:02",
           marks=[[hms(20, 42), "No. 4 out", True], [hms(20, 43, 20), "All four out", True], [hms(20, 44), "Mayday"], [hms(20, 48), "Oxygen dive"], [hms(20, 55, 20), "Ditch or continue", True], [hms(20, 56), "No. 4 relights"], [hms(20, 59, 30), "No. 2 shut down", True]])

save(f"src/usdoc/films/{FID}.py", FID, "SPEEDBIRD 9", SEQ, MUSIC, SFX, clock=CLK, tl=TLB)
