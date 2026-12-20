"""COUNTDOWN · MACONDO — Deepwater Horizon, April 20, 2010, and the 87 days to stop the well. Writes cd-deepwater.json.
  python src/usdoc/films/cd-deepwater.py && python scripts/cd_make.py cd-deepwater [--no-vo] [--check]
Facts and their sources: cd-deepwater.facts.md · media licences: cd-deepwater.sources.md
"""
import sys; sys.path.insert(0, "src/countdown")
from cdlib import *

FID = "cd-deepwater"
NC, CSB, USCG, NASA = "National Commission on the BP Deepwater Horizon Oil Spill, 2011", "U.S. Chemical Safety Board", "U.S. Coast Guard", "NASA / MODIS Rapid Response"
CSBA = "U.S. Chemical Safety Board animation, 2014"
COMM = "dw_commission"   # the Commission report PDF (pages = PDF pages)
def D(day, h=0, m=0, s=0): return (day - 1) * 86400 + hms(h, m, s)   # story clock: seconds from 00:00, April 20 (day 1)
def GULF(cam, w=1, **k): return MAP("gulf", cam, w=w, **k)
def CS(ss, w=1, **k): return C("dw_csb", ss, w=w, grade=k.pop("grade", "none"), credit=k.pop("credit", CSBA), label=k.pop("label", RECON), **k)
def FIRE(ss, w=1, **k): return C("dw_firev", ss, w=w, grade=k.pop("grade", "archive"), credit=k.pop("credit", "U.S. Coast Guard helicopter video, April 21, 2010"), **k)

# places (lon, lat)
MC252, SPASS, VENICE, FOURCHON, NOLA, HOU = [-88.366, 28.738], [-89.14, 28.99], [-89.354, 29.277], [-90.195, 29.105], [-90.07, 29.95], [-95.37, 29.76]
GRANDISLE, PENSA, MOBILE, PANAMA = [-89.99, 29.24], [-87.22, 30.42], [-88.04, 30.69], [-85.66, 30.16]

# ---- PROF: rig, riser and well (feet; y = 0 at sea level; drawn not to scale horizontally) ----
SEA = dict(pts=[[-9000, 0], [9000, 0], [9000, -4992], [-9000, -4992]], fill="water", op=0.75)
ROCK = dict(pts=[[-9000, -4992], [9000, -4992], [9000, -19400], [-9000, -19400]], fill="rock")
RES = dict(pts=[[-5200, -17900], [5200, -17900], [6000, -18700], [-6000, -18700]], fill="hot", op=0.55, at=0.05)
HULL = dict(pts=[[-900, -120], [900, -120], [900, 120], [-900, 120]], fill="metal", stroke="dim")
DECK = dict(pts=[[-750, 120], [750, 120], [750, 260], [-750, 260]], fill="metal", stroke="dim")
DERR = dict(pts=[[-160, 260], [160, 260], [40, 900], [-40, 900]], fill="#3a3f45", stroke="dim")
BOP = dict(pts=[[-260, -4992], [260, -4992], [260, -4560], [-260, -4560]], fill="metal", stroke="amber")
RISER = dict(pts=[[0, -120], [0, -4560]], col="white", w=3, at=0.0, d=0.01)
WELL = dict(pts=[[0, -4992], [0, -18360]], col="dim", w=5, at=0.0, d=0.01)
GAS = dict(pts=[[0, -18300], [0, -9000], [0, -4992], [0, -2500], [0, 900]], col="red", w=6, at=0.25, d=0.6, glow=True, head=True)
WELL_BANDS = [dict(y=0, label="SEA LEVEL"), dict(y=-4992, label="SEAFLOOR · 4,992 FT"), dict(y=-18360, label="TOTAL DEPTH · 18,360 FT BELOW SEA LEVEL")]
def RIGPROF(cam, gas=False, w=1, **k):
    paths = [RISER, WELL] + ([GAS] if gas else [])
    pins = k.pop("pins", [dict(p=[900, 120], name="Deepwater Horizon", sub="126 people aboard", at=0.1), dict(p=[260, -4776], name="Blowout preventer", sub="on the seafloor", at=0.25),
                          dict(p=[600, -18300], name="Macondo reservoir", sub="oil and gas, over 200 °F", at=0.4, col="red")])
    return PROF([-9000, -19400, 9000, 1200], cam=cam, bg="sea", tag=RECON + " · not to scale", polys=[SEA, ROCK, RES, HULL, DECK, DERR, BOP], paths=paths, pins=pins,
                bands=WELL_BANDS, marker=dict(path=2, at=0.25, d=0.6, label="GAS", col="red") if gas else None, w=w, **k)

# ---- PROF: inside the blowout preventer (schematic units) ----
def BOPPROF(stage, w=1, **k):
    body = dict(pts=[[38, 2], [62, 2], [62, 58], [38, 58]], fill="metal", stroke="dim")
    ann = dict(pts=[[38, 48], [62, 48], [62, 54], [38, 54]], fill="#6a5a3a", stroke="amber", at=0.05)
    vbr = dict(pts=[[38, 18], [62, 18], [62, 22], [38, 22]], fill="#4a5560", stroke="white", at=0.1)
    bsr = dict(pts=[[38, 31], [62, 31], [62, 35], [38, 35]], fill="#4a5560", stroke="red", at=0.15)
    straight = [[50, 64], [50, -2]]
    bent = [[50, 64], [50, 50], [52.5, 42], [56.5, 33], [54, 24], [50.5, 14], [50, -2]]
    pipe = dict(pts=bent if stage >= 2 else straight, col="amber" if stage >= 2 else "white", w=5, at=0.02, d=0.3 if stage >= 2 else 0.01)
    pins = [dict(p=[62, 51], name="Annular preventer", sub="closed ~9:41 pm · did not seal" if stage else "rubber seal", at=0.15),
            dict(p=[62, 33], name="Blind shear ram", sub="meant to cut the pipe and seal" if stage < 2 else "closed on off-centre pipe · punctured it", at=0.3, col="red" if stage >= 2 else "amber"),
            dict(p=[62, 20], name="Pipe rams", sub="closed ~9:47 pm · sealed, per the CSB" if stage else "close around the pipe", at=0.45)]
    if stage >= 2: pins.append(dict(p=[56.5, 33], name="Drill pipe", sub="buckled off-centre", at=0.55, side="l", col="red"))
    return PROF([20, -4, 80, 66], bg="dark", tag=RECON + " · schematic, after CSB Vol. 2", polys=[body, ann, vbr, bsr], paths=[pipe], pins=pins, w=w, **k)

# ---- PROF: relief well ----
RELIEF = dict(pts=[[5200, 0], [5200, -9000], [4200, -14000], [1800, -16800], [150, -17900]], col="amber", w=4, at=0.15, d=0.65, head=True)

SEQ = [
    # ================= COLD OPEN =================
    vo("o01", "Twenty minutes to ten at night, in the Gulf of Mexico. On the supply ship tied up alongside the rig, the captain hears something hit the deck. Mud. Falling out of the dark, all over the back of his boat.",
       FIRE(2.0, grade="night", rate=0.6, label=REP + " · the rig burning, next morning", w=1.0),
       Q("Mud falling on the back half of my boat, kind of like a black rain.", "Captain of the supply vessel Damon B. Bankston · as quoted by the National Commission", size=58, w=1.1), lead=0.6),
    vo("o02", "Up on the rig's bridge, the visitors feel a vibration. Below them, gas alarms start to go off, one after another. Engines rev higher, and higher.",
       BOARD("Deepwater Horizon · engine room and bridge", [["GAS DETECTORS", "NORMAL", "ALARM", 0.2, True], ["MAIN ENGINES", "RUNNING", "OVERSPEED", 0.45, True], ["MAIN POWER", "ON", "LOST", 0.75, True], ["DATA TO SHORE", "LIVE", "LOST", 0.85, True]],
             sub="9:45 to 9:49 p.m.", src="Witness accounts, National Commission report, ch. 1 · CSB Vol. 2")),
    vo("o03", "Five thousand feet below, a well that had passed its final test less than two hours earlier is blowing out. Gas is racing up the pipe, toward a rig with a hundred and twenty-six people on board.",
       RIGPROF([[0, -9000, 1], [0, -2000, 1.6]], gas=True, head="Macondo well · Mississippi Canyon 252")),
    hold(2.5, CS(121.0, rate=0.7, sfx=[{"src": "boom_hit", "vol": 0.55, "at": 0.35}])),
    vo("o04", "At nine forty-nine, it found something to burn.",
       FIRE(20.0, rate=0.8), tail=1.0),
    vo("o05", "Eleven men would not come home. And the well would keep pouring oil into the Gulf for eighty-seven days. The question is not only what went wrong that night. It's why the warning signs were there for hours, and why nobody could stop it for three months.",
       P("dw_fire1", [[1.04, 0.5, 0.5], [1.18, 0.48, 0.42]], grade="cool", credit=USCG + " · April 21, 2010"),
       GAUGE("The leak, as it was finally measured", [g("Days the well flowed", 1, 87, "days", mx=90, style="tank"), g("Barrels of oil per day", 0, 62000, "bbl/d", mx=70000, danger=50000), g("Workers killed", 0, 11, "", mx=126, red=True, style="tank")],
             src="DOI / Flow Rate Technical Group, Aug 2, 2010 · National Commission"), tail=1.0),
    hold(3.2, OPEN(), id="open"),
    hold(7.0, dict(k="title", title="MACONDO", sub="Deepwater Horizon and the 87 days to stop the well", sfx=[{"src": "boom_hit", "vol": 0.6, "at": 0.3}, {"src": "riser", "vol": 0.25, "at": 0}]), id="title"),

    # ================= CHAPTER 1 · THE WELL =================
    card("Chapter One", "The Test", id="ch1"),
    vo("a01", "Deepwater Horizon was a floating drilling rig, owned by Transocean and leased to the oil company B.P. It cost five hundred and sixty million dollars. It didn't stand on the seabed. Six thrusters held it in place, over a well, forty-nine miles off the coast of Louisiana.",
       GULF([[-90.5, 27.2, 95], [-89.0, 28.9, 330]], pins=[dict(ll=MC252, name="Macondo well", sub="Mississippi Canyon 252", at=0.35, red=True), dict(ll=NOLA, name="New Orleans", at=0.15, side="l"), dict(ll=HOU, name="Houston", sub="BP's Gulf headquarters", at=0.1, side="l")],
            routes=[dict(pts=[MC252, SPASS], at=0.6, d=0.2)], dist=dict(a=MC252, b=SPASS, at=0.7, text="49 MI", dy=-40), sfx="whoosh", w=1.3),
       CS(238.0, rate=0.6)),
    vo("a02", "The well was called Macondo. The rig sat in four thousand nine hundred and ninety-two feet of water. From the seafloor, the well went down another two and a half miles, to a reservoir of oil and gas, hotter than two hundred degrees. In all, more than eighteen thousand feet below the sea.",
       RIGPROF([[0, -9000, 1], [0, -15000, 1.4]], head="The Macondo well · April 2010", w=1.5),
       CS(88.0, rate=0.8)),
    vo("a03", "By April the twentieth, the drilling was done. The crew was getting ready to seal the well and move on. There were about a hundred and twenty-six people aboard. Transocean's crew, a few B.P. men, cooks, cleaners, and specialists from contractors like Halliburton.",
       P("dw_fire5", [[1.04, 0.5, 0.5], [1.12, 0.5, 0.5]], grade="cool", credit=USCG, label="The rig on April 21, 2010", w=0.8),
       CS(278.0, rate=0.6, w=1.0), stamp="APRIL 20, 2010 · MORNING"),
    vo("a04", "At seven thirty that morning, on the daily call with Houston, the news was good. The cement at the bottom of the well had gone in fine. A team from the service company Schlumberger was on the rig, ready to test that cement. Under B.P.'s plan, if the job went smoothly, that test could be skipped. At eleven, they flew home. It saved time, and a hundred and twenty-eight thousand dollars.",
       PDF(COMM + "@20", [[1.0, 0.5, 0.3], [1.35, 0.5, 0.25]], credit=NC + " · p. 4"),
       S("the fee saved by sending the cement testers home", big="$128,000", srcl="National Commission report", w=0.8),
       CS(138.0, rate=0.8, w=0.9)),
    vo("a05", "In the afternoon, four executives from Houston landed for a tour. They had come, in part, to learn why the rig performed so well. It had gone seven years without a lost-time accident.",
       S("years without a “lost-time incident”", n=7, srcl="National Commission report"),
       P("dw_medevac", [[1.04, 0.5, 0.5], [1.16, 0.55, 0.45]], grade="archive", credit=USCG + " · a Coast Guard helicopter, April 2010", label=REP)),
    vo("a06", "Before the rig could leave, there was one more check. The negative pressure test. The crew would lower the pressure inside the well, and watch. If the cement and steel were sound, nothing would happen. If oil or gas was leaking in, the pressure would climb back up.",
       BOPPROF(0, head="The negative pressure test", sub="Bleed the pressure off. Close the pipe. Watch."),
       GAUGE("If the well is sealed", [g("Drill pipe pressure", 0, 0, "psi", mx=2000, danger=100), g("Flow from the well", 0, 0, "bbl", mx=50, style="tank", danger=1)], sub="the pressure stays at zero", src="National Commission report, ch. 1 and 4")),
    vo("a07", "At five p.m., they started. They bled the pressure in the drill pipe off. They couldn't get it below two hundred and sixty-six. When they closed the pipe, it jumped back up, to twelve hundred and sixty-two.",
       GAUGE("Negative test · first try", [g("Drill pipe pressure", 266, 1262, "psi", mx=2000, danger=100, at=0.35, d=0.4)], sub="5 p.m. onward", src="National Commission report, p. 107"),
       stamp="5:00 PM · NEGATIVE PRESSURE TEST"),
    vo("a08", "They tried again. They got it to zero. It came back to seven hundred and seventy-three. A third time. Zero. Then it climbed to fourteen hundred. Each time they let the pressure off, the well pushed it back.",
       CHART("Drill pipe pressure during the negative test", [0, 180], [0, 1700],
             [dict(pts=[[2, 266], [14, 1262], [40, 1262], [48, 0], [60, 773], [80, 773], [88, 0], [104, 1400], [178, 1400]], col="red", unit=" psi", label="drill pipe", at=0.05, d=0.7, lin=True)],
             xt=[[0, "5 PM"], [60, "6 PM"], [120, "7 PM"], [180, "8 PM"]], yt=[[0, "0"], [773, "773"], [1262, "1,262"], [1400, "1,400"]], lines=[dict(y=0, label="a sealed well stays here", col="green", at=0.1)],
             sub="Sequence of readings from the Commission report · times approximate", src="National Commission report, p. 107", w=1.3)),
    vo("a09", "The shift was changing. The drill shack was crowded. And according to the B.P. supervisors' later statements, one of the toolpushers offered an explanation. Heavy mud in the pipe above, he said, was pressing on a rubber seal, and making the gauge read high. He called it the bladder effect.",
       PDF(COMM + "@22", [[1.0, 0.5, 0.45], [1.5, 0.45, 0.5]], hl=hl([0.143, 0.466, 0.89, 0.482], [0.143, 0.484, 0.89, 0.5], [0.143, 0.502, 0.893, 0.518], [0.143, 0.52, 0.6, 0.536], at=0.3, step=0.12), credit=NC + " · p. 6"),
       CS(108.0, rate=0.7)),
    vo("a10", "What was actually said in that room is disputed. The men who could settle it died that night. But the Commission found no evidence that any such effect existed.",
       T(["THE “BLADDER EFFECT”", "AN EXPLANATION OFFERED ON THE RIG FLOOR · CONTENT OF THE CONVERSATION DISPUTED"], sfx="tick"), tail=0.6),
    vo("a11", "A B.P. supervisor insisted they run the test again, this time on a different line, the kill line, which ran down to the same place. This time, it worked. Zero pressure. No flow, for thirty minutes. But the drill pipe, beside it, still read fourteen hundred.",
       GAUGE("Negative test · second method", [g("Kill line", 0, 0, "psi", mx=2000, danger=100, note="no flow for 30 minutes"), g("Drill pipe", 1400, 1400, "psi", mx=2000, danger=100, red=True, note="should match the kill line")],
             sub="Two pipes to the same place. Two different answers.", src="National Commission report, p. 107–108", w=1.2)),
    vo("a12", "Both lines went to the same place. They should have read the same. The Commission put it plainly. That fourteen hundred could only have been caused by a leak into the well.",
       PDF(COMM + "@124", [[1.0, 0.5, 0.75], [1.5, 0.5, 0.95]], hl=hl([0.106, 0.947, 0.89, 0.962], at=0.4), credit=NC + " · p. 108"),
       PDF(COMM + "@125", [[1.4, 0.45, 0.12], [1.6, 0.45, 0.14]], hl=hl([0.106, 0.123, 0.477, 0.138], at=0.15), credit=NC + " · p. 109")),
    vo("a13", "Around eight o'clock, the supervisors and the crew talked it over, and called the test a success.",
       DEC("Decision point 1", "≈ 7:55 PM", "Kill line: zero. Drill pipe: 1,400 psi. Is the well sealed?", ["Find out why the drill pipe reads 1,400", "Shut in and test again", "Accept the test and carry on"], 2, at=0.55,
           note="Accepted. The Commission: “a key error.”", w=1.4),
       PDF(COMM + "@125", [[1.1, 0.5, 0.15], [1.5, 0.5, 0.15]], hl=hl([0.107, 0.141, 0.808, 0.157], [0.107, 0.159, 0.49, 0.175], at=0.2, step=0.15), credit=NC + " · p. 109")),
    vo("a14", "The Commission called it a key error. At two minutes past eight, they opened the well and started pumping seawater in, to push the heavy drilling mud out of the riser. That mud was one of the things holding the well down.",
       CS(128.0, rate=0.7), stamp="8:02 PM · DISPLACEMENT BEGINS", tail=1.0),

    # ================= CHAPTER 2 · FIFTY MINUTES =================
    card("Chapter Two", "One Hour Forty-Seven", id="ch2"),
    vo("b01", "Think of a well like a column of mud, holding back a reservoir. Take the mud out, and if the cement at the bottom has failed, oil and gas start coming in. Drillers call that a kick. And gas, rising, expands. A barrel of gas at the bottom of the riser, the Commission says, could swell more than a hundred times on its way up.",
       RIGPROF([[0, -12000, 1.0], [0, -5000, 1.8]], gas=True, head="A kick", sub="Gas expands as it rises", w=1.3),
       S("times a barrel of gas could expand, rising 5,000 feet", n=100, pre="> ", srcl="National Commission report", w=0.7)),
    vo("b02", "Catching a kick early is everything. The crew watched for it on screens. Mud in, mud out. Pit volumes. Pressure. But for the next hour, mud was being moved from tank to tank, and some of it was sent overboard. It was hard to see what was coming back from the well.",
       CS(98.0, rate=0.8),
       BOARD("What the driller watches", [["MUD PUMPED IN", "STEADY", "STEADY", None, False], ["MUD COMING BACK", "TRACKED", "HARD TO TRACK", 0.5, True], ["ACTIVE PIT VOLUME", "TRACKED", "MUD MOVED BETWEEN PITS", 0.6, True], ["DRILL PIPE PRESSURE", "FALLING", "FALLING", None, False, "g"]],
             sub="8:02 to 9:00 p.m.", src="National Commission report, p. 110")),
    vo("b03", "Then, at about nine o'clock, a sign. With the pumps running at a steady rate, the pressure in the drill pipe stopped falling, and began to rise. Over seven minutes, from twelve fifty to thirteen fifty.",
       CHART("Drill pipe pressure · 9:00 to 9:15 p.m.", [0, 15], [1000, 1700],
             [dict(pts=[[0, 1260], [1, 1250], [8, 1350], [14, 1600]], col="red", unit=" psi", at=0.05, d=0.75, lin=True)],
             xt=[[0, "9:00"], [8, "9:08"], [14, "9:14"]], yt=[[1250, "1,250"], [1350, "1,350"], [1600, "≈1,600"]],
             marks=[dict(x=8, label="pumps stopped", at=0.5), dict(x=14, label="pumps restarted", at=0.8, dy=30)], sub="Rising, with the pumps steady — then rising with the pumps off", src="National Commission report, p. 110–112", w=1.2),
       stamp="9:01 PM"),
    vo("b04", "At nine-oh-eight, they shut the pumps off to check the returning fluid before dumping it in the sea. For six minutes, nothing was going into the well. The pressure should have held, or fallen. It rose by about two hundred and fifty. Nobody, the Commission found, appears to have noticed.",
       PDF(COMM + "@128", [[1.0, 0.5, 0.35], [1.4, 0.5, 0.45]], credit=NC + " · p. 112"),
       GAUGE("Pumps off · 9:08 to 9:14 p.m.", [g("Drill pipe pressure change", 0, 250, "psi", mx=600, danger=1)], sub="With nothing pumped in, it should not rise", src="National Commission report, p. 112")),
    vo("b05", "We can't know exactly what the men were looking at. The rig's own data system sank with it. What survives is a copy that was streaming to shore. But in that copy, the signal is there.",
       CS(228.0, rate=0.6), tail=0.6),
    vo("b06", "At nine-fourteen, the pumps went back on. A few minutes later, a relief valve on one of the pumps blew. A small group went down to the pump room to fix it. They were still there, an hour later.",
       BOARD("9:14 to 9:20 p.m.", [["MUD PUMPS", "OFF", "ON", 0.15, False], ["PUMP RELIEF VALVE", "OK", "BLOWN", 0.4, True], ["REPAIR CREW", "—", "TO PUMP ROOM", 0.6, False]], src="National Commission report, p. 112"),
       stamp="9:18 PM"),
    vo("b07", "At about nine twenty, the senior toolpusher called the rig floor from his cabin, and asked how the test had gone. It went good, he was told. And the work? It's going fine. He asked if they needed help. No, he was told. Go to bed. I've got it.",
       Q("It went good... We bled it off. We watched it for 30 minutes and we had no flow.", "The rig floor to the senior toolpusher, ≈9:20 p.m. · his testimony, quoted by the National Commission", size=54, w=1.2),
       CS(318.0, rate=0.5, grade="night", w=0.8)),
    vo("b08", "Just before nine thirty, the driller noticed something odd. The drill pipe and the kill line were reading differently again. They shut the pumps down to look. Over the next five and a half minutes, the drill pipe pressure climbed another five hundred and fifty.",
       BOARD("The signals · 9:01 to 9:39 p.m.", [["9:01", "—", "PRESSURE RISING, PUMPS STEADY", 0.08, True], ["9:08–9:14", "—", "+250 PSI, PUMPS OFF", 0.22, True], ["9:30", "—", "DRILL PIPE ≠ KILL LINE", 0.38, True], ["9:30–9:36", "—", "+550 PSI IN 5½ MIN", 0.55, True], ["9:39", "—", "PRESSURE TURNS DOWN", 0.75, True]],
             src="National Commission report, p. 110–113", w=1.4),
       stamp="9:30 PM"),
    vo("b09", "At nine thirty-six, a floorhand bled the drill pipe off. The pressure dropped, then climbed again. At nine thirty-nine, it started to fall. In hindsight, the Commission says, that was a very bad sign. It meant light gas was now pushing the heavy mud up and out of the way.",
       RIGPROF([[0, -6500, 1.5], [0, -3000, 2.4]], gas=True, head="9:39 p.m.", sub="Gas is above the blowout preventer", w=1.3),
       CS(296.0, rate=0.6)),
    vo("b10", "Somewhere between nine forty and nine forty-three, mud came shooting up out of the floor of the rig. Up the derrick. Into the night.",
       CS(528.0, rate=0.5), tail=0.8, stamp="9:40 PM"),
    vo("b11", "The crew acted fast. They closed a rubber seal in the blowout preventer, on the seafloor. They sent the flow coming up the riser to a small tank built to separate gas from mud, instead of over the side. At nine forty-five, an assistant driller called the senior toolpusher. We have a situation, he said. We have mud going to the crown.",
       BOPPROF(1, head="9:41 to 9:47 p.m.", sub="The crew shuts the well in", w=1.1),
       Q("We have a situation. ...The well is blown out. ... We have mud going to the crown.", "Assistant driller, ≈9:45 p.m. · as recalled by the senior toolpusher, National Commission", size=52)),
    vo("b12", "But the gas was already above the preventer, racing up five thousand feet of riser. The separator was overwhelmed. Gas poured out across the decks, toward the engine room.",
       SPLIT([pan("dw_csb_rig", "The bridge", "9:47 PM", "A vibration. A hissing. The supply ship is covered in mud."), pan("dw_csb_floor", "The drill floor", "9:47 PM", "Mud and gas coming out of the rotary. The pipe rams close.")], head="9:47 P.M. · MEANWHILE"),
       CS(188.0, rate=0.6)),
    vo("b13", "On the bridge, the captain told everyone to stay inside. In the engine control room, the chief mechanic heard gas alarms, then the engines revving, higher and higher. He waited for them to trip. They didn't. The lights went out.",
       BOARD("Engine room · 9:47 to 9:49 p.m.", [["GAS ALARMS", "1", "MANY", 0.15, True], ["ENGINE SPEED", "NORMAL", "RACING", 0.35, True], ["ENGINE TRIPS", "ARMED", "DID NOT TRIP", 0.55, True], ["POWER", "ON", "BLACKOUT", 0.8, True]], src="Witness accounts, National Commission report, ch. 1"),
       stamp="9:48 PM"),
    vo("b14", "At nine forty-nine, the gas found a spark.",
       CS(324.0, rate=0.6, sfx=[{"src": "boom_hit", "vol": 0.6, "at": 0.05}]), tail=0.4, stamp="9:49 PM"),
    hold(4.0, P("dw_fire2", [[1.1, 0.5, 0.45], [1.3, 0.5, 0.4]], grade="night", credit=USCG + " · April 21, 2010", sfx=[{"src": "subhum", "vol": 0.3}])),

    # ================= CHAPTER 3 · ABANDON SHIP =================
    card("Chapter Three", "Abandon Ship", id="ch3"),
    vo("c01", "The first explosion tore through the rig. A second one followed. On the drill floor, men were killed instantly. In his cabin, the senior toolpusher was thrown twenty feet into a wall. The chief engineer felt the whole rig shake, then heard over the speakers: fire, fire, fire.",
       CS(338.0, rate=0.5),
       P("dw_fire3", [[1.15, 0.5, 0.4], [1.35, 0.5, 0.35]], grade="night", credit=USCG + " · April 21, 2010")),
    vo("c02", "On the bridge, there was no power. No engines. No thrusters. A dead ship, still connected to the well. An officer hit the general alarm, and sent the Mayday.",
       BOARD("Bridge · 9:50 p.m.", [["ENGINES", "—", "NONE", 0.1, True], ["THRUSTERS", "—", "NONE", 0.25, True], ["EMERGENCY GENERATOR", "—", "WILL NOT START", 0.4, True], ["GENERAL ALARM", "OFF", "SOUNDING", 0.6, True], ["MAYDAY", "—", "SENT", 0.8, True]], src="National Commission report, ch. 1")),
    hold(6.5, Q("Mayday, Mayday, Mayday, this is the Deepwater Horizon. We are on fire.", "Heard by the fishing boat Ramblin' Wreck · National Commission report", size=60, sfx=[{"src": "static", "vol": 0.25}])),
    vo("c03", "There was one more way to cut the rig loose. The emergency disconnect. It should fire the blind shear ram on the seafloor, cut the drill pipe, seal the well, and let the rig drift free. But on the bridge, someone said it couldn't be pressed without the installation manager's approval.",
       DEC("Decision point 2", "≈ 9:52 PM", "The rig is on fire and still connected to the well. Disconnect?", ["Wait for the installation manager", "Press the emergency disconnect now"], 1, at=0.7,
           note="Pressed between 9:52 and 9:56 p.m. (CSB). The rig never disconnected.", w=1.3),
       PDF(COMM + "@29", [[1.0, 0.5, 0.75], [1.4, 0.5, 0.85]], credit=NC + " · p. 13")),
    vo("c04", "He gave it. The button was pressed. The lights on the panel lit up. Nothing happened. The rig stayed connected. The fire kept burning.",
       CS(158.0, rate=0.7), tail=0.6),
    vo("c05", "The blowout preventer had one last line of defence, an automatic deadman switch, meant to close the shear ram if the rig lost power and contact. Years later, the Chemical Safety Board took the preventer apart. One of its two control pods had a drained battery. The other had a miswired valve.",
       CS(368.0, rate=0.8, label=RECON + " · CSB"),
       BOARD("Blowout preventer · night of April 20", [["ANNULAR PREVENTER", "OPEN", "CLOSED · DID NOT SEAL", 0.1, True], ["PIPE RAMS", "OPEN", "CLOSED · SEALED", 0.25, False, "g"], ["EMERGENCY DISCONNECT", "ARMED", "PRESSED · NO DISCONNECT", 0.4, True], ["DEADMAN · BLUE POD", "READY", "BATTERY DRAINED", 0.55, True], ["DEADMAN · YELLOW POD", "READY", "MISWIRED · FIRED ANYWAY", 0.7, True], ["BLIND SHEAR RAM", "OPEN", "PARTIAL · PIPE PUNCTURED", 0.85, True]],
             src="CSB Macondo Investigation Report, Vol. 2 (2014)", w=1.3)),
    vo("c06", "By a fluke, the board found, the deadman most likely fired anyway. The shear ram closed. But the drill pipe inside it had buckled, pushed off-centre by the pressure in the well. The blades caught it at the edge. They punctured it, but couldn't cut it. The ram never sealed. And the pipe rams, which had sealed the well minutes earlier, were bypassed through the hole.",
       BOPPROF(2, head="Inside the blowout preventer", sub="The pipe was off-centre when the shear ram closed", w=1.3),
       CS(508.0, rate=0.6, label=RECON + " · CSB"),
       PDF("dw_csbv2@41", [[1.0, 0.5, 0.3], [1.5, 0.5, 0.35]], hl=hl([0.118, 0.302, 0.88, 0.32], [0.118, 0.338, 0.858, 0.357], [0.118, 0.357, 0.309, 0.375], at=0.2, step=0.15), credit=CSB + " · Vol. 2, p. 41")),
    vo("c07", "Up on deck, the crew crowded toward the lifeboats. People were half dressed, bleeding, some carrying the injured on stretchers through the dark. Some couldn't wait. They jumped, from the deck into the Gulf.",
       P("dw_fire4", [[1.04, 0.5, 0.5], [1.2, 0.55, 0.45]], grade="night", credit=USCG + " · April 21, 2010"),
       CS(518.0, rate=0.5)),
    vo("c08", "The Bankston had backed away, and lowered its fast rescue boat. Its crew circled the burning rig, pulling people out of the water. The two lifeboats dropped more than a hundred feet to the sea. A life raft got stuck, still tied to the rig, until someone found a knife.",
       GULF([[-88.366, 28.738, 9000], [-88.366, 28.738, 14000]], pins=[dict(ll=MC252, name="Deepwater Horizon", sub="burning", at=0.05, red=True), dict(ll=[-88.355, 28.7395], name="Damon B. Bankston", sub="500 m off · rescue boat out", at=0.3)],
            sfx="whoosh", w=0.8),
       P("dw_fire5", [[1.1, 0.5, 0.5], [1.25, 0.5, 0.45]], grade="night", credit=USCG)),
    vo("c09", "The first Coast Guard helicopter arrived at eleven twenty-two. By about eleven thirty, the survivors on the Bankston had taken a final count. A hundred and fifteen had made it off. Sixteen of them were badly hurt. Eleven men were missing.",
       P("dw_medevac", [[1.04, 0.5, 0.5], [1.18, 0.45, 0.45]], grade="archive", credit=USCG + " · injured survivors flown to New Orleans"),
       S("people on the rig · 115 survived", n=126, srcl="National Commission report", w=0.7), stamp="11:30 PM"),
    vo("c10", "Jason Anderson. Dale Burkeen. Donald Clark. Stephen Curtis. Gordon Jones. Roy Wyatt Kemp. Karl Kleppinger. Blair Manuel. Dewey Revette. Shane Roshto. Adam Weise.",
       PDF(COMM + "@33", [[1.2, 0.45, 0.7], [1.45, 0.45, 0.7]], hl=hl([0.107, 0.683, 0.89, 0.698], [0.107, 0.701, 0.89, 0.716], [0.107, 0.719, 0.431, 0.734], at=0.1, step=0.25), credit=NC + " · p. 17"), tail=2.0),
    hold(4.0, FIRE(60.0, rate=0.6, grade="night")),
    vo("c11", "The survivors were made to stay and watch. The Bankston was ordered to hold its position during the search. All night, the rig burned, listing, drifting off the well, spinning. One of them later said it was like watching your own family die.",
       FIRE(75.0, rate=0.7),
       P("dw_fire1", [[1.2, 0.5, 0.45], [1.4, 0.5, 0.4]], grade="cool", credit=USCG + " · April 21, 2010")),
    vo("c12", "They reached port at Fourchon, Louisiana, after one in the morning, on April the twenty-second. That morning, about thirty-six hours after the first explosion, the Deepwater Horizon sank. It was Earth Day.",
       GULF([[-89.2, 28.95, 330], [-89.3, 29.0, 330]], routes=[dict(pts=[MC252, [-89.4, 28.75], FOURCHON], at=0.1, d=0.5)], pins=[dict(ll=MC252, name="Deepwater Horizon", at=0.05, red=True), dict(ll=FOURCHON, name="Port Fourchon", sub="April 22 · 1:27 a.m.", at=0.55, side="l")], sfx="whoosh"),
       P("dw_fire3", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.6]], grade="cool", credit=USCG)),
    vo("c13", "The next day, the Coast Guard suspended its search for the eleven. They had never made it off the rig. On the seafloor, robot submarines found something else. The riser, the long pipe from the rig to the well, had broken as the rig went down. And oil was coming out of it.",
       CS(168.0, rate=0.6),
       T(["APRIL 23 · SEARCH SUSPENDED", "5,200 SQUARE MILES SEARCHED IN THREE DAYS"], sfx="tick"), tail=1.0),

    # ================= CHAPTER 4 · ONE THOUSAND BARRELS =================
    card("Chapter Four", "One Thousand Barrels a Day", id="ch4"),
    vo("d01", "On April the twenty-fourth, the official word was a thousand barrels a day. That number, the Commission found, appears to have come from B.P. How it was worked out has never been clear.",
       GAUGE("Official estimate · April 24", [g("Oil leaking", 0, 1000, "bbl/d", mx=70000)], sub="Day 5", src="Unified Command, as reported by the National Commission"),
       P("dw_sat0425", [[1.1, 0.5, 0.5], [1.3, 0.55, 0.55]], grade="none", credit=NASA + " · April 25, 2010")),
    vo("d02", "Then the slick began to outgrow it. Two days later, a NOAA scientist looked at the size of the slick and the speed of the oil leaving the pipe, and wrote a one-page estimate. Five thousand barrels a day. He told a colleague it could be ten.",
       GULF([[-88.8, 28.9, 330], [-88.8, 29.0, 360]], areas=[dict(ll=[-88.5, 28.85], r=0.3, at=0.1), dict(ll=[-88.7, 29.0], r=0.45, at=0.5)], pins=[dict(ll=MC252, name="Macondo", at=0.02, red=True), dict(ll=VENICE, name="Venice", at=0.2, side="l")],
            labels=[dict(ll=[-88.3, 29.35], text="slick · approx.", at=0.6, size=18)], sfx="whoosh"),
       GAUGE("Official estimate · April 28", [g("Oil leaking", 1000, 5000, "bbl/d", mx=70000)], sub="Day 9", src="National Commission report, p. 133")),
    vo("d03", "Five thousand became the government's official number. It would stay that way for four weeks. And it mattered. Every plan to stop the well, and every plan to clean it up, was sized against it.",
       P("dw_sat0429", [[1.1, 0.5, 0.5], [1.3, 0.45, 0.45]], grade="none", credit=NASA + " · April 29, 2010"),
       P("dw_noaamap", [[1.04, 0.5, 0.5], [1.18, 0.55, 0.45]], grade="none", credit="NOAA · approximate oil locations, April 27 to May 1")),
    vo("d04", "There was only one sure way to kill a blowout this deep. Drill a second well, a relief well, down beside the first, hit it near the bottom, and fill it with mud and cement. It would take three months. B.P. started on May the second.",
       PROF([-9000, -19400, 9000, 1200], cam=[[0, -9000, 1], [800, -15500, 1.6]], bg="sea", tag=RECON + " · not to scale", polys=[SEA, ROCK, RES, BOP], paths=[WELL, RELIEF],
            pins=[dict(p=[5200, 0], name="Relief well", sub="begun May 2", at=0.1), dict(p=[150, -17900], name="Intercept", sub="near the bottom", at=0.75, col="red", side="l")], bands=WELL_BANDS,
            marker=dict(path=1, at=0.15, d=0.65, label="DRILL BIT"), head="The relief well"),
       P("dw_dd3", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="archive", credit=USCG + " · Development Driller III at the site, May 18, 2010")),
    vo("d05", "Everything else was an experiment, a mile underwater. First, a steel box. A containment dome, four storeys tall, lowered over the leak on May the seventh. Before it could even be set down, it filled with icy crystals of gas and water. Hydrates. The dome tried to float. They gave up.",
       P("dw_julycontain", [[1.04, 0.5, 0.5], [1.2, 0.45, 0.5]], grade="none", credit="U.S. Department of Energy · containment diagram"),
       GAUGE("Cofferdam · May 7–8", [g("Oil collected", 0, 0, "bbl/d", mx=20000, red=True, note="clogged by hydrates")], sub="Day 18", src="National Commission report, p. 161–162")),
    vo("d06", "On May the twelfth, B.P. released thirty seconds of video from the broken pipe. Within a day, independent scientists had used it to estimate the flow. Their numbers ran from twenty thousand to a hundred thousand barrels a day, of oil and gas together.",
       CS(348.0, rate=0.7, label=RECON + " · CSB"),
       S("barrels a day, oil and gas · independent estimates, May 13", big="20,000–100,000", size=110, srcl="National Commission report, p. 147")),
    vo("d07", "A week later, the government set up its own team, the Flow Rate Technical Group, led by the director of the U.S. Geological Survey. Its first answer, on May the twenty-seventh, was twelve to nineteen thousand barrels a day. Three times the official number. Still, as it turned out, far too low.",
       CHART("Official estimates of the flow, and what it really was", [0, 90], [0, 70000],
             [dict(pts=[[5, 1000], [9, 1000], [9, 5000], [38, 5000], [38, 19000], [57, 19000]], col="amber", unit=" bbl/d", label="official estimate · upper end", at=0.05, d=0.8, lin=True, ldy=-20)],
             xt=[[1, "APR 20"], [12, "MAY 1"], [43, "JUN 1"], [73, "JUL 1"], [87, "JUL 15"]], yt=[[1000, "1,000"], [5000, "5,000"], [19000, "19,000"], [35000, "35,000"], [60000, "60,000"]],
             sub="Barrels of oil per day", src="Unified Command · NOAA · Flow Rate Technical Group, as reported by the National Commission", w=1.4)),
    vo("d08", "By then, B.P. was trying something bolder. The top kill. Pump heavy mud into the well from the top, faster than the oil could push it out. Along with it, a junk shot. Shredded tyres, golf balls, knotted rope, fired into the preventer to clog it.",
       P("dw_chu", [[1.04, 0.5, 0.5], [1.12, 0.5, 0.5]], grade="archive", credit="U.S. Department of Energy · Secretary Chu with experts and BP officials on the top kill, Houston"),
       CS(218.0, rate=0.6, label=RECON + " · CSB")),
    vo("d09", "For three days, from May the twenty-sixth, they pumped mud at more than a hundred thousand barrels a day. Each time, the pressure in the well dropped, then flattened. A B.P. engineer later said the plan was unlikely to work if more than fifteen thousand barrels a day were flowing. More than three times that was.",
       SPLIT([pan("dw_chu", "Houston · command centre", "MAY 27", "Engineers and federal scientists watch the pressure readings"), pan("dw_q4k", "The well site · Gulf of Mexico", "MAY 27", "The Q4000 pumps mud down to the blowout preventer")], head="DAY 38 · MEANWHILE", w=1.3),
       GAUGE("Top kill · May 26 to 28", [g("Mud pumped", 0, 100000, "bbl/d", mx=120000, style="tank"), g("Actual oil flow (later estimate)", 0, 58000, "bbl/d", mx=70000, danger=15000, note="plan unlikely above 15,000")], src="National Commission report, p. 148; DOI, Aug 2, 2010")),
    vo("d10", "On May the twenty-ninth, they stopped. The top kill had failed. It was day forty, and there was no end in sight.",
       P("dw_smoke", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.4]], grade="archive", credit="U.S. Navy · controlled burn of oil, May 6, 2010"), tail=1.2),

    # ================= CHAPTER 5 · EIGHTY-SEVEN DAYS =================
    card("Chapter Five", "Eighty-Seven Days", id="ch5"),
    vo("e01", "Out on the water, it was the biggest response to an oil spill America had ever mounted. At its peak, more than forty-five thousand people. Fishing boats towing boom. Skimmers. Oil set on fire on the open sea. Dispersant sprayed from the air, and, for the first time, injected at the wellhead, a mile down.",
       P("dw_shrimp", [[1.04, 0.5, 0.5], [1.18, 0.45, 0.5]], grade="archive", credit=USCG + " · shrimp boats towing fire boom, May 3, 2010"),
       P("dw_burn", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="archive", credit="U.S. EPA · open-water oil burn, May 6, 2010"),
       P("dw_skim", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.5]], grade="archive", credit=USCG + " · skimming near Venice, La., April 28, 2010")),
    vo("e02", "From space, the slick was a grey stain across the sea, reaching for the coast of Louisiana, then Mississippi, Alabama, Florida. On June the second, the government closed nearly thirty-seven percent of the Gulf's federal waters to fishing.",
       GULF([[-88.8, 28.6, 150], [-88.4, 29.0, 190]], areas=[dict(ll=[-88.6, 28.9], r=0.5, at=0.05), dict(ll=[-88.2, 29.2], r=0.75, at=0.25), dict(ll=[-87.6, 29.5], r=0.9, at=0.45), dict(ll=[-86.9, 29.8], r=0.8, at=0.65)],
            pins=[dict(ll=MC252, name="Macondo", at=0.02, red=True), dict(ll=GRANDISLE, name="Grand Isle", at=0.3, side="l"), dict(ll=MOBILE, name="Mobile", at=0.5), dict(ll=PENSA, name="Pensacola", at=0.7), dict(ll=PANAMA, name="Panama City", at=0.85)],
            labels=[dict(ll=[-87.4, 28.6], text="surface oil · approx., after NASA imagery", at=0.5, size=16)], sfx="whoosh", w=1.3),
       P("dw_sat0524", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="none", credit=NASA + " · May 24, 2010"),
       P("dw_closure", [[1.04, 0.5, 0.5], [1.15, 0.45, 0.4]], grade="none", credit="NOAA Fisheries · closed area, June 2, 2010")),
    vo("e03", "On June the third, B.P. cut off the broken riser and lowered a collection cap over the top of the preventer. They called it the top hat. This time they pumped in methanol, to stop the hydrates. By June the eighth, it was catching nearly fifteen thousand barrels a day.",
       P("dw_flaring", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.4]], grade="archive", credit=USCG + " / DVIDS · Discoverer Enterprise flaring gas from the well"),
       GAUGE("Top hat · June 8", [g("Oil collected", 0, 15000, "bbl/d", mx=70000, style="tank"), g("Oil flowing (later estimate)", 0, 57000, "bbl/d", mx=70000, danger=15000)], sub="Day 50", src="National Commission report, p. 159; DOI, Aug 2, 2010")),
    vo("e04", "And the numbers kept getting worse. On June the fifteenth, the government's scientists raised their estimate again. Thirty-five to sixty thousand barrels a day.",
       CHART("Official estimates of the flow, and what it really was", [0, 90], [0, 70000],
             [dict(pts=[[5, 1000], [9, 1000], [9, 5000], [38, 5000], [38, 19000], [57, 19000], [57, 60000], [87, 60000]], col="amber", unit=" bbl/d", label="official estimate · upper end", at=0.02, d=0.5, lin=True, ldy=-20),
              dict(pts=[[1, 62000], [87, 53000]], col="red", unit=" bbl/d", label="final federal estimate, Aug 2", at=0.6, d=0.35, lin=True, ldy=40)],
             xt=[[1, "APR 20"], [12, "MAY 1"], [43, "JUN 1"], [73, "JUL 1"], [87, "JUL 15"]], yt=[[1000, "1,000"], [5000, "5,000"], [19000, "19,000"], [35000, "35,000"], [60000, "60,000"]],
             marks=[dict(x=57, label="June 15 · 35–60,000", at=0.45)], sub="Barrels of oil per day", src="DOI, June 15 and Aug 2, 2010 · National Commission", w=1.6)),
    vo("e05", "The real figure, worked out later, was worse than almost anyone had said in public. About sixty-two thousand barrels a day at the start. Fifty-three thousand at the end. For weeks, the official estimate had been less than a tenth of what was coming out.",
       P("dw_sat0619", [[1.04, 0.5, 0.45], [1.2, 0.5, 0.4]], grade="none", credit=NASA + " · June 19, 2010"),
       P("dw_egret", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], grade="archive", credit="U.S. Fish and Wildlife Service · Bay Jimmy, Louisiana, two months after the oil hit")),
    vo("e06", "By July, B.P. had built something new. A capping stack. A second, smaller blowout preventer, to bolt on top of the first. Robots unbolted the stub of the old riser, and slid it into place. By July the twelfth, it was on.",
       P("dw_sealcap", [[1.0, 0.5, 0.35], [1.3, 0.5, 0.5]], grade="none", fit="contain", credit="U.S. Department of Energy · the sealing cap"),
       P("dw_clearleader", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="archive", credit=USCG + " · Discoverer Clear Leader at the site, July 9, 2010")),
    vo("e07", "Now came the hardest call of the summer. Closing the cap would trap the full pressure of the reservoir in a damaged well. If the casing was broken somewhere below, oil could force its way out into the rock, and up through the seafloor in places no one could reach. Experts argued over it through the night.",
       DEC("Decision point 3", "JULY 13 · DAY 85", "Shut the well in, and risk an underground blowout?", ["Leave it open · keep collecting · wait for the relief well", "Close the capping stack · watch the pressure"], 1, at=0.65,
           note="Admiral Allen delayed the test 24 hours for more analysis, then allowed it.", w=1.3),
       RIGPROF([[0, -9000, 1], [0, -6000, 1.5]], head="The risk", sub="A leak below the seafloor could not be capped", w=0.9)),
    vo("e08", "The rule was simple. If the pressure stayed below six thousand pounds per square inch, the well was probably leaking underground, and the cap would have to come off within hours. Above seventy-five hundred, it was probably sound.",
       GAUGE("Shut-in pressure at the wellhead", [g("Wellhead pressure", 0, 0, "psi", mx=9000, danger=6000, below=True, note="below 6,000: reopen within 6 hours")], sub="Above 7,500 psi: the well is probably intact", src="National Commission report, p. 164–165")),
    vo("e09", "On July the fifteenth, at about two twenty-five in the afternoon, they closed the valves. For the first time in eighty-seven days, no oil flowed into the Gulf of Mexico.",
       GAUGE("Well integrity test · July 15, 2:25 p.m.", [g("Wellhead pressure", 0, 6600, "psi", mx=9000, danger=6000, below=True, at=0.2, d=0.5), g("Oil flowing", 53000, 0, "bbl/d", mx=70000, at=0.2, d=0.5)], sub="Day 87", src="National Commission report, p. 165", w=1.2),
       PDF(COMM + "@181", [[1.2, 0.45, 0.66], [1.5, 0.45, 0.68]], hl=hl([0.107, 0.664, 0.89, 0.679], [0.107, 0.682, 0.298, 0.697], at=0.2, step=0.2), credit=NC + " · p. 165"), tail=1.5),
    hold(4.0, P("dw_flares", [[1.04, 0.5, 0.5], [1.14, 0.5, 0.5]], grade="night", credit=USCG + " · the well site at night, July 2010", sfx=[{"src": "subhum", "vol": 0.25}])),
    vo("e10", "The pressure read just over sixty-six hundred. Not good. Not bad. One official called it purgatory. But it kept rising, slowly. No leak showed up on the sonar, or on the cameras watching the seafloor. The cap stayed shut.",
       GAUGE("Wellhead pressure · after shut-in", [g("Wellhead pressure", 6600, 6900, "psi", mx=9000, danger=6000, below=True, at=0.1, d=0.8)], sub="“Purgatory” — but rising", src="National Commission report, p. 165–166")),
    vo("e11", "On August the third, they pumped heavy mud in from the top, slowly this time. The static kill. By eleven that night, it had worked. Cement followed. And in September, the relief well finally reached the bottom of Macondo, and sealed it from below.",
       P("dw_decisive", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="archive", credit=USCG + " · relief well rigs and the static kill, July 31, 2010"),
       PROF([-9000, -19400, 9000, 1200], cam=[[800, -15500, 1.6], [300, -17800, 3.0]], bg="sea", tag=RECON + " · not to scale", polys=[SEA, ROCK, RES, BOP], paths=[WELL, dict(RELIEF, at=0.0, d=0.5)],
            pins=[dict(p=[150, -17900], name="Intercept", sub="mid-September 2010", at=0.55, col="red", side="l")], bands=WELL_BANDS, marker=dict(path=1, at=0.0, d=0.5, label="RELIEF WELL"), head="September 2010")),
    vo("e12", "On September the nineteenth, a hundred and fifty-two days after the blowout, the man in charge of the federal response, Admiral Thad Allen, announced that the Macondo well was effectively dead.",
       P("dw_allen", [[1.04, 0.5, 0.45], [1.16, 0.5, 0.4]], grade="archive", credit="U.S. EPA · Admiral Thad Allen, National Incident Commander, May 2010", lt=["Admiral Thad Allen", "U.S. Coast Guard · National Incident Commander"]),
       PDF(COMM + "@185", [[1.3, 0.4, 0.92], [1.5, 0.4, 0.94]], hl=hl([0.107, 0.937, 0.408, 0.952], at=0.3), credit=NC + " · p. 169")),
    vo("e13", "By then, about four point nine million barrels of oil had gone into the Gulf. Around eight hundred thousand had been caught at the well. It was the largest accidental spill in the history of marine oil drilling.",
       S("barrels of oil released, ±10% · about 800,000 captured at the well", big="4.9 million", size=150, srcl="U.S. Department of the Interior, Aug 2, 2010", red=True),
       P("dw_tarballs", [[1.04, 0.5, 0.6], [1.2, 0.5, 0.65]], grade="archive", credit="Tar balls, Okaloosa Island, Florida, June 16, 2010 · Drew Buchanan, public domain")),
    vo("e14", "The National Commission didn't blame one man, or one mistake. It said the blowout could have been prevented. It traced it to a chain of identifiable mistakes by B.P., Halliburton, and Transocean. Failures, it said, so systematic they put the safety culture of the entire industry in doubt.",
       PDF(COMM + "@9", [[1.0, 0.5, 0.35], [1.4, 0.5, 0.36]], hl=hl([0.151, 0.322, 0.69, 0.337], [0.151, 0.376, 0.794, 0.391], [0.151, 0.394, 0.848, 0.409], at=0.2, step=0.2), credit=NC + " · Foreword", w=1.3),
       Q("The explosive loss of the Macondo well could have been prevented.", "National Commission on the BP Deepwater Horizon Oil Spill, 2011", size=60)),
    vo("e15", "It found the cement at the bottom of the well had failed. The test meant to catch that was misread. The kick went unnoticed for most of an hour. And the last machine on the seafloor, the blowout preventer, couldn't close. Four barriers. Each one gave way.",
       BOARD("Four barriers · April 20, 2010", [["CEMENT AT THE BOTTOM", "IN PLACE", "FAILED", 0.12, True], ["NEGATIVE PRESSURE TEST", "RUN", "MISREAD", 0.32, True], ["KICK DETECTION", "WATCHING", "MISSED FOR ~40 MIN", 0.52, True], ["BLOWOUT PREVENTER", "ARMED", "DID NOT SEAL", 0.72, True]],
             src="National Commission report, ch. 4 · CSB Vol. 2", w=1.2)),
    vo("e16", "And it said something else. We may never know what was going through the minds of the men on the drill floor in those last minutes. They were the ones closest to the well. They were the first to die.",
       CS(244.0, rate=0.5, grade="night"), tail=1.0),
    vo("e17", "On the night of April the twentieth, the well had been talking for almost two hours. In the pressure on a gauge. In two lines that should have matched. In a needle that rose when nothing was going in. By the time the mud came up through the floor, it was already too late to listen.",
       P("dw_fire2", [[1.04, 0.5, 0.5], [1.25, 0.5, 0.4]], grade="night", credit=USCG + " · April 21, 2010"), tail=1.5),
    vo("e18", "Eighty-seven days. Four point nine million barrels. Eleven men.",
       P("dw_fire1", [[1.18, 0.48, 0.42], [1.35, 0.48, 0.4]], grade="cool", credit=USCG + " · April 21, 2010"), tail=3.0),
    hold(10.0, dict(k="end", lines=["MACONDO", "Records quoted: National Commission on the BP Deepwater Horizon Oil Spill (2011), U.S. Chemical Safety Board Macondo report (2014–16), U.S. Department of the Interior",
                                    "Animation: U.S. Chemical Safety Board · Photos and video: U.S. Coast Guard, NASA, NOAA, U.S. EPA, DOE, USFWS, DVIDS (public domain) · Map data: Natural Earth",
                                    "Music: Kevin MacLeod (incompetech.com), CC BY 3.0 · Sources for every fact are listed in the description",
                                    "In memory of the eleven men who died on April 20, 2010"]), id="end"),
    hold(6.0, dict(k="brand", sub="Secret cases. Hidden truths.", sfx=[{"src": "boom1_far", "vol": 0.35, "at": 0.3}]), id="brand"),
]

MUSIC = [
    dict(at="o01", until="o04", src="mu_drone_d", vol=0.45, fin=20),
    dict(at="o04", until="open", src="mu_gathering_darkness", vol=0.28, fin=10),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="a01", until="a06", src="mu_echoes_of_time", vol=0.22),
    dict(at="a06", until="ch2", src="mu_interloper", vol=0.24),
    dict(at="b01", until="b08", src="mu_dark_walk", vol=0.22),
    dict(at="b08", until="b14", src="mu_ossuary_turn", vol=0.26),
    dict(at="c01", until="c09", src="mu_phantom_from_space", vol=0.26),
    dict(at="c09", until="ch4", src="mu_heartbreaking", vol=0.24),
    dict(at="d01", until="d07", src="mu_long_note_two", vol=0.24),
    dict(at="d07", until="ch5", src="mu_static_motion", vol=0.22),
    dict(at="e01", until="e06", src="mu_long_note_three", vol=0.24),
    dict(at="e06", until="e09", src="mu_darkest_child", vol=0.24),
    dict(at="e10", until="e15", src="mu_satiate_strings", vol=0.22),
    dict(at="e15", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="o01", src="wind", vol=0.18), dict(at="b10", src="subhum", vol=0.25), dict(at="c02", src="static", vol=0.12), dict(at="e18", src="subhum", vol=0.22)]

N = dict(fmt="hms", label="Local time · Mississippi Canyon 252")
DY = dict(fmt="days", label="Since the blowout · day 1 = April 20", hold=True)
CLK = [
    ("o01", D(1, 21, 40), N), ("o04", D(1, 21, 49, 0)), ("o05", D(1, 21, 49, 30), dict(hold=True)), ("open", None),
    ("a03", D(1, 7, 0), dict(hold=True)), ("a04", D(1, 7, 30), dict(hold=True)), ("a05", D(1, 15, 30), dict(hold=True)), ("a07", D(1, 17, 0)), ("a09", D(1, 18, 0)),
    ("a11", D(1, 19, 10)), ("a13", D(1, 19, 55)), ("a14", D(1, 20, 2)), ("ch2", None),
    ("b02", D(1, 20, 2)), ("b03", D(1, 21, 1)), ("b04", D(1, 21, 8)), ("b06", D(1, 21, 14)), ("b07", D(1, 21, 20)), ("b08", D(1, 21, 29)), ("b09", D(1, 21, 36)),
    ("b10", D(1, 21, 40)), ("b11", D(1, 21, 41)), ("b12", D(1, 21, 46)), ("b13", D(1, 21, 47, 30)), ("b14", D(1, 21, 49)), ("ch3", None),
    ("c01", D(1, 21, 49, 10)), ("c03", D(1, 21, 52)), ("c05", D(1, 21, 56), dict(hold=True)), ("c07", D(1, 22, 0)), ("c09", D(1, 23, 22)), ("c10", D(1, 23, 30), dict(hold=True)),
    ("c11", D(2, 1, 30)), ("c12", D(2, 2, 50), dict(hold=True)), ("c13", D(4, 12, 0), DY),
    ("ch4", None), ("d01", D(5, 12), DY), ("d02", D(9, 12), DY), ("d04", D(13, 12), DY), ("d05", D(18, 12), DY), ("d06", D(23, 12), DY), ("d07", D(38, 12), DY), ("d08", D(37, 12), DY),
    ("d10", D(40, 12), DY), ("ch5", None), ("e01", D(41, 12), DY), ("e02", D(44, 12), DY), ("e03", D(45, 12), DY), ("e04", D(57, 12), DY), ("e05", D(60, 12), DY), ("e06", D(84, 12), DY),
    ("e07", D(85, 12), DY), ("e09", D(87, 14, 25), DY), ("e11", D(106, 12), DY), ("e12", D(153, 12), DY), ("e13", None),
]
TL = dict(a=D(1, 17, 0), b=D(87, 18, 0), l0="APR 20", l1="JUL 15 · DAY 87",
          marks=[[D(1, 19, 55), "Test accepted"], [D(1, 21, 49), "Explosion", True], [D(3, 10), "Rig sinks"], [D(19, 12), "Dome fails"], [D(40, 12), "Top kill fails"], [D(45, 12), "Top hat"], [D(87, 14, 25), "Well capped", True]])

for b in SEQ:   # a block-level stamp goes on the block's first shot
    if "stamp" in b: b["shots"][0]["stamp"] = b.pop("stamp")
save(__file__, FID, "MACONDO", SEQ, MUSIC, SFX, clock=CLK, tl=TL)
