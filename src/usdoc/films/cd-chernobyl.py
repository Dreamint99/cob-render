"""COUNTDOWN · CHERNOBYL — the night of 25–26 April 1986, minute by minute. Writes cd-chernobyl.json.
  python src/usdoc/films/cd-chernobyl.py && python scripts/cd_make.py cd-chernobyl [--no-vo] [--check]
Facts: cd-chernobyl.facts.md · media licences: cd-chernobyl.sources.md. Story clock = seconds since 25 April 1986 00:00 local.
"""
import sys; sys.path.insert(0, "src/countdown")
from cdlib import *

IAEA, USF = "IAEA Imagebank, CC BY-SA 2.0", "IAEA Imagebank / USFCRFC, CC BY-SA 2.0"
I7, I7A = "IAEA INSAG-7 (1992)", "IAEA INSAG-7, Annex I (USSR commission)"
WILLIS = "Carl Willis, CC BY 3.0"
def D(h, m=0, s=0): return hms(h, m, s)          # 25 April = hours 0–23, 26 April = 24–47, 27 April = 48–71 ...
def DAY(d, h=0, m=0): return (d - 1) * 86400 + h * 3600 + m * 60   # DAY 1 = 25 April

# places (lon, lat)
CHNPP, PRIP, KIEV, MINSK, MOSC, FORS, STOCK, IGN = [30.10, 51.39], [30.05, 51.405], [30.52, 50.45], [27.56, 53.90], [37.62, 55.75], [18.17, 60.40], [18.07, 59.33], [26.65, 55.60]
def EU(cam, w=1, **k): return MAP("europe", cam, w=w, **k)

# ---------- reusable reconstructions ----------
def ellipse(cx, cy, rx, ry, n=48, a0=0, a1=360):
    import math
    return [[cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))] for i in range(n + 1)]

def CORE(**k):
    """isometric-ish RBMK core: graphite cylinder pierced by channels, upper plate, water in, steam out"""
    top = ellipse(0, 7, 5.9, 1.5)
    front = [[-5.9, 0]] + [[-5.9, 7]] + ellipse(0, 7, 5.9, 1.5, 24, 180, 360)[1:] + [[5.9, 0]] + ellipse(0, 0, 5.9, 1.5, 24, 360, 180)[1:]
    plate = ellipse(0, 8.1, 6.6, 1.65)
    chans = [dict(pts=[[x, -1.5 * (1 - (x / 5.9) ** 2) ** 0.5], [x, 7 - 1.5 * (1 - (x / 5.9) ** 2) ** 0.5]], col="dim", w=1.2, at=0.08 + 0.02 * i, d=0.12) for i, x in enumerate([-5, -3.75, -2.5, -1.25, 0, 1.25, 2.5, 3.75, 5])]
    return PROF([-12, -4, 12, 11], tilt=10, bg="dark", head=k.pop("head", "RBMK-1000 · Chernobyl Unit 4"), tag=RECON,
                polys=[dict(pts=front, fill="#24262a", stroke="dim", at=0.0), dict(pts=top, fill="#34373c", stroke="dim", at=0.02),
                       dict(pts=plate, fill="metal", stroke="dim", at=0.3, op=0.9)],
                paths=chans + [dict(pts=[[-8.5, -2.5], [-3.75, -2.5], [-3.75, 7.6]], col="blue", w=4, at=0.45, d=0.25, head=True),
                               dict(pts=[[3.75, 7.6], [3.75, 9.8], [8.5, 9.8]], col="white", w=4, at=0.62, d=0.2, head=True, dash="10 8")],
                pins=[dict(p=[-5.9, 3.5], name="Graphite", sub="about 1,200 tonnes", at=0.15, side="l"),
                      dict(p=[0, 3.0], name="Fuel channels", sub="uranium fuel inside", at=0.25),
                      dict(p=[6.6, 8.1], name="Upper plate", sub="about 1,000 tonnes", at=0.34),
                      dict(p=[-8.5, -2.5], name="Water in", at=0.47, side="l"), dict(p=[8.5, 9.8], name="Steam out", sub="to the turbines", at=0.66, up=True)],
                bands=[dict(y=0, label="CORE BOTTOM"), dict(y=7, label="7 M")], src="Schematic · dimensions: IAEA INSAG-7, World Nuclear Association", **k)

def LOOP(**k):
    import math
    pts = [[4.2 * math.cos(math.radians(90 - 360 * i / 64)), 4.2 * math.sin(math.radians(90 - 360 * i / 64))] for i in range(65)]
    return PROF([-12, -6.5, 12, 6.5], bg="dark", head="Positive void coefficient", sub="Why steam made this reactor stronger", tag=RECON,
                paths=[dict(pts=pts, col="red", w=3, at=0.12, d=0.75, glow=True, lin=True)],
                pins=[dict(p=[0, 4.2], name="More water boils", sub="steam replaces water", at=0.15, up=True),
                      dict(p=[4.2, 0], name="Fewer neutrons absorbed", sub="steam absorbs less than water", at=0.32),
                      dict(p=[0, -4.2], name="Chain reaction speeds up", sub="more power", at=0.5),
                      dict(p=[-4.2, 0], name="More heat", sub="so more water boils", at=0.68, side="l", col="red")],
                marker=dict(path=0, at=0.12, d=0.75, lin=True), src="Physics as described in IAEA INSAG-7, section 2.1", **k)

def ROD(after=False, **k):
    """one channel: absorber, 1.25 m water gap, 4.5 m graphite displacer, 1.25 m water — withdrawn (A) and first moments after AZ-5 (B)"""
    def chan(x0, dy, hot):
        w = 0.9
        r = lambda y0, y1, fill, at, **o: dict(pts=[[x0, y0 + dy], [x0 + w, y0 + dy], [x0 + w, y1 + dy], [x0, y1 + dy]], fill=fill, at=at, stroke="dim", sw=1, **o)
        out = [dict(pts=[[x0 - 0.15, -0.6], [x0 + w + 0.15, -0.6], [x0 + w + 0.15, 13.5], [x0 - 0.15, 13.5]], fill="#141619", stroke="dim", at=0.0),
               r(7.0, 13.2, "#4a4f57", 0.1), r(5.75, 7.0, "water", 0.16), r(1.25, 5.75, "#5b5e63", 0.22)]
        if not hot: out.append(r(0, 1.25, "water", 0.28))
        if hot: out.append(dict(pts=[[x0 - 0.15, -0.6 + 0.6], [x0 + w + 0.15, 0], [x0 + w + 0.15, 1.25], [x0 - 0.15, 1.25]], fill="hot", at=0.62, d=0.1, op=0.85))
        return out
    polys = [dict(pts=[[-6, 0], [6, 0], [6, 7], [-6, 7]], fill="rgba(232,176,75,0.05)", stroke="dim", at=0)] + chan(-3.2, 0, False) + chan(2.3, -1.25, True)
    return PROF([-10, -1.5, 10, 14], bg="dark", head="The control rod flaw", sub="The 'positive scram'", tag=RECON,
                polys=polys, paths=[dict(pts=[[3.75, 13.8], [3.75, 12.6]], col="red", w=3, at=0.45, d=0.15, head=True)],
                pins=[dict(p=[-3.2, 10.0], name="Absorber", sub="withdrawn, above the core", at=0.12, side="l"),
                      dict(p=[-3.2, 6.4], name="Water gap", sub="1.25 m", at=0.18, side="l"),
                      dict(p=[-3.2, 3.5], name="Graphite displacer", sub="sits in the core", at=0.24, side="l"),
                      dict(p=[-3.2, 0.6], name="Water", sub="bottom 1.25 m", at=0.3, side="l"),
                      dict(p=[3.2, 11.4], name="AZ-5: rod starts down", sub="first moments", at=0.48),
                      dict(p=[3.2, 0.6], name="Graphite pushes water out", sub="reactivity rises at the bottom", at=0.64, col="red")],
                bands=[dict(y=7, label="CORE TOP"), dict(y=0, label="CORE BOTTOM")], src="Schematic after IAEA INSAG-7, section 2.2 and Fig. 1", **k)

def AXIAL(**k):
    before = [[0.2, 0], [1.6, 1.0], [2.8, 1.7], [1.5, 3.2], [1.1, 3.6], [1.6, 4.2], [3.4, 5.4], [2.2, 6.4], [0.3, 7]]
    after = [[0.5, 0], [9.5, 1.0], [7.0, 2.0], [2.0, 2.8], [0.6, 3.8], [0.3, 5.5], [0.1, 7]]
    return PROF([-2, -0.8, 12, 7.8], bg="dark", head="Where the power went", sub="Power along the height of the core", tag=RECON, vex=1,
                polys=[dict(pts=[[0, 0], [0.04, 0], [0.04, 7], [0, 7]], fill="#5b5e63", at=0)],
                paths=[dict(pts=before, col="amber", w=4, at=0.08, d=0.3), dict(pts=after, col="red", w=5, at=0.5, d=0.35, glow=True)],
                pins=[dict(p=[3.4, 5.4], name="Before AZ-5", sub="two humps, upper and lower", at=0.3), dict(p=[9.5, 1.0], name="Seconds after", sub="almost all of it in the bottom ~2 m", at=0.8, col="red", side="l")],
                bands=[dict(y=7, label="TOP OF CORE"), dict(y=0, label="BOTTOM")], src="Schematic of the calculations reported in INSAG-7, Annex I", **k)

def BLAST(**k):
    bld = [[-30, 0], [30, 0], [30, 50], [-30, 50]]
    vault = [[-14, 14], [14, 14], [14, 30], [-14, 30]]
    return PROF([-45, -15, 45, 75], bg="dark", head="01:23:44 · Unit 4", sub="Two explosions, two to three seconds apart", tag=RECON,
                polys=[dict(pts=[[-45, -15], [45, -15], [45, 0], [-45, 0]], fill="rock", at=0), dict(pts=bld, fill="#1c1e21", stroke="dim", at=0),
                       dict(pts=vault, fill="#26282c", stroke="dim", at=0), dict(pts=[[-11, 16], [11, 16], [11, 27], [-11, 27]], fill="hot", at=0.05, op=0.9),
                       dict(pts=[[-30, 50], [30, 50], [30, 52], [-30, 52]], fill="metal", at=0, op=0.8),
                       dict(pts=[[-13, 40], [11, 47], [10.4, 49], [-13.6, 42]], fill="metal", stroke="red", at=0.3, d=0.02),
                       dict(pts=[[-30, 50], [-8, 50], [-6, 58], [-30, 56]], fill="#0a0b0c", at=0.3, d=0.02)],
                circles=[dict(c=[x, y], r=0.9, kind="core", at=0.55 + i * 0.03) for i, (x, y) in enumerate([[-20, 62], [6, 66], [18, 58], [-4, 70], [26, 64], [-28, 60], [12, 72]])],
                pins=[dict(p=[0, 22], name="Reactor core", at=0.06), dict(p=[11, 47], name="Upper plate lifted", sub="about 1,000 tonnes", at=0.34, col="red"),
                      dict(p=[18, 58], name="Graphite and fuel thrown out", sub="second explosion", at=0.6, col="red")],
                src="Schematic after World Nuclear Association · not to scale", **k)

def POOLS(**k):
    return PROF([-45, -30, 45, 50], bg="dark", head="Under the reactor", sub="The bubbler pools", tag=RECON,
                polys=[dict(pts=[[-45, -30], [45, -30], [45, 0], [-45, 0]], fill="rock", at=0), dict(pts=[[-30, 0], [30, 0], [30, 45], [-30, 45]], fill="#1c1e21", stroke="dim", at=0),
                       dict(pts=[[-14, 22], [14, 22], [14, 36], [-14, 36]], fill="#26282c", stroke="dim", at=0), dict(pts=[[-11, 24], [11, 24], [9, 31], [-10, 30]], fill="hot", at=0.05),
                       dict(pts=[[-26, 2], [26, 2], [26, 13], [-26, 13]], fill="water", at=0.1, rise=[2, 13], rat=0.1, rd=0.3),
                       dict(pts=[[-26, 14], [26, 14], [26, 19], [-26, 19]], fill="#202226", stroke="dim", at=0.1)],
                paths=[dict(pts=[[-4, 24], [-5, 21], [-3, 18], [-4, 15]], col="red", w=6, at=0.45, d=0.3, glow=True, head=True)],
                pins=[dict(p=[0, 28], name="Ruined core", sub="still very hot", at=0.06), dict(p=[26, 8], name="Bubbler pools", sub="pressure-suppression water", at=0.2),
                      dict(p=[-26, 16], name="The fear", sub="molten material reaches the water", at=0.6, col="red", side="l")],
                src="Schematic after IAEA INSAG-7 section 2.10 and documented accounts · not to scale", **k)

# ---------- charts ----------
PW_DAY = CHART("Unit 4 · reactor thermal power", [0, 25.6], [10, 5000],
               [dict(pts=[[0, 3200], [1.1, 3200], [3.78, 1600], [23.17, 1600], [24.08, 720], [24.47, 500], [24.5, 30], [24.8, 120], [25.0, 200], [25.39, 200]], col="amber", unit=" MW", w=4, at=0.08, d=0.8)],
               sub="25 April 01:00 to 26 April 01:23 · log scale", log=True,
               yt=[[30, "30"], [200, "200"], [700, "700"], [1600, "1,600"], [3200, "3,200"]], xt=[[1.1, "01:06"], [14, "14:00"], [23.17, "23:10"], [24.47, "00:28"], [25.39, "01:23"]],
               lines=[dict(y=700, label="power the test plan called for", col="white", at=0.6)], marks=[dict(x=14, label="test postponed", at=0.35), dict(x=24.47, label="power falls", col="red", at=0.7, dy=40)],
               src="IAEA INSAG-7 Annex I · World Nuclear Association")
PW_SEC = CHART("The last seconds · reactor thermal power", [0, 50], [100, 20000],
               [dict(pts=[[0, 200], [4, 200], [40, 200], [42, 300], [43, 530], [44, 1800], [45, 6000]], col="red", unit=" MW", w=5, at=0.1, d=0.75)],
               sub="Seconds after 01:23:00 · log scale", log=True,
               yt=[[200, "200"], [530, "530"], [3200, "3,200"], [6000, "~6,000"]], xt=[[4, "01:23:04"], [40, "01:23:40"], [45, "01:23:45"]],
               lines=[dict(y=3200, label="full design power", col="white", at=0.5)], marks=[dict(x=4, label="test begins", at=0.15), dict(x=40, label="AZ-5", col="red", at=0.6)],
               src="Recorded 200 MW and 530 MW; then 'about 30 times' the initial power in one calculation (INSAG-7, Annex I) · exact peak unknown")

SEQ = [
    # ================= COLD OPEN =================
    hold(3.2, T(["26 APRIL 1986 · 01:23:39", "UNIT 4"], sfx=[{"src": "subhum", "vol": 0.35}]), id="open", chapter="Cold open"),
    vo("c01", "Twenty-three minutes past one in the morning. Unit Four of the Chernobyl nuclear power plant is in the middle of a test. On the desk is a button marked A Z five. Press it, and every control rod drops into the core.",
       C("ch_v_cr4", 20.0, grade="cool", credit="The Unit 4 control room today · " + WILLIS, w=1.2),
       P("ch_staff", [[1.05, 0.55, 0.5], [1.3, 0.6, 0.55]], grade="bw", credit="Chernobyl operator at the panel, 1986 · " + USF)),
    vo("c02", "At one twenty-three and forty seconds, the senior reactor control engineer pressed it. It was supposed to shut the reactor down.",
       P("ch_staff", [[1.3, 0.6, 0.55], [1.7, 0.7, 0.6]], grade="bw", credit=USF),
       GAUGE("Unit 4 · 01:23:40 → 01:23:43", [g("Reactor thermal power", 200, 530, " MW", mx=600, danger=500, at=0.35, d=0.5)], src=I7A), tail=0.3),
    vo("c03", "Three seconds later, alarms. The power was climbing, and fast. By later calculations, in about five seconds it rose several tens of times. Then the reactor blew apart.",
       PW_SEC, tail=0.2),
    hold(1.6, dict(k="type", lines=[""], sfx=[{"src": "boom_hit", "vol": 0.7}, {"src": "boom1_far", "vol": 0.5, "at": 0.4}])),
    vo("c04", "The button didn't stop the reactor. Years later, the I A E A's safety advisers concluded it may well have been the decisive push that destroyed it.",
       P("ch_u4first", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.55]], grade="bw", credit="Unit 4, as the first clean-up crews saw it, 1986 · " + USF),
       DOC(["INSAG-7 · THE CHERNOBYL ACCIDENT: UPDATING OF INSAG-1", "INTERNATIONAL ATOMIC ENERGY AGENCY · 1992 · SECTION 4.1"],
           ["The scram just before the sharp rise in power", "that destroyed the reactor may well have been", "the decisive contributory factor."],
           hl=[dict(line=0, at=0.25, d=0.12), dict(line=1, at=0.4, d=0.12), dict(line=2, at=0.55, d=0.12)], kb=[[1.0, 0.5, 0.3], [1.25, 0.5, 0.3]], credit=I7)),
    vo("c05", "Three kilometres away, forty-nine thousand people slept in Pripyat. They wouldn't be told to leave for a day and a half. The world wouldn't hear for almost three days.",
       P("ch_pripold", [[1.04, 0.5, 0.5], [1.18, 0.6, 0.45]], grade="bw", credit="Pripyat before the accident · " + USF),
       P("ch_priproof", [[1.04, 0.5, 0.55], [1.16, 0.55, 0.5]], grade="cool", credit="Pripyat, with the plant on the horizon · Hnapel, CC0")),
    vo("c06", "So how does the button meant to stop a reactor make it explode? The answer starts a day earlier, with a test.",
       C("ch_v_cr4", 60.0, grade="cool", credit="The Unit 4 control room today · " + WILLIS, rate=0.8), tail=0.6),
    hold(3.6, OPEN(), id="ident"),
    hold(7.5, dict(k="title", title="CHERNOBYL", sub="The night of 25–26 April 1986, minute by minute", sfx=[{"src": "boom_hit", "vol": 0.6, "at": 0.3}, {"src": "riser", "vol": 0.25, "at": 0}]), id="title"),

    # ================= CHAPTER 1 · THE TEST =================
    card("Chapter One", "The Test", id="ch1"),
    vo("s01", "The Chernobyl plant stands in the forests of northern Ukraine, about a hundred and ten kilometres north of Kiev, and ten kilometres from the border with Belarus. In 1986 it was part of the Soviet Union. It had four working reactors. Units Three and Four were completed in 1983.",
       EU([[24.0, 53.5, 90], [30.1, 51.2, 520]], pins=[dict(ll=CHNPP, name="Chernobyl NPP", at=0.4, red=True), dict(ll=KIEV, name="Kiev", at=0.55, side="l"), dict(ll=MINSK, name="Minsk", at=0.6)],
          labels=[dict(ll=[31.5, 49.3], text="Ukrainian SSR", at=0.3), dict(ll=[28.0, 52.9], text="Byelorussian SSR", at=0.3)], dist=dict(a=CHNPP, b=KIEV, at=0.7, text="~110 KM", dx=90), sfx="whoosh", w=1.3),
       P("ch_plant86", [[1.04, 0.5, 0.5], [1.18, 0.55, 0.45]], grade="bw", credit="The plant before the accident · " + USF)),
    vo("s02", "Just three kilometres away was Pripyat, a new town built for the plant's workers and their families. In 1984, an American reconnaissance satellite photographed both from orbit.",
       P("ch_kh84", [[1.0, 0.5, 0.5], [1.6, 0.5, 0.5]], grade="bw", credit="Pripyat and the plant, 1984 · U.S. reconnaissance satellite, USGS (public domain)", w=1.3),
       P("ch_entr", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.45]], grade="bw", credit="The plant's entrance sign · " + USF)),
    vo("s03", "Each reactor was an R B M K, a Soviet design. A cylinder of graphite seven metres tall and nearly twelve metres across, about twelve hundred tonnes of it, pierced by channels. Inside the channels, uranium fuel. Through them, water, which boils into steam to drive the turbines. At full power, one reactor made three thousand two hundred megawatts of heat.",
       CORE(w=1.6), C("ch_v_hall", 10.0, grade="cool", credit="Reactor hall of Unit 2, the same design · " + WILLIS)),
    vo("s04", "Two things about this design matter tonight. The first is steam. Water soaks up neutrons. Steam soaks up fewer. So in this reactor, when more water boils, the chain reaction can speed up. More power, more heat, more boiling. Engineers call it a positive void coefficient.",
       LOOP(w=1.5), P("ch_hall", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="archive", credit="Top of an RBMK reactor, Leningrad plant · Alexey Danichev / RIA Novosti, CC BY-SA 3.0")),
    vo("s05", "Normally, other effects kept that in check. But on the night of the accident, the investigators later found, both the void coefficient and the reactor's overall power coefficient had turned positive.",
       DOC(["INSAG-7 · SECTION 2.1 · PHYSICS DESIGN", "INTERNATIONAL ATOMIC ENERGY AGENCY · 1992"],
           ["Thus, although the void coefficient of reactivity", "varied over a wide range from negative to positive values ...", "", "At the time of the accident, the void and power", "coefficients of reactivity were both positive."],
           hl=[dict(line=3, at=0.45, d=0.12), dict(line=4, at=0.58, d=0.12)], kb=[[1.0, 0.5, 0.35], [1.2, 0.5, 0.45]], credit=I7)),
    vo("s06", "The second thing is in the control rods. Below each rod's absorber hung a graphite tip, a displacer, with a gap of water one and a quarter metres long in between. When a fully raised rod began to fall, for the first moments, the graphite pushed water out of the bottom of the core. That added reactivity, right at the bottom. It would become known as the positive scram.",
       ROD(w=1.8), C("ch_v_hall", 35.0, grade="cool", credit="Top of the reactor, Unit 2, the same design · " + WILLIS, w=0.8)),
    vo("s07", "And the rods were slow. Starting from fully out, the emergency rods took eighteen seconds to reach the bottom.",
       S("seconds for the emergency rods to go all the way in", n=18, srcl="IAEA INSAG-7, section 2.3")),
    vo("s08", "None of this was unknown. The effect had been spotted in 1983, at another R B M K plant, Ignalina, in Lithuania. The chief designer told the other plants, and said the rods would be changed. According to the I A E A, the changes were never made.",
       EU([[30.1, 51.2, 520], [28.0, 53.5, 160]], pins=[dict(ll=IGN, name="Ignalina NPP", sub="positive scram identified, 1983", at=0.35), dict(ll=CHNPP, name="Chernobyl", at=0.1, red=True)], routes=[dict(pts=[IGN, CHNPP], at=0.5, d=0.3)], sfx="whoosh"),
       DOC(["INSAG-7 · SECTION 4.1", "INTERNATIONAL ATOMIC ENERGY AGENCY · 1992"],
           ["...first been identified at the Ignalina RBMK plant", "in the Lithuanian Republic in 1983 ...", "and stated that design changes would be made", "to correct the problem, he made no such changes"],
           hl=[dict(line=0, at=0.2, d=0.1), dict(line=1, at=0.3, d=0.1), dict(line=3, at=0.6, d=0.12)], kb=[[1.0, 0.5, 0.35], [1.2, 0.5, 0.45]], credit=I7), tail=0.8),
    vo("s09", "The test itself was about electricity. If the plant ever lost outside power, the pumps driving cooling water through the reactor would stop, until backup generators came on. The question was how long a turbine, spinning down on its own momentum, could keep those pumps going.",
       P("ch_turb2", [[1.04, 0.5, 0.5], [1.18, 0.4, 0.5]], grade="cool", credit="Turbine hall of Unit 4, 2013 · " + IAEA),
       C("ch_v_mcp", 20.0, grade="cool", credit="Main circulation pumps of Unit 3, the same design · " + WILLIS)),
    vo("s10", "It was set for the twenty-fifth of April, as Unit Four was coming off line for maintenance. At six minutes past one that morning, the operators started lowering the power. By a quarter to four, the reactor was at half power. Sixteen hundred megawatts.",
       GAUGE("25 April · power reduction", [g("Reactor thermal power", 3200, 1600, " MW", mx=3200, at=0.3, d=0.6)], sub="01:06 → 03:47", src="World Nuclear Association, sequence of events"),
       P("ch_cr1", [[1.04, 0.5, 0.5], [1.2, 0.45, 0.5]], grade="cool", credit="A control room of the same type (Unit 1), Chernobyl · Carl Willis, CC BY-SA 3.0")),
    vo("s11", "At two in the afternoon, as the test procedure allowed, they disconnected the reactor's emergency core cooling system. Then the grid controller in Kiev called. The city needed the electricity. The test would have to wait.",
       BOARD("25 April · 14:00 · Unit 4", [["THERMAL POWER", "1,600 MW", "1,600 MW", None, False], ["EMERGENCY CORE COOLING", "CONNECTED", "DISCONNECTED", 0.25, True], ["TURBINE RUN-DOWN TEST", "SCHEDULED", "POSTPONED", 0.62, True], ["REQUESTED BY", "", "KIEV GRID CONTROLLER", 0.62, False]], src=I7A)),
    vo("s12", "So here is the first choice of the day. Put the emergency cooling back while they wait, or leave it off. They left it off.",
       DEC("Decision point 1", "25 APR · 14:00", "Kiev wants the power. Keep waiting at half power with the emergency cooling disconnected?", ["Reconnect emergency cooling while waiting", "Wait at half power, cooling left off"], 1, note="INSAG-7: about 11 hours at half power with the ECCS blocked")),
    vo("s13", "Unit Four ran on at half power, with a vital safety system out of service, for about eleven hours. The I A E A's advisers later called it indicative of an absence of safety culture.",
       Q("Indicative of an absence of safety culture.", "IAEA INSAG-7, 1992, on the 11 hours at half power with the ECCS blocked"),
       P("ch_cr3", [[1.04, 0.5, 0.5], [1.16, 0.6, 0.5]], grade="cool", credit="The identical control room of Unit 3 · " + IAEA)),
    vo("s14", "And while it waited, the reactor was changing. Running at reduced power, it was filling with xenon, a by-product that soaks up neutrons. To hold the power, the operators had to pull rods out. They were supposed to keep the equivalent of at least fifteen rods in the core. That morning, the records show, it had already dipped to about thirteen.",
       GAUGE("Operating reactivity margin", [g("Rods in the core, equivalent", 26, 13.2, " rods", mx=40, danger=15, below=True, dp=1, at=0.35, d=0.5)], sub="25 April · 07:10", src=I7A),
       P("ch_kursk", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.55]], grade="archive", credit="Central hall of an RBMK, Kursk plant · Sergey Pyatakov / RIA Novosti, CC BY-SA 3.0")),
    vo("s15", "At ten past eleven at night, Kiev released the plant, and the power reduction started again. Just after midnight, a new shift came on. At the reactor control desk, Senior Reactor Control Engineer Leonid Toptunov. The shift foreman, Alexander Akimov. Supervising the test, the deputy chief engineer, Anatoly Dyatlov.",
       P("ch_staff", [[1.04, 0.5, 0.5], [1.2, 0.4, 0.5]], grade="bw", credit="Chernobyl operators at work, 1986 (not the night shift) · " + USF),
       T(["LEONID TOPTUNOV · SENIOR REACTOR CONTROL ENGINEER", "ALEXANDER AKIMOV · SHIFT FOREMAN", "ANATOLY DYATLOV · DEPUTY CHIEF ENGINEER"], left=True, sfx="tick"), tail=0.8),

    # ================= CHAPTER 2 · THIRTY MEGAWATTS =================
    card("Chapter Two", "Thirty Megawatts", id="ch2"),
    vo("t01", "Five past midnight. The twenty-sixth of April. The reactor is at seven hundred and twenty megawatts and falling. The plan calls for about seven hundred.",
       PW_DAY),
    vo("t02", "At twenty-eight minutes past midnight, during a switch between control systems, the power drops away. Not to seven hundred. To thirty megawatts. Almost nothing. The neutron power, the Soviet commission wrote, fell to zero.",
       GAUGE("26 April · 00:28", [g("Reactor thermal power", 500, 30, " MW", mx=3200, at=0.3, d=0.4, red=True)], src=I7A),
       C("ch_v_cr4", 100.0, grade="cool", credit="The Unit 4 control room today · " + WILLIS, rate=0.8)),
    vo("t03", "Why it fell is still argued about. The first international report, in 1986, blamed an operator error. Later Soviet reports said there was no error as such. The commission spoke of an unknown cause. Dyatlov said the system wasn't working properly.",
       DOC(["THE POWER DROP AT 00:28 · TWO ACCOUNTS", "INSAG-1 (1986) · INSAG-7 AND SOVIET COMMISSION (1991–92)"],
           ["INSAG-1:  the fall in power to 30 MW(th) was due", "          to an operator error.", "", "SCSSINP commission:  an unknown cause and", "          inability to control the power.", "", "A.S. Dyatlov:  the system not working properly."],
           hl=[dict(line=0, at=0.2, d=0.1), dict(line=3, at=0.45, d=0.1), dict(line=6, at=0.7, d=0.1)], kb=[[1.0, 0.5, 0.35], [1.2, 0.5, 0.4]], credit="Summarised from IAEA INSAG-7, section 3(3)", w=1.4),
       P("ch_cr3", [[1.25, 0.35, 0.5], [1.4, 0.3, 0.5]], grade="cool", credit="Control room of Unit 3, the same type · " + IAEA, w=0.7)),
    vo("t04", "Either way, this is the second choice of the night. A reactor that has almost stopped, full of xenon, is very hard to bring back. The safe thing was to call off the test. Instead, they pulled out more rods to bring the power back up.",
       DEC("Decision point 2", "26 APR · 00:30", "Power has collapsed to 30 megawatts. Abandon the test, or bring the power back and carry on?", ["Shut down, call off the test", "Pull rods, raise power, carry on"], 1, note="INSAG-7: 'the operating staff did not stop and think'")),
    vo("t05", "By one in the morning, the power was back up to about two hundred megawatts, and there it stayed. Not seven hundred. Two hundred. The I A E A's advisers later wrote that the staff did not stop and think. On the spot, they changed the conditions of the test.",
       Q("When the reactor power could not be restored to the intended level of 700 MW(th), the operating staff did not stop and think.", "IAEA INSAG-7, 1992"),
       GAUGE("26 April · 01:00", [g("Reactor thermal power", 30, 200, " MW", mx=3200, at=0.2, d=0.4), g("Power the test plan called for", 700, 700, " MW", mx=3200, at=0.2, d=0.1)], src="World Nuclear Association · IAEA INSAG-7")),
    vo("t06", "By then, the minimum margin of fifteen rods had been broken. The operator most likely didn't know by how much. The computer that worked it out, called SKALA, sat about fifty metres from the control desk. It took ten to fifteen minutes per calculation. And during the test, it became unreliable.",
       P("ch_cr1", [[1.2, 0.5, 0.4], [1.4, 0.45, 0.35]], grade="cool", credit="Operator's console and core display, Unit 1 · Carl Willis, CC BY-SA 3.0"),
       S("minutes for the computer to calculate the rod margin", big="10–15", srcl="IAEA INSAG-7, section 2.5")),
    vo("t07", "At three minutes past one, and again at seven past, two more main circulation pumps were switched on. Now all eight were running. The flow went beyond its allowed limits. The water levels in the steam drums swung toward their emergency marks, and the operators fought them with feedwater, and with more rods.",
       BOARD("26 April · 01:03–01:19 · Unit 4", [["MAIN CIRCULATION PUMPS", "6 RUNNING", "8 RUNNING", 0.2, False], ["COOLANT FLOW", "NORMAL", "ABOVE LIMITS", 0.4, True], ["STEAM DRUM LEVEL", "NORMAL", "NEAR EMERGENCY", 0.6, True], ["MANUAL RODS", "", "MORE WITHDRAWN", 0.8, True]], src="World Nuclear Association · " + I7A),
       C("ch_v_mcp", 200.0, grade="cool", credit="Main circulation pumps, Unit 3 · " + WILLIS)),
    vo("t08", "Three kilometres away, it was a Friday night turning into Saturday. Pripyat slept.",
       SPLIT([pan("ch_staff", "Unit 4 control room", "01:15", "The night shift prepares the test", grade="bw", kb=[[1.1, 0.6, 0.5], [1.25, 0.65, 0.5]]),
              pan("ch_pripold", "Pripyat · 3 km away", "01:15", "Forty-nine thousand people asleep", grade="bw", kb=[[1.2, 0.4, 0.5], [1.35, 0.35, 0.5]])]), tail=1.2),
    vo("t09", "At one twenty-two and thirty seconds, the state of the reactor was recorded on magnetic tape. Worked out after the accident, the rod margin was eight. Barely half the minimum. Power, two hundred megawatts. And the power along the core had two humps, one high, one low.",
       BOARD("26 April · 01:22:30 · Unit 4", [["THERMAL POWER", "200 MW", "200 MW", None, False], ["TEST PLAN POWER", "700 MW", "700 MW", None, False], ["ROD MARGIN (MIN. 15)", "?", "8 RODS", 0.35, True],
                                              ["COOLANT FLOW", "56,000 M³/H", "56,000 M³/H", None, False], ["FEEDWATER", "200 T/H", "200 T/H", None, False], ["EMERGENCY CORE COOLING", "OFF", "OFF", None, False], ["AXIAL POWER", "", "DOUBLE-PEAKED", 0.6, True]], src=I7A, w=1.5),
       C("ch_v_cr4", 120.0, grade="cool", credit="The Unit 4 control room today · " + WILLIS, rate=0.7, w=0.6)),
    vo("t10", "In those conditions, the Soviet commission concluded, it would appear that since about half past midnight, the emergency protection system could not have been used without damaging the core. There's no sign that anyone in the control room knew.",
       DOC(["INSAG-7 · ANNEX I · REPORT OF THE USSR COMMISSION", "SECTION 1-4.6.1"],
           ["However, it would appear that, under the conditions", "of reduced ORM, as of 00:30 on 26 April 1986", "it would have been impossible to use the emergency", "protection system of the reactor of this particular design ...", "without damaging the core."],
           hl=[dict(line=1, at=0.25, d=0.1), dict(line=2, at=0.38, d=0.1), dict(line=4, at=0.6, d=0.1)], kb=[[1.0, 0.5, 0.35], [1.22, 0.5, 0.45]], credit=I7A), tail=0.8),
    vo("t11", "At one twenty-three and four seconds, the shift supervisors judged that everything was ready. They switched on an oscilloscope to record the test, and gave the order. The steam valves to turbine number eight closed.",
       P("ch_turb1", [[1.04, 0.5, 0.5], [1.2, 0.55, 0.5]], grade="cool", credit="Turbine hall of Unit 4, 2013 · " + IAEA),
       C("ch_v_cr4", 160.0, grade="cool", credit="The Unit 4 control room today · " + WILLIS, rate=0.6), tail=1.2),

    # ================= CHAPTER 3 · FORTY SECONDS =================
    card("Chapter Three", "Forty Seconds", id="ch3"),
    vo("f01", "The turbine began to spin down. Four of the eight pumps, powered by it, slowed with it. For about thirty seconds, everything stayed within the expected limits. The commission found nothing that needed the operators to step in.",
       BOARD("26 April · 01:23:04 → 01:23:35", [["TURBINE No. 8", "ON", "RUNNING DOWN", 0.1, False], ["PUMPS 13, 14, 23, 24", "FULL SPEED", "SLOWING", 0.3, False], ["REACTOR POWER", "200 MW", "200 MW", None, False, "g"], ["PARAMETERS", "", "WITHIN LIMITS", 0.6, False, "g"]], src=I7A)),
    vo("f02", "Coolant flow slowly fell, by ten to fifteen percent. A little more water turned to steam. But according to the recorders, the reactor's power did not rise.",
       C("ch_v_cr4", 140.0, grade="cool", credit="The Unit 4 control room today · " + WILLIS, rate=0.7),
       GAUGE("01:23:04 → 01:23:39", [g("Total coolant flow", 100, 87, " %", mx=110, at=0.2, d=0.6), g("Reactor thermal power", 200, 200, " MW", mx=600, at=0.2, d=0.1)], src=I7A), tail=0.6),
    vo("f03", "Then, at one twenty-three and forty seconds, Toptunov pressed A Z five. Why, exactly, is still not known. The Soviet commission could not establish it. Dyatlov later insisted it was simply the planned shutdown at the end of the test.",
       DEC("Decision point 3", "01:23:40", "The run-down is nearly over. Press AZ-5 and drop every rod?", ["Hold, keep recording", "Press AZ-5: emergency shutdown"], 1, note="'The Commission was unable to establish why the button was pressed.' INSAG-7, Annex I")),
    vo("f04", "Two hundred and eleven rods began to move down. And now the flaw nobody had fixed did exactly what it was built to do. At the bottom of the core, the graphite tips pushed water out of the channels. The top of the core lost power. The bottom gained it.",
       ROD(w=1.3), AXIAL(w=1.2)),
    vo("f05", "Almost all the power shifted into the bottom two metres of the core. The fuel there heated so fast that the water around it flashed to steam. Steam meant more power. More power meant more steam.",
       LOOP(), P("ch_hall", [[1.2, 0.5, 0.6], [1.45, 0.5, 0.65]], grade="archive", credit="Top of an RBMK reactor, Leningrad plant · Alexey Danichev / RIA Novosti, CC BY-SA 3.0")),
    vo("f06", "One twenty-three and forty-three seconds. Alarms. Power excursion. The power was over five hundred and thirty megawatts, and climbing.",
       BOARD("01:23:43 · EMERGENCY SIGNALS", [["POWER EXCURSION RATE", "NORMAL", "ALARM", 0.15, True], ["EXCURSION PERIOD", "", "UNDER 20 S", 0.3, True], ["EMERGENCY POWER PROTECTION", "", "ACTUATED", 0.45, True], ["THERMAL POWER", "200 MW", "OVER 530 MW", 0.6, True]], src=I7A)),
    vo("f07", "Within about five seconds of the button, the commission's calculations show the reactor's power rising several tens of times. One calculation put it at about thirty times where it started. The instruments couldn't keep up.",
       PW_SEC, tail=0.3),
    vo("f08", "Fuel broke apart. At forty-six seconds, the pumps on test disconnected. At forty-seven, flow through the others crashed by forty percent, and pressure in the steam drums shot up. At forty-nine, a new alarm. A fuel channel had ruptured.",
       BOARD("01:23:46 → 01:23:49", [["TEST PUMPS", "RUNNING DOWN", "DISCONNECTED", 0.12, True], ["FLOW, OTHER PUMPS", "NORMAL", "DOWN 40%", 0.3, True], ["DRUM PRESSURE, RIGHT", "~70 KG/CM²", "88.2 KG/CM²", 0.48, True], ["REACTOR SPACE", "NORMAL", "FUEL CHANNEL RUPTURE", 0.68, True], ["ROD DRIVES · 48 V", "POWER", "NO VOLTAGE", 0.82, True]], src=I7A)),
    vo("f09", "Then two explosions, two to three seconds apart. The first lifted the thousand-tonne plate on top of the reactor. The second threw out pieces of fuel channels and red-hot graphite. About a quarter of the reactor's graphite was blown out of the core.",
       BLAST(w=1.5, sfx=[{"src": "boom_hit", "vol": 0.6, "at": 0.3}, {"src": "boom1_far", "vol": 0.5, "at": 1.4}]),
       P("ch_u4b", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="bw", credit="Unit 4 under its shelter, 2005 · Petr Pavlicek / " + IAEA, w=0.8)),
    hold(2.5, dict(k="type", lines=[""], sfx=[{"src": "subhum", "vol": 0.3}])),
    vo("f10", "The chief reactor control engineer's operating log has one more entry. One twenty-four.",
       DOC(["OPERATING LOG · CHIEF REACTOR CONTROL ENGINEER · UNIT 4", "26 APRIL 1986 (AS QUOTED IN INSAG-7, ANNEX I, TABLE I-I)"],
           ["01:24:  Severe shocks; the RCPS rods stopped moving", "        before they reached the lower limit stop switches;", "        power switch of clutch mechanisms is off"],
           hl=[dict(line=0, at=0.15, d=0.15), dict(line=1, at=0.35, d=0.15)], kb=[[1.0, 0.5, 0.3], [1.25, 0.5, 0.32]], credit=I7A), tail=0.8),
    vo("f11", "The rods had stopped partway down. Above the reactor, the roof of Unit Four was open to the night sky.",
       P("ch_u4first", [[1.04, 0.5, 0.5], [1.35, 0.55, 0.6]], grade="bw", credit="Unit 4 after the explosion, 1986 · " + USF),
       P("ch_heli86", [[1.04, 0.5, 0.45], [1.2, 0.5, 0.5]], grade="bw", credit="The destroyed reactor building from a helicopter, 1986 · " + USF), tail=1.5),

    # ================= CHAPTER 4 · DENIAL =================
    card("Chapter Four", "The Longest Night", id="ch4"),
    vo("d01", "Two men were already dead or dying. One, the pump operator Valery Khodemchuk, was never found. The other would die of his injuries.",
       P("ch_u4first", [[1.3, 0.6, 0.6], [1.5, 0.65, 0.62]], grade="bw", credit=USF), tail=0.8),
    vo("d02", "Fire crews from the plant's own station arrived within minutes. Lieutenant Vladimir Pravik's men found blocks of graphite glowing on the ground. They had no radiation meters, and their radios didn't work. The Pripyat town brigade came next. By two in the morning, seventeen more brigades from across the Kiev region were on their way.",
       P("ch_turb1", [[1.2, 0.5, 0.4], [1.4, 0.55, 0.35]], grade="cool", credit="The turbine hall roof, Unit 4, 2013 · " + IAEA),
       P("ch_names", [[1.04, 0.5, 0.35], [1.25, 0.5, 0.45]], grade="archive", credit="Names of the firefighters, memorial in Chernobyl · A1000, CC0")),
    vo("d03", "They climbed onto the roofs, of the turbine hall and of the units next door, where fires had broken out. Those roof fires were out within a few hours. But the men who put them out had taken doses that would kill some of them within weeks.",
       P("ch_roof", [[1.04, 0.5, 0.5], [1.2, 0.45, 0.5]], grade="bw", credit="On the roof of Units 3 and 4, 1986 · " + USF),
       GAUGE("Radiation doses · the first responders", [g("Kills about half of those exposed", 0, 5000, " mGy", mx=20000, danger=4000, at=0.15, d=0.4), g("Highest doses, firefighters who died", 0, 20000, " mGy", mx=20000, danger=4000, at=0.3, d=0.5)], sub="Short-term whole-body dose", src="World Nuclear Association")),
    vo("d04", "In the control room, the readings made no sense. Dyatlov sent two young engineers to lower the stuck rods by hand. Then he realised that was hopeless, and tried to call them back. They had already gone into the smoke.",
       C("ch_v_cr4", 180.0, grade="cool", credit="The Unit 4 control room today · " + WILLIS, rate=0.7),
       P("ch_cr4s", [[1.0, 0.5, 0.25], [1.12, 0.5, 0.3]], grade="cool", credit="The Unit 4 control room, 2010s · Bibric02, CC0")),
    vo("d05", "Men who reached the reactor hall looked straight down into the open core. Within seconds, several of them had taken fatal doses. But in the control room, the belief that held through the night was that there was still a reactor, and that it needed water. Pumps sent two to three hundred tonnes an hour into what was left of it, for about half a day.",
       P("ch_heli86", [[1.2, 0.5, 0.55], [1.5, 0.5, 0.6]], grade="bw", credit=USF),
       S("tonnes of water an hour, into the ruins, for about half a day", big="200–300", srcl="World Nuclear Association")),
    vo("d06", "The plant director, Viktor Brukhanov, reached the plant before two. To his superiors, he reported that there had been a collapse, and that Dyatlov was looking into it. The written report he signed later that morning listed one man dead and one missing. According to the Wilson Center's archive of the documents, it dramatically underestimated the radiation.",
       P("ch_aer", [[1.04, 0.45, 0.6], [1.25, 0.4, 0.62]], grade="archive", credit="The plant from the air (later, with the shelter) · " + IAEA),
       DOC(["OFFICIAL ACCIDENT REPORT · CHERNOBYL NPP · 26 APRIL 1986", "SIGNED BY PLANT DIRECTOR V. BRUKHANOV · AS DESCRIBED BY THE WILSON CENTER"],
           ["CASUALTIES:   1 DEAD, 1 MISSING", "", "RADIATION:    DRAMATICALLY UNDERESTIMATED", "", "SENT TO:      PARTY SUPERIORS, KIEV AND MOSCOW"],
           hl=[dict(line=0, at=0.3, d=0.1), dict(line=2, at=0.55, d=0.12)], kb=[[1.0, 0.5, 0.35], [1.2, 0.5, 0.4]], credit="Summary card · source: Wilson Center Digital Archive")),
    vo("d07", "In Pripyat, Saturday came. Through the day, most of the plume passed the town by. By nine in the evening, the dose rate in some streets was between fourteen and a hundred and forty milliroentgen an hour. Then the wind shifted. By seven the next morning, on Kurchatov Street, nearest the plant, it reached as high as six hundred.",
       SPLIT([pan("ch_u4first", "Unit 4", "26 APR · MORNING", "The reactor is open to the sky", grade="bw"),
              pan("ch_pripyat", "Pripyat", "26 APR · MORNING", "No evacuation yet", grade="cool")]),
       GAUGE("Pripyat · gamma dose rate, 1 m above the street", [g("26 April · by 21:00", 14, 140, " mR/h", mx=1000, danger=500, at=0.15, d=0.35), g("27 April · 07:00 · Kurchatov St.", 180, 600, " mR/h", mx=1000, danger=500, at=0.45, d=0.4)], src="L.A. Ilyin & O.A. Pavlovskij, IAEA Bulletin, 1987")),
    vo("d08", "At eight in the evening of the twenty-sixth, the government of Soviet Ukraine issued a secret order. Prepare to evacuate Pripyat. One thousand one hundred and twenty-five buses.",
       S("buses ordered for a secret evacuation plan · 26 April, 20:00", n=1125, srcl="Wilson Center Digital Archive")),
    vo("d09", "The next day, the town heard this announcement.",
       P("ch_sign", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.5]], grade="cool", credit="The town sign of Pripyat, 2013 · " + IAEA), tail=0.3),
    # evacuation announcement (sync block inserted below by EVAC)
    vo("d10", "The buses began to move at two in the afternoon on the twenty-seventh of April, about thirty-six hours after the explosion. By five, they were gone. By then, the dose rate in the town was up to more than half a roentgen an hour. The announcement had called it temporary.",
       P("ch_pripyat", [[1.04, 0.5, 0.5], [1.2, 0.45, 0.55]], grade="cool", credit="Pripyat from above, 2013 · " + IAEA),
       GAUGE("Pripyat · 27 April · 17:00", [g("Dose rate in the town", 360, 540, " mR/h", mx=1000, danger=500, at=0.3, d=0.5)], src="IAEA Bulletin, 1987")),
    vo("d11", "Most of them never went home. And outside the Soviet Union, nobody knew any of this had happened.",
       P("ch_ferris", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="cool", credit="Pripyat's fairground, 2013 · " + IAEA), tail=1.8),

    # ================= CHAPTER 5 · THE WORLD FINDS OUT =================
    card("Chapter Five", "The World Finds Out", id="ch5"),
    vo("w01", "Monday, the twenty-eighth of April. Just before seven in the morning. Forsmark nuclear power plant, Sweden, about twelve hundred kilometres away. Workers arriving for their shift set off the radiation alarms at the gate. It wasn't coming from inside the plant. It was on their shoes.",
       P("ch_fors", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="archive", credit="Forsmark nuclear power plant · Gøran Hansson / " + IAEA),
       EU([[24, 56, 75], [24, 56, 85]], pins=[dict(ll=FORS, name="Forsmark", sub="28 April · ~07:00", at=0.2), dict(ll=CHNPP, name="Chernobyl", at=0.1, red=True)],
          routes=[dict(pts=[CHNPP, [27, 54], [23, 57.5], FORS], at=0.35, d=0.4, red=True)], dist=dict(a=CHNPP, b=FORS, at=0.75, text="~1,200 KM", dy=-30), sfx="whoosh", w=1.2)),
    vo("w02", "Sweden checked its own reactors first. Six hundred Forsmark employees were sent away. Then the meteorologists ran the winds backwards. They pointed to the south-western Soviet Union.",
       P("ch_fors2", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.5]], grade="cool", credit="Forsmark, 2014 · Holger Ellgaard, CC BY-SA 4.0"),
       SPLIT([pan("ch_fors", "Forsmark, Sweden", "28 APR · MORNING", "Alarms on the workers' shoes", grade="archive"),
              pan("ch_sign", "Pripyat", "28 APR · MORNING", "Empty since yesterday afternoon", grade="cool")])),
    vo("w03", "Sweden asked Moscow. Moscow denied it. Then, that evening, the Soviet government's statement was read on the main television news, Vremya.",
       Q("An accident has occurred at the Chernobyl atomic power plant as one of the atomic reactors was damaged. ... Aid is being given to those affected. A government commission has been set up.", "Soviet Council of Ministers, read on Vremya, 28 April 1986 · as reported by UPI", size=52, w=1.4)),
    vo("w04", "That was all. Nearly three days after the explosion. And the reactor was still pouring out radioactive material. It would, for about ten days.",
       P("ch_heli86", [[1.04, 0.5, 0.3], [1.25, 0.5, 0.35]], grade="bw", credit=USF), tail=0.8),
    vo("w05", "From the second day, military helicopters flew over the open reactor and dropped about five thousand tonnes of material into it. Boron, to soak up neutrons. Dolomite, sand, clay and lead.",
       P("ch_heli", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="bw", credit="A helicopter over the plant, June 1986 · " + USF),
       P("ch_mi8", [[1.04, 0.5, 0.5], [1.18, 0.4, 0.45]], grade="bw", credit="Mi-8 crew before a flight to the plant, 1986 · " + USF),
       S("tonnes dropped by helicopter, days 2 to 10", n=5000, srcl="World Nuclear Association")),
    vo("w06", "Soviet accounts described a graphite fire. Not everyone agrees. The World Nuclear Association says the graphite was very unlikely to have burned, and that the red glow was mostly incandescence. Material glowing from the heat of the fuel.",
       P("ch_model", [[1.04, 0.5, 0.5], [1.22, 0.5, 0.5]], grade="archive", credit="Model of the destroyed Unit 4, Chernobyl museum · Justin Stahlman, CC BY 2.0"),
       P("ch_landsat", [[1.0, 0.5, 0.5], [1.08, 0.5, 0.5]], grade="none", fit="contain", credit="Landsat 5 thermal images of the cooling pond, before and after the accident · NASA (public domain)")),
    vo("w07", "Then came a new fear. Underneath the reactor were the bubbler pools, a reservoir of water built to absorb steam if pipes burst. After the firefighting, the basement was flooded. If the molten core burned its way down into that water, engineers feared a steam explosion that could scatter far more of the reactor.",
       POOLS(w=1.5)),
    vo("w08", "In early May, three plant workers volunteered to go into the flooded basement and open the valves that would drain the pools. Alexei Ananenko, a mechanical engineer. Valery Bespalov, a senior engineer. Boris Baranov, a shift supervisor. They found the valves, and opened them.",
       P("ch_u4c", [[1.04, 0.5, 0.6], [1.2, 0.5, 0.7]], grade="bw", credit="Unit 4, 2013 · " + IAEA),
       T(["ALEXEI ANANENKO · MECHANICAL ENGINEER", "VALERY BESPALOV · SENIOR ENGINEER", "BORIS BARANOV · SHIFT SUPERVISOR"], left=True, sfx="tick")),
    vo("w09", "Popular retellings say all three died soon after. They didn't. Baranov died in 2005, of heart disease. Ananenko and Bespalov lived on, and kept working in the nuclear industry.",
       T(["THEY SURVIVED", "BARANOV DIED IN 2005 · ANANENKO AND BESPALOV KEPT WORKING"], sfx="tick"),
       P("ch_roof", [[1.3, 0.6, 0.6], [1.5, 0.6, 0.65]], grade="bw", credit="Clean-up work at the plant, 1986 · " + USF), tail=0.8),
    vo("w10", "Others weren't so lucky. On the twenty-ninth of April, Leonid Toptunov sent a telegram to his mother from Hospital Number Six in Moscow. Acute radiation sickness was confirmed in a hundred and thirty-four plant workers and emergency crew. Twenty-eight of them died in 1986. Six were firefighters, among them Lieutenant Pravik, and Lieutenant Viktor Kibenok.",
       P("ch_med", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="bw", credit="Compulsory medical check after a shift, May 1986 · " + USF),
       S("people died of acute radiation sickness in 1986", n=28, red=True, srcl="UNSCEAR 2000, via the Chernobyl Forum")),
    vo("w11", "By the middle of May, about a hundred and sixteen thousand people had been moved out of a zone thirty kilometres around the plant.",
       EU([[30.1, 51.39, 520], [30.1, 51.39, 1400]], pins=[dict(ll=CHNPP, name="Chernobyl NPP", at=0.1, red=True), dict(ll=PRIP, name="Pripyat", at=0.2, side="l")],
          areas=[dict(ll=CHNPP, r=0.27, at=0.35, red=True)], labels=[dict(ll=[30.1, 51.72], text="30 km zone", at=0.5, size=20)], sfx="whoosh", w=1.3),
       P("ch_view", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.45]], grade="cool", credit="The plant seen from Pripyat · Jason Minshull (public domain)")),
    vo("w12", "How many people Chernobyl killed in the end is still disputed. The U.N.-led Chernobyl Forum projected up to four thousand eventual cancer deaths among the six hundred thousand most exposed. The World Health Organization put it at up to nine thousand, counting a wider population. Greenpeace has published estimates many times higher. Less disputed is thyroid cancer, close to five thousand cases among people exposed as children, a large share of them caused by radioactive iodine.",
       DOC(["THE DEATH TOLL · DISPUTED ESTIMATES", "LONG-TERM CANCER DEATHS ATTRIBUTED TO CHERNOBYL"],
           ["CHERNOBYL FORUM, 2005:   up to ~4,000   (600,000 most exposed)", "WHO, 2006:              up to ~9,000   (wider populations)", "GREENPEACE:             many times higher", "", "THYROID CANCER, EXPOSED AS CHILDREN:  close to 5,000 cases"],
           hl=[dict(line=0, at=0.2, d=0.1), dict(line=1, at=0.35, d=0.1), dict(line=2, at=0.5, d=0.1), dict(line=4, at=0.75, d=0.1)], kb=[[1.0, 0.5, 0.35], [1.2, 0.5, 0.4]], credit="Chernobyl Forum 2005 · UN News 2006 · Irish Times"),
       P("ch_kiev", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.5]], grade="bw", credit="Streets washed down in Kiev, 1 May 1986 · " + USF),
       P("ch_zone", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.45]], grade="cool", credit="Near the exclusion zone checkpoint · Tiia Monto, CC BY-SA 3.0")),
    vo("w13", "And who was to blame? In August 1986, Soviet experts presented their account to the I A E A in Vienna. The first international report, INSAG-1, gave great weight to the Soviet view, which blamed the operators almost entirely. In 1992, INSAG-7 revised it. It put the weight on the reactor's design, the control rods and the positive void coefficient.",
       P("ch_vienna", [[1.04, 0.5, 0.5], [1.2, 0.45, 0.5]], grade="bw", credit="Press conference, Post-Accident Review Meeting, Vienna, August 1986 · " + IAEA),
       P("ch_legasov", [[1.04, 0.5, 0.45], [1.16, 0.45, 0.4]], grade="bw", credit="Valery Legasov at the Vienna meeting, August 1986 · " + IAEA, lt=["Valery Legasov", "Soviet scientist, Vienna, 1986"])),
    vo("w14", "The operators had broken rules, INSAG-7 said. But the accident flowed from a deficient safety culture, not only at the Chernobyl plant, but throughout the Soviet organisations that designed, ran and regulated nuclear power.",
       DOC(["INSAG-7 · SECTION 6 · CONCLUSIONS", "INTERNATIONAL ATOMIC ENERGY AGENCY · 1992"],
           ["The accident can be said to have flowed from", "deficient safety culture, not only at the Chernobyl", "plant, but throughout the Soviet design, operating", "and regulatory organizations for nuclear power", "that existed at the time."],
           hl=[dict(line=0, at=0.15, d=0.1), dict(line=1, at=0.3, d=0.1), dict(line=2, at=0.45, d=0.1), dict(line=3, at=0.6, d=0.1)], kb=[[1.0, 0.5, 0.35], [1.2, 0.5, 0.42]], credit=I7)),
    vo("w15", "Over the summer and autumn of 1986, crews built a concrete shelter over the ruin. It went up in about six months, and was meant to last twenty or thirty years.",
       P("ch_sarc86", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="bw", credit="Preparing to build the shelter, 1986 · " + USF),
       P("ch_soldiers", [[1.04, 0.5, 0.45], [1.15, 0.5, 0.4]], grade="bw", credit="Conscripts in the clean-up, 1986 · " + USF),
       P("ch_u4", [[1.04, 0.5, 0.5], [1.18, 0.55, 0.45]], grade="bw", credit="The shelter over Unit 4, 2013 · " + IAEA)),
    vo("w16", "In 2016, a new steel arch, the New Safe Confinement, was slid over it. A hundred and ten metres high. Two hundred and fifty-seven metres across. Built to last a hundred years. In February 2025, a drone strike punched a hole about six metres wide in its roof.",
       P("ch_nsc16", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.5]], grade="cool", credit="The New Safe Confinement, October 2016 · Tim Porter, CC BY-SA 4.0"),
       P("ch_nsc", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.5]], grade="cool", credit="The New Safe Confinement, August 2016 · Cls14, CC BY-SA 4.0")),
    vo("w17", "Every R B M K still running was changed. New control rods. More absorbers. Faster shutdown. The flaw that turned an off switch into an accelerator was fixed, after it had done this.",
       BOARD("RBMK reactors · after 1986", [["CONTROL RODS", "GRAPHITE TIPS", "MODIFIED", 0.15, False, "g"], ["EXTRA ABSORBERS", "", "ADDED", 0.35, False, "g"], ["FUEL ENRICHMENT", "~2%", "HIGHER", 0.55, False, "g"], ["AUTOMATIC SHUTDOWN", "18 S", "FASTER", 0.75, False, "g"]], src="World Nuclear Association"),
       P("ch_mem", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="cool", credit="Unit 4 and the memorial, 2009 · Matti Paavonen, CC BY-SA 3.0"), tail=0.8),
    vo("w18", "In the Unit Four control room today, the panels have been stripped. But for forty seconds in 1986, the most important button in the world was there. The men who pressed it believed it would make the reactor safe. The people who built it already knew it might not.",
       C("ch_v_cr4", 25.0, grade="cool", credit="The Unit 4 control room today · " + WILLIS, rate=0.6, w=1.3),
       P("ch_staff", [[1.04, 0.5, 0.5], [1.35, 0.65, 0.55]], grade="bw", credit=USF), tail=3.0),
    hold(10.0, dict(k="end", lines=["CHERNOBYL", "Records quoted: IAEA INSAG-7 (1992) and its Annex I (USSR commission), INSAG-1 (1986), IAEA Bulletin (1987), Wilson Center Digital Archive",
                                    "Also: World Nuclear Association, U.S. NRC (NUREG-1250), UNSCEAR and the Chernobyl Forum, A. Higginbotham, Midnight in Chernobyl",
                                    "Photos: IAEA Imagebank / USFCRFC (CC BY-SA 2.0), USGS, Carl Willis (CC BY 3.0) and Wikimedia Commons authors · Map data: Natural Earth",
                                    "Music: Kevin MacLeod (incompetech.com), CC BY 3.0 · Sources for every fact are listed in the description"]), id="end"),
    hold(6.0, dict(k="brand", sub="Secret cases. Hidden truths.", sfx=[{"src": "boom1_far", "vol": 0.35, "at": 0.3}]), id="brand"),
]

# --- evacuation announcement (real 1986 recording, Commons "Pripyat 1986.ogg"); captions = channel translation ---
EVAC_A, EVAC_B = 12.0, 63.3
EVAC_CAPS = [[0.0, 2.3, "Dear comrades!", "TOWN RADIO"], [2.8, 7.8, "The City Council of People's Deputies reports", "TOWN RADIO"],
             [7.8, 15.2, "that, owing to the accident at the Chernobyl atomic power station, in the town of Pripyat", "TOWN RADIO"],
             [15.2, 20.8, "an unfavourable radiation situation is developing.", "TOWN RADIO"],
             [21.5, 30.3, "Party and Soviet bodies and military units are taking the necessary measures.", "TOWN RADIO"],
             [31.0, 40.1, "However, to ensure the complete safety of the people, and above all of the children,", "TOWN RADIO"],
             [40.2, 51.2, "it is necessary to carry out a temporary evacuation of the town's residents to evacuation points in the Kiev region.", "TOWN RADIO"]]
EVAC = None
if EVAC_B > EVAC_A:
    EVAC = dict(t="sync", id="evac", v="ch_evac", a=EVAC_A, b=EVAC_B, tail=0.6,
                shots=[dict(TAPE("AUDIO · PRIPYAT, 27 APRIL 1986", "Evacuation announcement · town radio", EVAC_CAPS, who="Recording: Wikimedia Commons (public domain) · translation by the channel", sfx=[{"src": "tapehiss", "vol": 0.15}]), bid="evac")])
    SEQ.insert([b["id"] for b in SEQ].index("d10"), EVAC)

MUSIC = [
    dict(at="open", until="c03", src="mu_drone_d", vol=0.42, fin=30),
    dict(at="c04", until="ident", src="mu_gathering_darkness", vol=0.26, fin=20),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="s01", until="s06", src="mu_echoes_of_time", vol=0.22),
    dict(at="s06", until="ch2", src="mu_long_note_two", vol=0.24),
    dict(at="t01", until="t08", src="mu_interloper", vol=0.22),
    dict(at="t08", until="ch3", src="mu_dark_walk", vol=0.24),
    dict(at="f01", until="f09", src="mu_static_motion", vol=0.26),
    dict(at="f10", until="ch4", src="mu_ossuary_air", vol=0.24),
    dict(at="d01", until="d09", src="mu_phantom_from_space", vol=0.22),
    dict(at="d10", until="ch5", src="mu_darkest_child", vol=0.24),
    dict(at="w01", until="w07", src="mu_long_note_three", vol=0.22),
    dict(at="w07", until="w12", src="mu_unseen_horrors", vol=0.22),
    dict(at="w12", until="w18", src="mu_gathering_darkness", vol=0.2),
    dict(at="w18", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="f06", src="pulse", vol=0.25), dict(at="d05", src="subhum", vol=0.22), dict(at="w01", src="static", vol=0.12), dict(at="w18", src="subhum", vol=0.2)]

CLK = [("open", D(25, 23, 39), dict(fmt="hms", label="Local time · Chernobyl NPP", hold=True)),
       ("c02", D(25, 23, 40)), ("c03", D(25, 23, 43)), ("c04", None),
       ("s09", D(1, 0, 0), dict(hold=True)), ("s10", D(3, 47), dict(hold=True)), ("s11", D(14, 0), dict(hold=True)), ("s14", D(14, 30), dict(hold=True)), ("s15", D(23, 10)),
       ("ch2", None), ("t01", D(24, 5)), ("t02", D(24, 28), dict(hold=True)), ("t04", D(24, 30), dict(hold=True)), ("t05", D(25, 0)), ("t07", D(25, 3)), ("t09", D(25, 22, 30), dict(hold=True)), ("t11", D(25, 23, 4)),
       ("ch3", None), ("f01", D(25, 23, 4)), ("f03", D(25, 23, 40)), ("f06", D(25, 23, 43)), ("f08", D(25, 23, 46)), ("f09", D(25, 23, 49)), ("f10", D(25, 24, 0), dict(hold=True)),
       ("ch4", None), ("d01", D(25, 25)), ("d05", D(25, 45), dict(hold=True)), ("d06", D(26, 0)), ("d07", D(33, 0)), ("d08", D(44, 0), dict(fmt="day", label="Day 1 = 25 April 1986", hold=True)),
       ("d09", D(60, 0), dict(fmt="days", hold=True)), ("d10", D(62, 0), dict(fmt="day")), ("d11", D(65, 0), dict(hold=True)), ("ch5", None),
       ("w01", DAY(4, 6, 55), dict(fmt="day", hold=True)), ("w03", DAY(4, 18, 0), dict(fmt="days", hold=True)), ("w05", DAY(5, 0), dict(fmt="days", hold=True)), ("w07", None),
       ("w10", DAY(5), dict(fmt="days", hold=True)), ("w11", DAY(20), dict(hold=True)), ("w12", None)]
TL = dict(a=D(13, 0), b=D(25, 30), l0="25 APR 13:00", l1="26 APR 01:30",
          marks=[[D(14, 0), "Test postponed"], [D(24, 28), "Power falls to 30 MW"], [D(25, 0), "Rod margin broken"], [D(25, 23, 4), "Test begins"], [D(25, 23, 40), "AZ-5 · explosion", True]])

save("src/usdoc/films/cd-chernobyl.py", "cd-chernobyl", "CHERNOBYL", SEQ, MUSIC, SFX, clock=CLK, tl=TL)
