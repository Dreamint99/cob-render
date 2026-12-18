"""BARIC — the night a Serbian explosives factory blew up (12 Dec 2026). Writes baric.json.
  python src/usdoc/films/baric.py && python scripts/usdoc_make.py baric
Facts: baric.facts.md. All moving pictures are AI reconstructions (labelled on screen)."""
import json
from pathlib import Path
AIR = "AI RECONSTRUCTION"
AICR = "AI reconstruction · not real footage"
XL = "CLAIM ON X · UNVERIFIED"
_AIN = [0]
KBS = [[[1.04, 0.42, 0.52], [1.18, 0.58, 0.46]], [[1.18, 0.6, 0.45], [1.05, 0.4, 0.52]], [[1.05, 0.5, 0.6], [1.17, 0.5, 0.42]], [[1.16, 0.4, 0.45], [1.05, 0.6, 0.55]]]
def AI(v, ss=0.0, w=1, rate=0.75, **k):
    """full-bleed, steady AI shot: ping-pong source (40 s), slow Ken Burns pan/push, small corner label (steady)"""
    _AIN[0] += 1
    return dict(k="clip", v=v + "pp", ss=ss, w=w, rate=min(rate, 0.7), kb=KBS[_AIN[0] % 4], grade="none", steady=True, label=AIR, credit=AICR, **k)
def M(cam, w=1, **k): return dict(k="map", cam=cam, w=w, geo="world", relief=False, kx=0.71, **k)
def T(lines, w=1, **k): return dict(k="type", lines=lines, w=w, **k)
def Q(text, who, w=1, **k): return dict(k="quote", text=text, who=who, w=w, **k)
def S(sub, w=1, **k): return dict(k="stat", sub=sub, w=w, **k)
def DOC(head, lines, w=1, **k): return dict(k="doc", head=head, lines=lines, w=w, **k)
def POST(name, meta, text, w=1, **k): return dict(k="post", name=name, meta=meta, text=text, w=w, label=XL, **k)
def vo(id, text, *shots, **k): return dict(t="vo", id=id, text=text, shots=[x for x in shots if x], **k)
def hold(dur, *shots, **k): return dict(t="hold", dur=dur, shots=list(shots), **k)
def card(n, title, id=None): return dict(t="hold", id=id, dur=5.0, chapter=title, shots=[dict(k="card", kicker=n, title=title, sfx=[{"src": "boom_hit", "vol": 0.5, "at": 0.2}])])
BG, BA, OB, KG, TM = [20.46, 44.81], [20.262, 44.657], [20.20, 44.655], [20.91, 44.01], [21.23, 45.75]
SER = [[18.0, 46.5, 45], [20.6, 44.6, 260]]
LOC = [[20.6, 44.6, 260], [20.36, 44.73, 1500]]

SEQ = [
    hold(4.0, T(["DECEMBER 12, 2026 · 3:14 AM", "BARIČ, SERBIA"], sfx=[{"src": "subhum", "vol": 0.35}]), id="open", chapter="Cold open"),
    vo("o01", "At fourteen minutes past three on a Saturday morning, the fire brigade in Belgrade got a call. Something was wrong in Block A of a factory in Barič, a small town on the city's edge. Block A was where explosives were dried.",
       AI("ai_01", 0.0, w=1.2), AI("ai_03", 0.0)),
    vo("o02", "Firefighters were on their way within minutes. Twenty four minutes after that first call, seismographs across Serbia picked up a shock. Then another. And another.",
       AI("ai_04x", 0.0) if False else AI("ai_01", 3.5), AI("ai_08", 0.0, sfx=[{"src": "boom1_far", "vol": 0.5, "at": 2.5}])),
    hold(3.0, AI("ai_02", 1.0, rate=0.6, sfx=[{"src": "boom_hit", "vol": 0.7, "at": 0.2}])),
    vo("o03", "In fifteen minutes, more than ten detonations. The strongest registered as a magnitude two point eight earthquake. The fireball was seen, and heard, across the border in Romania.",
       S("detonations in fifteen minutes · Seismological Survey of Serbia", n=10, pre=">", w=1),
       M([[20.6, 44.9, 160], [20.8, 45.2, 110]], pins=[dict(ll=BA, name="Barič", sub="3:38 AM", at=0.05, red=True), dict(ll=BG, name="Belgrade", at=0.2), dict(ll=TM, name="Timișoara, Romania", at=0.45)], routes=[dict(pts=[BA, TM], at=0.4, d=0.4)], sfx="whoosh")),
    vo("o04", "By sunrise, fourteen people were dead. More than seventeen hundred had been hurt. And the question every Serbian was asking had no answer. Was this an accident? Or was it something else?",
       S("people killed", n=14, red=True), S("treated for injuries", n=1700, pre=">"), AI("ai_06", 0.0, w=1.2)),
    hold(7.0, dict(k="title", title="THE FIRST SPARK", sub="The night a Serbian explosives factory exploded", sfx=[{"src": "boom_hit", "vol": 0.6, "at": 0.3}, {"src": "riser", "vol": 0.25, "at": 0}]), id="title"),

    card("Chapter One", "The Factory", id="ch1"),
    vo("o05", "The factory is called Prva Iskra. In Serbian, it means The First Spark. It sits in Barič, a town of around six thousand people, roughly twenty to thirty kilometres southwest of central Belgrade.",
       M(LOC, pins=[dict(ll=BG, name="Belgrade", at=0.1), dict(ll=BA, name="Barič", sub="Prva Iskra", at=0.35, red=True), dict(ll=OB, name="Obrenovac", at=0.55, side="l")], routes=[dict(pts=[BG, BA], at=0.3, d=0.4)], sfx="whoosh", w=1.4),
       AI("ai_01", 1.0)),
    vo("o06", "It was founded in the late nineteen thirties, and began making explosives in 1946. It is state owned, part of Serbia's defence industry. It makes explosives for the army, for mining, and for road building. It also recycles high explosives taken out of old munitions.",
       T(["PRVA ISKRA · NAMENSKA", "FOUNDED 1938–39 · EXPLOSIVES SINCE 1946"], sfx="tick"), AI("ai_03", 2.0)),
    vo("o07", "According to analysts quoted by Reuters, it was one of the few factories left in Europe that produce T.N.T. And some of what it made, through middlemen in other countries, has ended up in Ukraine. Serbia denies sending weapons to Ukraine directly.",
       Q("One of Europe's few remaining facilities that produce TNT.", "Analysts, via Reuters · December 13, 2026", size=60),
       M([[20.6, 44.6, 260], [24.0, 48.0, 55]], pins=[dict(ll=BA, name="Barič", at=0.05, red=True), dict(ll=[30.5, 50.45], name="Ukraine", at=0.5)], sfx="whoosh")),
    vo("o08", "And this was not the factory's first disaster. In 1996, an explosion killed two workers. In 1999, NATO bombs hit it during the war over Kosovo. In 2006, another blast killed three workers and destroyed a production building.",
       dict(k="timeline", items=[["1939", "Founded"], ["1946", "Explosives"], ["1996", "2 killed"], ["1999", "NATO strikes"], ["2006", "3 killed"], ["2016", "Plant reopened"], ["2026", "?"]], focus=6, w=1.5, sfx="tick")),
    vo("o09", "Years ago, the factory's director told a Serbian broadcaster there had never been an accident directly in production, because production was a highly secured process.",
       Q("There has never been an accident directly in production, because production is a highly secured process.", "Stanoje Biočanin, director of Prva Iskra · to N1, as reported by Vreme", size=56), tail=1.0),

    card("Chapter Two", "Twenty-Four Minutes", id="ch2"),
    vo("o10", "Here is what we know about the night, from official statements. At three fourteen, the alarm. An emergency text message sent to phones across Belgrade later said an explosion had happened at three fourteen.",
       dict(k="timeline", items=[["03:14", "Call · Block A"], ["~03:25", "Crews arrive"], ["03:38", "1st detonation"], ["03:40", "Strongest · M2.8"], ["~03:53", ">10 blasts"]], focus=0, w=1.4), AI("ai_04", 0.0) if False else AI("ai_01", 5.0)),
    vo("o11", "The first fire crews from nearby Obrenovac arrived ten to twelve minutes later. According to reports, they were told there was no risk of an explosion in the drying section, and that the fire could be put out.",
       AI("ai_02", 0.0, rate=0.5), T(["“NO RISK OF EXPLOSION”", "WHAT CREWS WERE REPORTEDLY TOLD · UNCONFIRMED"])),
    vo("o12", "At three thirty eight, the first detonation. Two minutes later, the strongest. The blast wave flattened workshops, tore the roofs off houses and blew out windows for miles.",
       dict(k="timeline", items=[["03:14", "Call · Block A"], ["~03:25", "Crews arrive"], ["03:38", "1st detonation"], ["03:40", "Strongest · M2.8"], ["~03:53", ">10 blasts"]], focus=3, w=1),
       AI("ai_02", 4.0, rate=0.6, sfx=[{"src": "boom_hit", "vol": 0.6, "at": 0.4}]), AI("ai_06", 3.0)),
    vo("o13", "One of the firefighters, Vladimir Garić, forty one, was among the first on the scene. He did not come home. A police major, Milica Tešić, died at her family house in Barič. Officials say she lay over her two young sons to shield them.",
       AI("ai_07", 0.0, rate=0.6, w=1.3), T(["VLADIMIR GARIĆ · 41 · FIREFIGHTER", "MILICA TEŠIĆ · 39 · POLICE MAJOR"])),
    vo("o14", "Among the dead were neighbours whose houses stood against the factory fence, and a foreign worker, believed to be from Indonesia. Hospitals in Belgrade took in a new patient, the health minister said, every twenty six seconds.",
       AI("ai_06", 5.0, rate=0.5), Q("A new patient every 26 seconds.", "Zlatibor Lončar, Serbia's outgoing health minister", size=64)),
    vo("o15", "The whole town was evacuated. Power and gas were cut. Tap water was declared unsafe to drink. And the fire was still burning a day later, with smaller explosions going off inside the ruins.",
       S("residents of Barič evacuated", n=6000, pre="~"), AI("ai_05", 0.0) if False else AI("ai_01", 6.0, rate=0.5), tail=1.0),

    card("Chapter Three", "How It Happened", id="ch3"),
    vo("o16", "The factory's director, Stanoje Biočanin, says the first explosion happened in the building where explosives are dried. An automatic process, he said, which should have been absolutely safe. Then, a chain reaction.",
       AI("ai_03", 0.0, rate=0.6), Q("An automatic process that should have been absolutely safe.", "Stanoje Biočanin, factory director · December 12, 2026", size=58)),
    vo("o17", "The explosive being dried is reported to be hexogen, also called R.D.X. It is sensitive to impact, to friction, and to static electricity. That is why drying is one of the most delicate stages of production.",
       T(["RDX · HEXOGEN", "SENSITIVE TO IMPACT · FRICTION · STATIC ELECTRICITY"], sfx="tick"), AI("ai_03", 4.0, rate=0.6)),
    vo("o18", "A Serbian forensic engineer, Dragan Radmilac, gave three possible triggers. A faulty thermostat. A part falling onto the explosive. Or static electricity. But he said the real cause may never be known, because the building no longer exists.",
       DOC(["POSSIBLE TRIGGERS · EXPERT VIEW", "Dragan Radmilac, forensic engineer · to Insajder"], ["1. THERMOSTAT FAILURE IN THE DRYER", "2. A FALLING PART STRIKING THE EXPLOSIVE", "3. STATIC ELECTRICITY", "", "“THE BUILDING NO LONGER EXISTS.”"], hl=[dict(line=0, at=0.15, d=0.1), dict(line=1, at=0.35, d=0.1), dict(line=2, at=0.55, d=0.1), dict(line=4, at=0.8, d=0.1)], kb=[[1.0, 0.5, 0.4], [1.2, 0.5, 0.45]], sfx="page", w=1)),
    vo("o19", "His bigger question is why it spread. Under Serbian rules, he says, each building is licensed for a set amount of explosive, at a set distance from the next. One blast should never jump to the others. Either there was more explosive than allowed, or the safety distances were wrong.",
       M(LOC[1:] + [[20.262, 44.657, 4000]], pins=[dict(ll=BA, name="Block A", sub="drying", at=0.2, red=True)], w=1), Q("The explosion was not supposed to spread to other buildings.", "Dragan Radmilac, forensic engineer · to Insajder", size=58)),
    vo("o20", "The head of Serbia's military security agency said there were estimates that too much explosive may have been stored at the plant. How much, he said, is not yet known.",
       Q("Excessive amounts of explosives may have been stored.", "Nenad Nešović, director, Military Security Agency (VBA) · paraphrased by BBC Serbian", size=56), tail=0.8),

    card("Chapter Four", "Accident or Sabotage", id="ch4"),
    vo("o21", "But that same morning, the caretaker defence minister, Bratislav Gašić, said something that changed the story. For now, he said, the possibility of sabotage is not ruled out.",
       Q("For now, the possibility of sabotage is not ruled out.", "Bratislav Gašić, caretaker Defence Minister · December 12, 2026", size=62)),
    vo("o22", "Six hours later, a fire broke out at another state defence plant. Zastava TERVO, in Kragujevac, which builds armoured vehicles. The defence ministry said the fire was in an old paint shop that was being dismantled, and that no one was hurt. Serbian state television asked: two defence factories in a single day. A major coincidence?",
       M([[20.6, 44.6, 260], [20.6, 44.4, 230]], pins=[dict(ll=BA, name="Barič", sub="03:38", at=0.05, red=True), dict(ll=KG, name="Kragujevac", sub="Zastava TERVO · ~09:45", at=0.35, red=True)], routes=[dict(pts=[BA, KG], at=0.3, d=0.4)], sfx="whoosh", w=1.2),
       T(["“TWO DEFENCE-INDUSTRY FACTORIES IN A SINGLE DAY —", "A MAJOR COINCIDENCE?”  · SERBIAN STATE BROADCASTER RTS"])),
    vo("o23", "Across Europe, there is a pattern. Fires and blasts at sites linked to arming Ukraine. In Romania, Bulgaria, Estonia. Some have been blamed on Russia. Others have not. And in September, Moscow said weapons factories in Europe that supply Ukraine were potential targets.",
       M([[14.0, 47.0, 40], [15.0, 47.5, 35]], pins=[dict(ll=[25.6, 45.65], name="Brașov, Romania", sub="Sep · arson", at=0.1), dict(ll=[25.5, 42.7], name="Bulgaria", sub="Sep · depot fire", at=0.2), dict(ll=[24.75, 59.4], name="Estonia", sub="Nov · arson attempt", at=0.3), dict(ll=[-3.6, 37.18], name="Granada, Spain", sub="Oct · blast", at=0.4), dict(ll=BA, name="Barič", sub="Dec 12", at=0.55, red=True)], sfx="whoosh", w=1.3),
       Q("Weapons factories in European countries that produce arms for Ukraine are potential military targets for Russia.", "Maria Zakharova, Russian Foreign Ministry · September 2026", size=52)),
    vo("o24", "But Serbia's military security agency said it had no information pointing to sabotage, or to anyone from outside the factory. It also said it saw no link between Barič and Kragujevac. The investigation was handed to the prosecutors for organised crime.",
       Q("No information indicating sabotage or actions of actors outside the factory.", "Nenad Nešović, Military Security Agency (VBA), as reported by Vreme", size=56), T(["INVESTIGATION", "PUBLIC PROSECUTOR'S OFFICE FOR ORGANISED CRIME"])),
    vo("o25", "On social media, the gap has been filled with theories. We looked through posts on X. None of what follows is confirmed.",
       T(["WHAT PEOPLE ARE SAYING ON X", "CLAIMS · NOT VERIFIED"], sfx="tick"), tail=0.6),
    vo("o26", "One of the most shared Serbian posts claims, with ninety nine percent certainty, that only a detonator could have set off the explosive, and that the blast wiped out the factory's records. It offers no evidence.",
       POST("@BezStraha26279", "X · December 13, 2026 · unverified claim", "PRVA ISKRA — SABOTAGE. It is 99% certain that only a detonator could have set off the explosive… the explosion destroyed all documentation… (translated, shortened)")),
    vo("o27", "Neighbours have posted that they heard a smaller blast around three eleven, before the official timeline. Others shared the emergency text that said three fourteen. A satellite analyst posted Sentinel imagery showing much of the plant gone.",
       POST("@SasaSim52282348", "X · December 14, 2026 · unverified claim", "According to neighbours, the first smaller explosion at Prva Iskra happened at 3:11… (translated)"),
       POST("@InsiderGeo", "X · December 14, 2026", "Sentinel-2 imagery from 13 December shows how much of Serbia's Prva Iskra explosives plant in Barič was destroyed.")),
    vo("o28", "Some commentators point at Russia. Others point at the West, and at NATO, which bombed this same factory in 1999. One Belgrade professor asked whether a drone could have hit it. Officials have reported no evidence for any of it. The acting president, Aleksandar Čupić, asked people not to speculate.",
       AI("ai_01", 2.0, rate=0.5), Q("Serbians deserve the truth and timely information.", "Aleksandar Čupić, acting President of Serbia · December 13, 2026", size=60)),
    vo("o29", "And one detail raised questions. A retired Serbian general, Zdravko Ponoš, wrote that a Czech transport company was due to collect sixteen tonnes of high explosives from the plant that Monday. That, he wrote, won't be happening.",
       Q("That won't be happening.", "Zdravko Ponoš, retired general · on social media, via The New York Times", size=70), tail=0.8),

    card("Chapter Five", "What Remains", id="ch5"),
    vo("o30", "On Sunday, Serbia began three days of national mourning. People queued to give blood. The halls of Belgrade's fairground were turned into shelters for the families of Barič. One man, whose house stood five hundred metres from the plant, said: Barič does not exist any more.",
       AI("ai_06", 1.0, rate=0.6), Q("Baric does not exist any more.", "Nenad Jevdjenovic, resident · to AFP/AP/Reuters via Al Jazeera", size=66)),
    vo("o31", "The investigators still cannot reach the centre of the site. Unexploded material has to be cleared first. Until then, the main questions stay open. What started the fire in the drying building. Why one explosion became more than ten. And why houses so close to the fence were destroyed.",
       AI("ai_03", 3.0, rate=0.5), T(["WHAT STARTED THE FIRE?", "WHY DID IT SPREAD?", "WHY SO CLOSE TO HOMES?"], left=True, sfx="tick")),
    vo("o32", "For now, the official answer is the same as it was at sunrise. The cause is unknown.",
       dict(k="stat", big="CAUSE UNKNOWN", size=130, sub="investigation ongoing · as of December 14, 2026"), tail=1.2),
    vo("o33", "At three fourteen on a Saturday morning, a call came in from Block A. Twenty four minutes later, a town of six thousand people woke up to a different life.",
       AI("ai_07", 3.0, rate=0.5), AI("ai_01", 0.0, rate=0.6), tail=2.5),
    hold(9.0, dict(k="end", lines=["In memory of the fourteen people who died in Barič.", "Facts as reported by Reuters, AP, AFP, BBC Serbian, Vreme, B92 and Serbian officials, Dec 12–14, 2026",
                                   "All moving images are AI reconstructions, not footage of the event · X posts shown are unverified claims",
                                   "Sources for every fact are listed in the description"]), id="end"),
    hold(6.0, dict(k="brand", sub="Secret cases. Hidden truths.", sfx=[{"src": "boom1_far", "vol": 0.35, "at": 0.3}]), id="brand"),
]
MUSIC = [
    dict(at="open", until="o03", src="mu_drone_d", vol=0.5, fin=30),
    dict(at="o03", until="title", src="mu_gathering_darkness", vol=0.3, fin=20),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="o05", until="ch2", src="mu_long_note_two", vol=0.26),
    dict(at="o10", until="o16", src="mu_ossuary_air", vol=0.26),
    dict(at="o16", until="ch4", src="mu_interloper", vol=0.24),
    dict(at="o21", until="ch5", src="mu_dark_walk", vol=0.22),
    dict(at="o30", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="o02", src="subhum", vol=0.25)]
FILM = dict(id="baric", title="THE FIRST SPARK", voice=dict(ref="fd176117735446968cca7911ee4da42b", speed=1.0, name="DEEP STORY (fish.audio library voice)"),
            seq=SEQ, music=MUSIC, sfx=SFX, credits={})
Path(__file__).with_suffix(".json").write_text(json.dumps(FILM, ensure_ascii=False, indent=1), encoding="utf-8")
print("blocks", len(SEQ), "words", sum(len(b["text"].split()) for b in SEQ if b["t"] == "vo"))
