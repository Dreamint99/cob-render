"""UNRESOLVED — inside the Pentagon's UFO files (the 2026 PURSUE releases). Source of truth for the edit; writes ufo.json.
  python src/usdoc/films/ufo.py && python scripts/usdoc_make.py ufo
Facts and their sources: src/usdoc/films/ufo.facts.md · media licences: ufo.sources.md
"""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "work/usdoc/raw"
REP, RECON, AIR = "Representative footage", "RECONSTRUCTION", "AI RECONSTRUCTION"
PURSUE = "U.S. Department of War · PURSUE"
def P(img, kb=None, w=1, **k): return dict(k="photo", img=img, kb=kb, w=w, **k)
def C(v, ss, w=1, **k): return dict(k="clip", v=v, ss=ss, w=w, **k)
def EV(v, ss, ev, w=1, **k): return dict(k="clip", v=v, ss=ss, w=w, fit="evidence", ev=ev, credit=PURSUE, **k)
def M(cam, w=1, geo="world", **k): return dict(k="map", cam=cam, w=w, geo=geo, relief=False, kx=0.80, **k)
def T(lines, w=1, **k): return dict(k="type", lines=lines, w=w, **k)
def Q(text, who, w=1, **k): return dict(k="quote", text=text, who=who, w=w, **k)
def S(sub, w=1, **k): return dict(k="stat", sub=sub, w=w, **k)
def DOC(head, lines, w=1, **k): return dict(k="doc", head=head, lines=lines, w=w, **k)
def PDF(img, kb, hl=None, w=1, **k): return dict(k="doc", img=img, kb=kb, hl=hl or [], w=w, sfx=k.pop("sfx", "page"), **k)
def R(w=1, **k): return dict(k="radar", w=w, **k)
def TAPE(head, sub, who, caps, w=1, **k): return dict(k="tape", head=head, sub=sub, who=who, caps=caps, w=w, **k)
def vo(id, text, *shots, **k): return dict(t="vo", id=id, text=text, shots=[x for x in shots if x], **k)
def hold(dur, *shots, **k): return dict(t="hold", dur=dur, shots=list(shots), **k)
def sync(id, v, a, b, *shots, **k): return dict(t="sync", id=id, v=v, a=a, b=b, shots=list(shots), **k)
def card(n, title, id=None): return dict(t="hold", id=id, dur=5.5, chapter=title, shots=[dict(k="card", kicker=n, title=title, sfx=[{"src": "boom_hit", "vol": 0.5, "at": 0.2}])])
INP = ROOT / "input/ufo-files"
def AI(names, alt, kb=None, **k):
    """owner-made AI reconstruction from input/ufo-files/<name>.(mp4|png|jpg) (names tried in order, e.g. "V1 01"),
    copied to raw/ai_<name>; falls back to the given shot when none exists"""
    import shutil
    for n in names.split():
        for ext in (".mp4", ".png", ".jpg", ".jpeg", ".webp"):
            src = INP / (n + ext)
            if src.exists():
                dst = RAW / f"ai_{n}{ext}"
                if not dst.exists(): shutil.copy2(src, dst)
                base = dict(k="clip", v=f"ai_{n}", ss=0.0) if ext == ".mp4" else dict(k="photo", img=f"ai_{n}", kb=kb or [[1.04, 0.5, 0.5], [1.14, 0.5, 0.5]])
                return dict(base, label=AIR, bars=True, w=k.pop("w", (alt or {}).get("w", 1)), credit="AI reconstruction · not archival", **k)
    return alt

# ---- the register of all 602 file titles (from the portal's own index) ----
rows = [r for r in csv.DictReader(open(ROOT / "work/usdoc/ufo/raw/uap-data.csv", encoding="utf-8-sig")) if r["Title"]]
LEDGER = []
for r in rows:
    t = r["Title"].replace("“", '"').replace("”", '"')
    code, _, rest = t.partition(", ")
    LEDGER.append(f"{code:<18} {rest.upper()[:70]:<70} [{r['Type'].strip()}]")
HI = next(i for i, r in enumerate(LEDGER) if r.startswith("DOW-UAP-D215"))
LEDGER = LEDGER[max(0, HI - 40):] + LEDGER[:max(0, HI - 40)]
HI = 40

# places (lon, lat)
DCA, ADW, CAP, NNV, MTR = [-77.04, 38.85], [-76.87, 38.81], [-77.01, 38.89], [-76.47, 37.03], [-76.96, 38.94]
OMAN, BAGRAM, ECS, HURON, COS, PANTEX, PR, TREM = [58.5, 24.8], [69.27, 34.95], [125.5, 29.0], [-82.3, 44.8], [-104.8, 38.83], [-101.56, 35.32], [-66.0, 18.6], [-112.16, 41.71]

# radar scene: seven targets ~15 mi SSW of the airport (scope centred on National Airport, ~1 radius = 30 mi)
SEVEN = [dict(x=-0.22 + dx, y=0.42 + dy, at=0.12 + i * 0.05) for i, (dx, dy) in enumerate([(0, 0), (0.05, 0.02), (-0.04, 0.04), (0.02, 0.07), (0.08, 0.06), (-0.02, -0.03), (0.06, -0.02)])]
RMARK = [dict(x=0, y=0.0, text="NATIONAL"), dict(x=0.28, y=0.06, text="ANDREWS"), dict(x=0.05, y=-0.12, text="CAPITOL")]

SAM = "a_samford1"  # timings below are seconds into the DVIDS audio (set from tx/*.json)
SEQ = [
    # ================= COLD OPEN =================
    hold(4.5, T(["JULY 19, 1952 · 11:40 PM", "WASHINGTON NATIONAL AIRPORT · AIR ROUTE TRAFFIC CONTROL CENTER"], sfx=[{"src": "subhum", "vol": 0.35}]), id="open", chapter="Cold open"),
    vo("o01", "Just before midnight, in the radar room at Washington National Airport, a controller named Edward Nugent noticed something on his screen. Seven small targets, clustered together, about fifteen miles south-southwest of the city.",
       AI("01", P("dca_atc", [[1.05, 0.5, 0.5], [1.22, 0.45, 0.45]], grade="bw", label=REP, credit="FAA · Washington National ATC, 1958")),
       R(blips=SEVEN, marks=RMARK, head="RADAR · WASHINGTON ARTCC", note=RECON, label=RECON, w=1.3, sfx=[{"src": "ping", "vol": 0.25, "at": 1.0}, {"src": "ping", "vol": 0.2, "at": 5.0}])),
    vo("o02", "They weren't on any flight plan. According to the controllers, some of them drifted slowly. Others moved away faster than any airplane of the day. Over the next few hours, targets showed up over the White House and the Capitol, some of the most restricted airspace in the country.",
       R(blips=[dict(b, drift=[0.006 * (i % 3 - 1), -0.004]) for i, b in enumerate(SEVEN)] + [dict(x=0.03, y=-0.1, at=0.55), dict(x=0.06, y=-0.13, at=0.65)], marks=RMARK, head="RADAR · WASHINGTON ARTCC", label=RECON, w=1.2),
       AI("V2 03", P("dca_ike", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="bw", label=REP, credit="National Archives · Washington National Airport, 1952"))),
    vo("o03", "A Capital Airlines pilot flying near the city reported six white lights with no tails, moving fast. At Andrews Air Force Base, people on the ground reported lights that changed from red, to orange, to green.",
       AI("04", P("dca_ike", [[1.25, 0.3, 0.4], [1.4, 0.3, 0.38]], grade="bw", label=REP, credit="National Archives")),
       M([[-77.0, 38.86, 1400], [-76.95, 38.85, 2600]], geo="east", pins=[dict(ll=DCA, name="National Airport", at=0.05), dict(ll=ADW, name="Andrews AFB", at=0.3, red=True), dict(ll=CAP, name="The Capitol", at=0.5, side="l")], sfx="whoosh")),
    vo("o04", "A week later, it happened again. This time Air Force jets were sent up to intercept. And by the end of the month, this was the headline.",
       AI("05", P("f94", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="bw", credit="U.S. Air Force · Lockheed F-94 Starfire", label=REP))),
    hold(4.0, T(["SAUCERS SWARM OVER CAPITAL", "NEWSPAPER HEADLINE · JULY 1952"], sfx="stamp"), dict(k="black", w=0.15)),
    vo("o05", "For seventy-four years, most of the government's paperwork on those nights sat in boxes. Then, on December eleventh, 2026, the Pentagon put it online. More than fifty files from that one summer. And three reels of audio, from the press conference the Air Force called to explain it.",
       AI("11", P("pentagon08", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.5]], grade="cool", credit="The Pentagon, 2008 · David B. Gleason, CC BY-SA 2.0")),
       PDF("d_samford", [[1.0, 0.5, 0.3], [1.5, 0.5, 0.2]], credit="DOW-UAP-D267 · Samford press conference transcript")),
    sync("s01", SAM, 175.1, 191.95,
         TAPE("AUDIO · DOW-UAP-PR171", "U.S. Air Force press conference · the Pentagon · July 29, 1952", "Maj. Gen. John A. Samford, USAF Director of Intelligence",
              [[0, 6.4, "…there have remained a percentage of this total, in the order of 20%,"], [6.4, 14.8, "of reports that have come from credible observers"], [14.8, 16.85, "of relatively incredible things."]], sfx=[{"src": "tapehiss", "vol": 0.18}])),
    vo("o06", "It was the latest batch in the largest release of UFO records in American history. Nine releases in seven months. Six hundred and two files, from the Pentagon, the FBI, the CIA, NASA, and others. Videos, photographs, audio recordings, and decades of paper. And every one of them carries the same official label.",
       dict(k="ledger", rows=LEDGER, n=602, sub="files released under PURSUE", hi=HI, hiAt=0.6, w=1.6, sfx="tick"),
       M([[20, 25, 4.2], [0, 28, 5.0]], pins=[dict(ll=OMAN, name="Gulf of Oman", at=0.05), dict(ll=BAGRAM, name="Afghanistan", at=0.12, side="l"), dict(ll=ECS, name="East China Sea", at=0.19),
            dict(ll=HURON, name="Lake Huron", at=0.26, side="l"), dict(ll=COS, name="Colorado", at=0.33), dict(ll=PANTEX, name="Texas", at=0.4), dict(ll=PR, name="Puerto Rico", at=0.47), dict(ll=DCA, name="Washington", at=0.54, red=True)], sfx="whoosh")),
    hold(2.6, dict(k="stat", big="UNRESOLVED", size=150, sub="", sfx=[{"src": "stamp", "vol": 0.5, "at": 0.3}])),
    hold(7.5, dict(k="title", title="UNRESOLVED", sub="Inside the Pentagon's UFO files", sfx=[{"src": "boom_hit", "vol": 0.6, "at": 0.3}, {"src": "riser", "vol": 0.25, "at": 0}]), id="title"),

    # ================= CHAPTER 1 · THE ORDER =================
    card("Chapter One", "The Order", id="ch1"),
    vo("o07", "It started with a post. On February nineteenth, 2026, President Trump wrote that, based on the tremendous interest, he would direct the Secretary of War and other agencies to begin identifying and releasing government files on alien life, U.A.P., and U.F.O.s.",
       dict(k="post", name="Donald J. Trump", meta="Truth Social · February 19, 2026", text="Based on the tremendous interest shown, I will be directing the Secretary of War, and other relevant Departments and Agencies, to begin the process of identifying and releasing Government files related to alien and extraterrestrial life, unidentified aerial phenomena (UAP), and unidentified flying objects (UFOs)...", w=1)),
    vo("o08", "The program got a name built around an acronym. The Presidential Unsealing and Reporting System for U.A.P. Encounters. PURSUE. U.A.P. is the government's newer term. Unidentified anomalous phenomena.",
       T(["PURSUE", "PRESIDENTIAL UNSEALING AND REPORTING SYSTEM FOR UAP ENCOUNTERS"], sfx="tick"),
       T(["UAP", "UNIDENTIFIED ANOMALOUS PHENOMENA"])),
    vo("o09", "The Department of War, with the Office of the Director of National Intelligence, would search the whole government. The job, it said, meant reviewing tens of millions of records, many existing only on paper, spanning many decades.",
       AI("V3 07", P("pentagon08", [[1.15, 0.5, 0.5], [1.3, 0.55, 0.5]], grade="cool", credit="The Pentagon, 2008 · David B. Gleason, CC BY-SA 2.0"), kb=[[1.1, 0.5, 0.5], [1.25, 0.5, 0.5]]),
       Q("...tens of millions of records, many existing only on paper, spanning many decades.", "Department of War · PURSUE directive", size=60)),
    vo("o10", "The first release came on May eighth. A hundred and fifty-eight files, free to download, no security clearance needed. The Secretary of War, Pete Hegseth, put it this way.",
       dict(k="ledger", rows=LEDGER[200:300], n=158, sub="Release 01 · May 8, 2026", speed=1.2)),
    hold(6.0, Q("These files, hidden behind classifications, have long fueled justified speculation.", "Pete Hegseth, Secretary of War · May 2026", size=62)),
    vo("o11", "After that, a new batch every few weeks. Sixty-four files in May. Seventy-two in June. Then forty. Forty-one. Seventy-five. Twenty-eight. Forty-three. And in December, eighty-one more. Six hundred and two in all.",
       dict(k="timeline", items=[["MAY 8", "158 files"], ["MAY 22", "64"], ["JUN 12", "72"], ["JUL 10", "40"], ["AUG 7", "41"], ["SEP 18", "75"], ["OCT 23", "28"], ["NOV 20", "43"], ["DEC 11", "81"]], focus=8, w=1.4, sfx="tick")),
    vo("o12", "But at the top of the website, there's a sentence that frames everything that follows. These are unresolved cases. Meaning, in the government's words, it is unable to make a definitive determination on the nature of what was observed. Often, it says, because there simply isn't enough data.",
       DOC(["PRESIDENTIAL UNSEALING AND REPORTING SYSTEM FOR UAP ENCOUNTERS", "war.gov/UFO · directive"],
           ["THE MATERIALS ARCHIVED HERE ARE UNRESOLVED CASES,", "MEANING THE GOVERNMENT IS UNABLE TO MAKE A DEFINITIVE", "DETERMINATION ON THE NATURE OF THE OBSERVED PHENOMENA.", "THIS CAN OCCUR FOR A VARIETY OF REASONS, INCLUDING", "A LACK OF SUFFICIENT DATA..."],
           hl=[dict(line=0, at=0.15, d=0.12), dict(line=1, at=0.3, d=0.12), dict(line=2, at=0.45, d=0.1), dict(line=4, at=0.75, d=0.1)], kb=[[1.0, 0.5, 0.35], [1.3, 0.5, 0.4]], sfx="page", w=1)),
    vo("o13", "Not proof of anything. Not explained, either. Just unresolved. And the oldest of the new files begin in that same summer as the lights over Washington.",
       dict(k="stat", big="UNRESOLVED", size=130, sub="“unable to make a definitive determination”"), tail=1.0),

    # ================= CHAPTER 2 · THE SUMMER OF 1952 =================
    card("Chapter Two", "The Summer of 1952", id="ch2"),
    vo("o14", "By 1952, the Air Force had been collecting reports of flying saucers for five years. Ever since June 1947, when a private pilot named Kenneth Arnold reported nine fast objects near Mount Rainier, and a newspaper gave the world a new phrase.",
       P("arnold_hl", [[1.0, 0.5, 0.5], [1.3, 0.5, 0.45]], fit="print", grade="archive", credit="Chicago Sun, June 26, 1947"),
       P("arnold_drw", [[1.0, 0.5, 0.5], [1.2, 0.5, 0.45]], fit="print", grade="archive", credit="Kenneth Arnold's sketch for the Army Air Forces, 1947")),
    vo("o15", "Two weeks later came Roswell. The local Army airfield announced it had recovered a flying disc, then said it was a weather balloon. Decades later, the Air Force said the debris came from a secret balloon program, Project Mogul, built to listen for Soviet nuclear tests.",
       P("roswell_hl", [[1.0, 0.5, 0.4], [1.35, 0.5, 0.3]], fit="print", grade="archive", credit="Roswell Daily Record, July 8, 1947", sfx="page"),
       P("ramey", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="bw", credit="Fort Worth Star-Telegram / UT Arlington Library")),
    vo("o16", "By the spring of 1952, the investigation had a new chief. A young Air Force captain named Edward Ruppelt. In March, he gave a presentation on what the Air Force had learned so far. The recording is in the new files.",
       P("ruppelt", [[1.05, 0.5, 0.35], [1.25, 0.5, 0.3]], grade="bw", credit="U.S. Air Force", lt=["Capt. Edward J. Ruppelt", "Head of Project Blue Book, 1951–1953"])),
    # s02: Ruppelt on the share of unexplained cases (timing from tx)
    sync("s02", "a_ruppelt", 317.9, 331.0,
         TAPE("AUDIO · DOW-UAP-PR160", "Presentation by Capt. Edward J. Ruppelt · March 1952", "Capt. Edward J. Ruppelt, U.S. Air Force",
              [[0, 3.8, "We've gone through these reports and come up with the fact that about 20 percent"], [3.8, 7.9, "are very good reports offered by very reliable people,"], [7.9, 13.1, "and just absolutely no conclusions can be drawn."]], sfx=[{"src": "tapehiss", "vol": 0.18}])),
    vo("o17", "Ruppelt's office became Project Blue Book. And that summer, it got a case it would argue about for years.", P("ruppelt", [[1.3, 0.5, 0.3], [1.45, 0.5, 0.28]], grade="bw", credit="U.S. Air Force"), tail=0.8),
    vo("o18", "July second, 1952. Near Tremonton, Utah, a Navy photographer named Delbert Newhouse was driving with his family when he saw a group of bright objects in the sky. Twelve to fourteen of them. He pulled over, took out his sixteen-millimeter camera, and filmed them.",
       M([[-112.0, 41.7, 160], [-112.16, 41.71, 420]], geo="usa", pins=[dict(ll=TREM, name="Tremonton, Utah", sub="July 2, 1952", at=0.15, red=True)], sfx="whoosh"),
       C("v_tremonton", 9.0, grade="film52", weave=True, credit="DOW-UAP-PR159 · Delbert C. Newhouse, 1952", w=1.3)),
    hold(5.5, C("v_tremonton", 12.5, grade="film52", weave=True, credit="DOW-UAP-PR159 · Kodachrome 16 mm, Tremonton, Utah", stamp="JULY 2, 1952 · TREMONTON, UTAH")),
    vo("o19", "The Air Force file rates Newhouse as honest and reliable, with more than a thousand hours of experience in aerial photography. Its analysts considered birds, balloons, even a mirage. Later assessments leaned toward seabirds catching the sun. But the film, the file concedes, doesn't show enough detail to be sure.",
       PDF("d_tremonton", [[1.0, 0.5, 0.3], [1.4, 0.5, 0.35]], credit="DOW-UAP-D102 · Project Blue Book file on the Tremonton film"),
       C("v_tremonton", 16.0, grade="film52", weave=True, rate=0.6, credit="DOW-UAP-PR159")),
    vo("o20", "Seventeen days later, the radar screens in Washington lit up.", R(blips=SEVEN, marks=RMARK, head="RADAR · JULY 19, 1952", label=RECON, sfx={"src": "ping", "vol": 0.25, "at": 0.4}), tail=1.2),
    vo("o21", "Those nights are the heart of the newest release. An Air Force intelligence report from the morning of July twentieth logs sightings at Andrews Air Force Base from just after midnight until half past five. One to six objects. Lights changing color. Irregular movement. It also notes that several of the witnesses thought they might have been looking at stars. The radar targets, it says, were the only positive report.",
       PDF("d_aiir52", [[1.0, 0.5, 0.3], [1.45, 0.45, 0.35]], credit="DOW-UAP-D215 · Air Intelligence Information Report, July 1952", w=1.2),
       PDF("d_aiir52@2", [[1.1, 0.5, 0.4], [1.5, 0.5, 0.5]], credit="DOW-UAP-D215")),
    vo("o22", "The next weekend, the sightings spread south. In Newport News, Virginia, a man on the roof of the local newspaper building watched a glowing object for half an hour. He said it looked like a rotating mirror chandelier. Air Force interceptors sent to investigate made radar contact with four objects, flying in a V.",
       M([[-76.8, 38.0, 260], [-76.5, 37.1, 700]], geo="east", pins=[dict(ll=DCA, name="Washington", at=0.05, side="l"), dict(ll=NNV, name="Newport News", sub="July 26, 1952", at=0.35, red=True)], routes=[dict(pts=[DCA, [-76.8, 38.2], NNV], at=0.15, d=0.4)], sfx="whoosh"),
       PDF("d_bb_va", [[1.0, 0.5, 0.3], [1.4, 0.5, 0.35]], credit="DOW-UAP-D250 · Project Blue Book case file, Virginia, 1952")),
    vo("o23", "Back near Washington that same night, jets were scrambled again. And just outside the city, in Mount Rainier, Maryland, a woman looking out of her window at four in the morning reported a vivid orange ball of fire.",
       P("f94b", [[1.05, 0.5, 0.5], [1.2, 0.45, 0.5]], grade="bw", credit="U.S. Air Force · F-94C Starfire", label=REP),
       PDF("d_flyob", [[1.0, 0.5, 0.3], [1.4, 0.5, 0.4]], credit="DOW-UAP-D243 · Flying Object Report, Maryland, July 27, 1952")),
    vo("o24", "Three days later, on July twenty-ninth, the Air Force's Director of Intelligence, Major General John Samford, faced a room full of reporters at the Pentagon.",
       AI("06", T(["JULY 29, 1952", "THE PENTAGON · PRESS CONFERENCE"]), w=1)),
    vo("o25", "His explanation for the radar returns was the weather. Temperature inversions. Layers of warm air over cool air, that can bend a radar beam and put targets on a screen where nothing is there. But he also told them this.",
       PDF("d_samford@4", [[1.1, 0.5, 0.4], [1.45, 0.5, 0.45]], credit="DOW-UAP-D267")),
    sync("s03", SAM, 325.2, 345.1, TAPE("AUDIO · DOW-UAP-PR171", "U.S. Air Force press conference · July 29, 1952", "Maj. Gen. John A. Samford",
         [[0, 6.8, "…there has been no pattern that reveals"], [6.8, 13.4, "anything remotely like purpose, or remotely like consistency,"], [13.4, 19.9, "that we can in any way associate with any menace to the United States."]], sfx=[{"src": "tapehiss", "vol": 0.18}])),
    vo("o26", "And when a reporter asked if the whole thing might be a secret American weapon, he said this.", PDF("d_samford@25", [[1.1, 0.5, 0.5], [1.4, 0.5, 0.55]], credit="DOW-UAP-D267"), tail=0.4),
    sync("s04", "a_samford3", 846.25, 858.3, TAPE("AUDIO · DOW-UAP-PR173", "U.S. Air Force press conference · July 29, 1952", "Maj. Gen. John A. Samford",
         [[0, 4.5, "…some very highly secret new weapon that we're working on that's causing all this.", "REPORTER"], [4.55, 10.2, "We have nothing that has no mass and unlimited power.", "SAMFORD"], [10.2, 12.1, "(laughter)", "ROOM"]], sfx=[{"src": "tapehiss", "vol": 0.18}]), tail=1.0),
    vo("o27", "Behind closed doors, the reaction went further. That autumn, the director of the C.I.A., Walter Bedell Smith, drafted a memo proposing that the National Security Council consider the psychological warfare implications of flying saucers. The C.I.A.'s papers counted about fifteen hundred official reports since 1947. The Air Force, they said, considered about one in five unexplained.",
       PDF("d_cia_psy", [[1.0, 0.5, 0.3], [1.4, 0.5, 0.35]], credit="CIA-UAP-D025 · draft memorandum, October 1952", w=1.2),
       S("official UFO reports to the U.S. government, 1947–1952", n=1500, pre="~", srcl="CIA-UAP-D025")),
    vo("o28", "The agency also asked for approval to convene a panel of leading scientists to weigh the evidence. That panel met in January 1953. And after that, publicly at least, the government's interest began to cool.",
       PDF("d_cia_panel", [[1.0, 0.5, 0.3], [1.35, 0.5, 0.4]], credit="CIA-UAP-D024 · approval in principle, 1952"), tail=1.0),

    # ================= CHAPTER 3 · THE LONG SILENCE =================
    card("Chapter Three", "The Long Silence", id="ch3"),
    vo("o29", "Project Blue Book went on for seventeen years. By the time the Air Force shut it down, in December 1969, it had logged twelve thousand, six hundred and eighteen reports. Seven hundred and one were never identified. The official conclusion: no evidence that any of them were extraterrestrial vehicles.",
       P("bb_staff", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="bw", credit="U.S. Air Force · Project Blue Book staff, 1963"),
       S("reports logged by Project Blue Book, 1952–1969", n=12618, srcl="U.S. Air Force"),
       S("never identified", n=701, red=True, srcl="U.S. Air Force")),
    vo("o30", "But some reports from that era came from people who were very hard to dismiss. December sixteenth, 1953. Kelly Johnson, Lockheed's chief engineer, the man who would go on to design the U-2 spy plane and the SR-71, was at his ranch in California when he saw a dark, elliptical object in the sky.",
       P("kelly", [[1.05, 0.5, 0.35], [1.22, 0.5, 0.3]], grade="bw", credit="U.S. Air Force", lt=["Clarence “Kelly” Johnson", "Chief engineer, Lockheed"]),
       PDF("d_lockheed", [[1.0, 0.5, 0.3], [1.4, 0.5, 0.35]], credit="DOW-UAP-D206 · Lockheed report, California, 1953")),
    vo("o31", "At about the same time, a Lockheed test crew flying off the coast near Point Mugu reported something similar. Dark. Stationary. Then moving west, and gone. Johnson sent the reports to the Air Force himself, and asked for comments.",
       PDF("d_lockheed@2", [[1.1, 0.5, 0.4], [1.45, 0.5, 0.45]], credit="DOW-UAP-D206")),
    vo("o32", "In November 1964, near Puerto Rico, a Navy pilot described a delta-shaped object about the size of a jet fighter. According to C.I.A. briefing notes, the radar aboard the destroyer U.S.S. Gyatt tracked a contact at more than thirty-eight hundred knots, for twenty-one minutes. That's more than four thousand miles an hour.",
       P("gyatt", [[1.05, 0.5, 0.5], [1.2, 0.55, 0.5]], grade="bw", credit="U.S. Navy · USS Gyatt (DDG-1)"),
       PDF("d_gyatt", [[1.0, 0.5, 0.3], [1.4, 0.5, 0.35]], credit="CIA-UAP-D022 · memoranda, 1965"),
       S("knots, tracked for 21 minutes", n=3800, pre=">", srcl="CIA-UAP-D023 · USS Gyatt radar")),
    vo("o33", "And in December 1965, about two hundred miles above the Earth, the crew of Gemini 7 radioed Houston.",
       P("gem7", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="none", credit="NASA · Gemini 7, December 1965")),
    sync("s05", "a_gemini7", 63.8, 80.4, TAPE("AUDIO · NASA · GEMINI 7", "Gemini 7 air-to-ground · December 1965", "Frank Borman, Gemini 7 commander · NASA mission control",
         [[0.2, 4.6, "Bogey at ten o'clock high.", "BORMAN"], [4.6, 10.8, "This is Houston. Say again, Seven.", "HOUSTON"], [12.0, 15.2, "Bogey at ten o'clock high.", "BORMAN"], [15.2, 16.6, "Roger.", "HOUSTON"]], sfx=[{"src": "static", "vol": 0.12}])),
    vo("o34", "Seven years later, on the last Apollo mission, a photograph of the lunar sky caught three dots in a triangle. Under PURSUE, the Pentagon has opened a case on it. It says it has obtained the original film, and that a preliminary analysis suggests a physical object in the scene. It doesn't say what kind.",
       P("i_apollo17", [[1.0, 0.5, 0.45], [1.9, 0.67, 0.2]], grade="none", credit="NASA-UAP-VM006 · Apollo 17, December 1972"),
       P("i_apollo17", [[2.6, 0.668, 0.175], [3.0, 0.668, 0.175]], grade="none", credit="NASA-UAP-VM006 · detail")),
    vo("o35", "For decades after that, the story mostly left official hands. Then the sensors got better.", dict(k="black"), tail=1.0),

    # ================= CHAPTER 4 · THE SENSORS =================
    card("Chapter Four", "The Sensors", id="ch4"),
    vo("o36", "November 2004. Off southern California, Navy pilots from the U.S.S. Nimitz chased an object one of them described as a white oval, about forty feet long. A weapons officer recorded it on infrared. He called it a Tic Tac.",
       EV("v_flir1", 18.0, dict(id="FLIR1", date="November 14, 2004", place="Off southern California", sensor="F/A-18 infrared pod", src="U.S. Navy · released April 2020", status="UNIDENTIFIED"), w=1.4)),
    vo("o37", "Ten years later, crews from the U.S.S. Theodore Roosevelt recorded more. In December 2017, two of the videos were published by the New York Times. In 2020, the Pentagon released all three officially.",
       EV("v_gimbal", 12.0, dict(id="GIMBAL", date="January 2015", place="Off the U.S. East Coast", sensor="F/A-18 infrared pod", src="U.S. Navy · released April 2020", status="UNIDENTIFIED")),
       EV("v_gofast", 15.0, dict(id="GOFAST", date="2015", place="Off the U.S. East Coast", sensor="F/A-18 infrared pod", src="U.S. Navy · released April 2020", status="UNIDENTIFIED"))),
    vo("o38", "In 2022, the Pentagon set up an office to handle all of it. The All-domain Anomaly Resolution Office. A year later, a former intelligence officer, David Grusch, told Congress under oath that the United States had a secret program to retrieve crashed craft, and had recovered what he called non-human biologics. The Pentagon said it had found no verifiable information to back that up.",
       P("hearing", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="cool", credit="U.S. House of Representatives · July 26, 2023"),
       P("grusch", [[1.05, 0.5, 0.4], [1.25, 0.5, 0.35]], grade="cool", credit="U.S. House of Representatives", lt=["David Grusch", "Former intelligence officer · House hearing, July 2023"])),
    vo("o39", "In 2024, that office published a history of the government's involvement with UFOs. It found no evidence of extraterrestrial technology. That's the backdrop to PURSUE. And it's part of why the newest files are so strange to read.",
       PDF("aaro_rep", [[1.0, 0.5, 0.35], [1.3, 0.5, 0.3]], credit="AARO · Historical Record Report, Vol. 1, 2024"), tail=0.6),
    vo("o40", "September eighth, 2021. A U.S. special operations AC-130 gunship is flying a night live-fire training exercise over the Gulf of Oman. After the crew drops a flare, they report two objects over the water. Stationary. About four feet across. Less than twenty feet above the surface.",
       M([[52, 25, 60], [58.5, 24.8, 170]], pins=[dict(ll=OMAN, name="Gulf of Oman", sub="September 8, 2021", at=0.2, red=True)], sfx="whoosh"),
       P("ac130", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="cool", credit="U.S. Air Force · AC-130J Ghostrider", label=REP),
       PDF("d_oman", [[1.0, 0.5, 0.3], [1.4, 0.5, 0.4]], credit="DOW-UAP-D101 · Intelligence Information Report")),
    vo("o41", "Over the rest of the flight, they log about twenty-five more on the infrared sensor. They call them cold orbs. They estimate their speeds at anywhere from two hundred and fifty to thirteen hundred miles an hour, and describe them as maneuvering aggressively, flying in formations, and appearing to react to the aircraft's weapons.",
       EV("v_oman1", 0.0, dict(id="DOW-UAP-PR117", date="September 8, 2021", place="Gulf of Oman", sensor="AC-130J infrared, filmed on a phone", src="U.S. Central Command"), w=1.2),
       EV("v_oman3", 0.0, dict(id="DOW-UAP-PR119", date="September 8, 2021", place="Gulf of Oman", sensor="AC-130J infrared, filmed on a phone", src="U.S. Central Command"))),
    vo("o42", "There's a reason it looks like this. The plane's video recorder wasn't working that night. What survives was filmed on a phone, pointed at the sensor screen.",
       EV("v_oman4", 0.0, dict(id="DOW-UAP-PR120", date="September 8, 2021", place="Gulf of Oman", sensor="Phone recording of a sensor display", src="U.S. Central Command"))),
    vo("o43", "That's true of much of the modern material. Dozens of the clips came from a classified network where military users had uploaded them, under titles they wrote themselves. A.A.R.O. says many of them lack a substantiated chain of custody.",
       EV("v_syria", 6.2, dict(id="DOW-UAP-PR051", date="2021", place="Central Command area", sensor="Infrared", src="Uploader title: “Syrian UAP instant acceleration”")),
       EV("v_iran4", 0.0, dict(id="DOW-UAP-PR050", date="August 26, 2022", place="Over water (uploader title: Iran)", sensor="Infrared", src="Uploader title: “4 UAP Formation”")),
       EV("v_sub", 0.0, dict(id="DOW-UAP-PR067", date="March 25, 2022", place="At sea", sensor="Infrared", src="Uploader title: “Multiple Spherical UAP … in and out of water”"))),
    vo("o44", "One of those titles reads: Air National Guard F-16 shoots down U.A.P. over Lake Huron, February twelfth, 2023. That shoot-down really happened. It was one of several unidentified objects brought down over North America that month, days after the Chinese balloon. The debris in Lake Huron was never recovered.",
       EV("v_huron", 12.5, dict(id="DOW-UAP-PR071", date="February 12, 2023", place="Lake Huron", sensor="Infrared", src="Uploader title: “F-16C … Shoots Down UAP over Lake Huron”"), w=1.3, crop="1480:830:217:119"),
       P("huron", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="cool", credit="Lake Huron in winter", label=REP)),
    vo("o45", "From the East China Sea, in 2024, nine seconds of infrared. A.A.R.O.'s description: a football-shaped body with three projections. The person who reported it gave no description at all.",
       EV("v_indopac", 0.0, dict(id="DOW-UAP-PR046", date="2024", place="East China Sea", sensor="Infrared", src="U.S. Indo-Pacific Command"), rate=0.8)),
    vo("o46", "September first, 2015. Over the Pantex Plant near Amarillo, Texas, where America assembles and takes apart its nuclear weapons, an unidentified object entered the airspace. The Energy Department's incident report, and an enhanced image from a ground surveillance radar tower, are in the files.",
       P("pantex", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="cool", credit="U.S. Department of Energy · Pantex Plant"),
       AI("10", None),
       PDF("d_pantex_img", [[1.0, 0.5, 0.4], [1.3, 0.5, 0.45]], credit="DOE-UAP-D001 · enhanced Pantex imagery")),
    vo("o47", "And then there are the triangles. A former military pilot told the F.B.I. about a night at Bagram Air Base, in Afghanistan, in 2002. The bureau turned his description into this image. In Colorado Springs, in 2023, another witness described a large triangle with red lights. The F.B.I. made this one.",
       P("i_bagram", [[1.0, 0.5, 0.5], [1.15, 0.5, 0.45]], grade="none", credit="FBI-UAP-D025 · FBI digital rendering", label="FBI DIGITAL RENDERING · 2026"),
       P("i_colo", [[1.0, 0.5, 0.5], [1.15, 0.5, 0.45]], grade="none", credit="FBI-UAP-D031 · FBI digital rendering", label="FBI DIGITAL RENDERING · 2026")),
    vo("o48", "That October, a police officer in Colorado filmed a light for fifteen minutes. The officer described it as silent, with flashing red, blue, and green lights. A.A.R.O. notes that phone cameras zoomed in on a distant light can distort its shape and motion.",
       EV("v_colo2", 60.0, dict(id="LLE-UAP-PR002", date="October 2023", place="Colorado", sensor="Phone camera (bottom half blurred by AARO)", src="Local law enforcement"), grade="none")),
    vo("o49", "And in the newest release, a memo A.A.R.O. wrote this year, about two federal employees at a sensitive national security site. They described a self-contained, smoke-like object, about four feet off the ground, gliding two or three hundred feet at a constant speed. Then it was gone. Silent. No exhaust. No heat signature. A.A.R.O. says it warrants further investigation.",
       PDF("d_smoke", [[1.0, 0.5, 0.3], [1.4, 0.5, 0.35]], credit="DOW-UAP-D276 · AARO memorandum for record", w=1.2),
       AI("none", Q("...a self-contained, smoke-like object...", "Witnesses, AARO memorandum for record · 2026", size=64))),

    # ================= CHAPTER 5 · UNRESOLVED =================
    card("Chapter Five", "Unresolved", id="ch5"),
    vo("o50", "So what is in the six hundred and two files? Sightings. Radar tracks. Phone videos of screens. F.B.I. interviews, and memos, and case files. Cases the government once explained, and cases it never could.",
       dict(k="ledger", rows=LEDGER[300:420], n=602, sub="files · nine releases", speed=1.4, w=1.2),
       EV("v_fa18", 0.0, dict(id="DOW-UAP-PR069", date="Not stated in file", place="Not stated in file", sensor="Infrared", src="Uploader title: “F/A-18 FLIR UAP”"), crop="1440:1080:220:0")),
    vo("o51", "What isn't in them matters just as much. No recovered craft. No bodies. Nothing the government says confirms anything from somewhere else. And when it labels a file unresolved, the reason it gives most often is the simplest one. Not enough data.",
       T(["NO RECOVERED CRAFT", "NO BIOLOGICAL MATERIAL", "NO CONFIRMED NON-HUMAN ORIGIN"], left=True, sfx="tick"),
       dict(k="stat", big="NOT ENOUGH DATA", size=110, sub="the most common reason a case stays unresolved")),
    vo("o52", "Which is almost exactly what General Samford told those reporters in 1952, about one of the best witnesses he had.", PDF("d_samford", [[1.3, 0.5, 0.5], [1.5, 0.5, 0.55]], credit="DOW-UAP-D267"), tail=0.3),
    sync("s06", "a_samford3", 164.1, 175.0, TAPE("AUDIO · DOW-UAP-PR173", "U.S. Air Force press conference · July 29, 1952", "Maj. Gen. John A. Samford", [[0, 4.5, "But he had no measuring devices to measure this thing or these things"], [4.5, 10.9, "that need to have measurement before it can become anything other than a sighting."]], sfx=[{"src": "tapehiss", "vol": 0.18}]), tail=0.8),
    vo("o53", "Seventy-four years later, the ask is the same. The Pentagon says it welcomes analysis from outside the government, and that the next batch of files is already being prepared.",
       AI("11", P("pentagon08", [[1.2, 0.5, 0.5], [1.35, 0.5, 0.5]], grade="cool", credit="The Pentagon, 2008 · David B. Gleason, CC BY-SA 2.0"))),
    vo("o54", "Somewhere in those files, there may be an answer that nobody has noticed yet. Or there may only be stars, and birds, and balloons, and weather. Seen by people who were honest enough to say what they couldn't explain.",
       C("v_tremonton", 19.0, grade="film52", weave=True, rate=0.5, credit="DOW-UAP-PR159"),
       AI("V5 09", P("i_colo", [[1.15, 0.5, 0.5], [1.3, 0.5, 0.5]], grade="none", credit="FBI-UAP-D031"))),
    vo("o55", "For now, that night in 1952 is still in the record. Seven small targets, fifteen miles south-southwest of Washington. Unresolved.",
       R(blips=SEVEN, marks=RMARK, head="RADAR · JULY 19, 1952 · 11:40 PM", label=RECON, w=1.4, sfx={"src": "ping", "vol": 0.22, "at": 0.5}), tail=2.5),
    hold(9.0, dict(k="end", lines=["UNRESOLVED", "All files quoted are public records released under PURSUE at war.gov/UFO",
                                   "Archive audio and film: U.S. Department of War, NASA · Music: Kevin MacLeod (incompetech.com), CC BY 3.0",
                                   "Sources for every fact are listed in the description"]), id="end"),
    hold(6.0, dict(k="brand", sub="Secret cases. Hidden truths.", sfx=[{"src": "boom1_far", "vol": 0.35, "at": 0.3}]), id="brand"),
]

MUSIC = [
    dict(at="open", until="o04", src="mu_drone_d", vol=0.5, fin=30),
    dict(at="o04", until="s01", src="mu_gathering_darkness", vol=0.28, fin=20),
    dict(at="o06", until="title", src="mu_phantom_from_space", vol=0.3, fin=20),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="o07", until="o12", src="mu_long_note_two", vol=0.28),
    dict(at="o12", until="ch2", src="mu_interloper", vol=0.26, fin=10),
    dict(at="o14", until="s02", src="mu_echoes_of_time", vol=0.24),
    dict(at="o17", until="o20", src="mu_ossuary_air", vol=0.26),
    dict(at="o20", until="o24", src="mu_drone_d", vol=0.45),
    dict(at="o24", until="ch3", src="mu_darkest_child", vol=0.22),
    dict(at="o29", until="ch4", src="mu_long_note_three", vol=0.26),
    dict(at="o36", until="o40", src="mu_phantom_from_space", vol=0.24),
    dict(at="o40", until="o46", src="mu_ossuary_turn", vol=0.24),
    dict(at="o46", until="ch5", src="mu_gathering_darkness", vol=0.24),
    dict(at="o50", until="o54", src="mu_dark_walk", vol=0.22),
    dict(at="o54", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="o20", src="subhum", vol=0.25), dict(at="o55", src="subhum", vol=0.25)]

FILM = dict(id="ufo", title="UNRESOLVED", voice=dict(ref="fd176117735446968cca7911ee4da42b", speed=1.0, name="DEEP STORY (fish.audio library voice)"),
            seq=SEQ, music=MUSIC, sfx=SFX, credits={})
Path(__file__).with_suffix(".json").write_text(json.dumps(FILM, ensure_ascii=False, indent=1), encoding="utf-8")
print("blocks", len(SEQ), "words", sum(len(b["text"].split()) for b in SEQ if b["t"] == "vo"))
