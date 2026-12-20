"""PROJECT MKULTRA — The Case Unsealed (declassified layer). Facts + sources: dc-mkultra.facts.md / dc-mkultra.sources.md
Build: python src/dclass/films/dc-mkultra.py && python scripts/dc_make.py dc-mkultra --check
Highlight rects come from the PDF text layer (Senate hearing scan) or from work/dclass/dc-mkultra/ocr.json (RapidOCR of the
other scans), via R(); every highlight / peel sits on text the narration quotes or reveals. No fake redactions."""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(__file__))
from _helpers import *

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
RAW = os.path.join(ROOT, "work", "dclass", "raw")
OCR = json.load(open(os.path.join(ROOT, "work", "dclass", "dc-mkultra", "ocr.json"), encoding="utf-8")) \
    if os.path.exists(os.path.join(ROOT, "work", "dclass", "dc-mkultra", "ocr.json")) else {}
_docs = {}


def _norm(s): return re.sub(r"[^a-z0-9]", "", s.lower())


def R(dimg, phrase, which=0, pad=0.004):
    """line rects (normalised) of `phrase` on page dimg='name@page': PDF text layer first, OCR json second"""
    name, pg = dimg.split("@"); pg = int(pg)
    if name not in _docs:
        import pymupdf; _docs[name] = pymupdf.open(os.path.join(RAW, name + ".pdf"))
    p = _docs[name][pg - 1]; W, Hh = p.rect.width, p.rect.height
    words = [w for w in p.get_text("words")]
    toks = phrase.split()
    # sequential word match on the text layer (tolerant of punctuation)
    nw = [_norm(w[4]) for w in words]; nt = [_norm(t) for t in toks]
    hits = []
    for i in range(len(nw) - len(nt) + 1):
        if all(nt[j] and (nw[i + j] == nt[j] or (j in (0, len(nt) - 1) and nt[j] in nw[i + j])) for j in range(len(nt))):
            hits.append(words[i:i + len(nt)])
    if len(hits) > which:
        lines = []
        for w in hits[which]:
            r = [w[0] / W, w[1] / Hh, w[2] / W, w[3] / Hh]
            if lines and abs(lines[-1][1] - r[1]) < 0.008:
                L = lines[-1]; lines[-1] = [min(L[0], r[0]), min(L[1], r[1]), max(L[2], r[2]), max(L[3], r[3])]
            else: lines.append(r)
        return [[round(a - pad, 4), round(b - pad, 4), round(c + pad, 4), round(d + pad, 4)] for a, b, c, d in lines]
    # OCR rows: proportional sub-rect of the row containing the phrase
    q = _norm(phrase); n = 0
    for x0, y0, x1, y1, txt in OCR.get(dimg, []):
        t = _norm(txt); k = t.find(q)
        if k < 0 and len(q) > 10:  # fuzzy: OCR noise — accept a 70% prefix match
            k = t.find(q[: int(len(q) * 0.7)])
        if k >= 0:
            if n == which:
                a = x0 + (x1 - x0) * k / max(1, len(t)); b = x0 + (x1 - x0) * min(1, (k + len(q)) / max(1, len(t)))
                return [[round(a - pad, 4), round(y0 - pad, 4), round(b + pad, 4), round(y1 + pad, 4)]]
            n += 1
    if os.environ.get("MK_SOFT"): print("NOT FOUND", dimg, repr(phrase)); return [[0.1, 0.1, 0.2, 0.12]]
    raise SystemExit(f"R(): '{phrase}' not found on {dimg}")


def HH(dimg, phrase, at=0.2, d=0.3, which=0):  # highlight every line of a phrase, one after another
    rs = R(dimg, phrase, which); step = d / len(rs)
    return [H(r, round(at + i * step, 3), round(step, 3)) for i, r in enumerate(rs)]


def ON(dimg, phrase, which=0, z=(1.55, 1.8), dx=0.0):  # camera move that settles on a phrase
    r = R(dimg, phrase, which)[0]; cy = (r[1] + r[3]) / 2; cx = min(0.62, max(0.38, (r[0] + r[2]) / 2 + dx))
    return [[z[0], 0.5, min(0.75, max(0.25, cy + 0.06))], [z[1], cx, min(0.78, max(0.22, cy))]]


def DOC(dimg, phrase=None, at=0.25, d=0.35, which=0, z=(1.55, 1.8), extra_hl=(), **k):
    hl = (HH(dimg, phrase, at, d, which) if phrase else []) + list(extra_hl)
    kb = k.pop("kb", None) or (ON(dimg, phrase, which, z) if phrase else None)
    return D(dimg, kb, hl=hl, **k)


HEAR = "Senate hearing · Aug. 3, 1977"
CH = "Church Committee report, 1976 (reprinted in the 1977 hearing)"
NYC, DC, DCL, DET, SF, MTL, LEX, LANG = [-73.99, 40.75], [-77.04, 38.90], [-79.33, 39.50], [-77.43, 39.43], [-122.42, 37.80], [-73.58, 45.50], [-84.50, 38.05], [-77.15, 38.95]

SEQ = [
 # ---------------- COLD OPEN ----------------
 hold(3.2, T(["NEW YORK CITY", "NOVEMBER 28, 1953"]), id="open", chapter="Cold open"),
 vo("c1", "In the early hours of November twenty-eighth, 1953, a government scientist went through a closed window on the tenth floor of a New York hotel. What had the C.I.A. given him? And why did the agency later try to destroy every file that could tell us?",
    P("mk_hotelpa2", [[1.1, 0.5, 0.35], [1.3, 0.5, 0.3]], grade="night", loc="The former Hotel Statler, Seventh Avenue, New York (recent photo)", sfx={"src": "subhum", "vol": 0.25}),
    DOC("mk_hearing@80", "closed window blind", at=0.35, d=0.4, z=(1.7, 2.1), tab="CHURCH COMMITTEE", ref=CH + " · p. 397", cnt=1)),
 vo("c2", "His name was Frank Olson. The man sharing his room that night was a C.I.A. officer. In his report he wrote that he woke to a loud crash of glass, and that Olson had crashed through the closed window blind and the closed window.",
    P("mk_hotelplan", [[1.3, 0.5, 0.45], [1.6, 0.52, 0.4]], grade="bw", fit="contain", loc="A typical floor of the hotel, as built"),
    DOC("mk_hearing@80", "crash of glass", at=0.15, d=0.25, z=(1.9, 2.2), extra_hl=HH("mk_hearing@80", "closed window blind and the closed window", 0.55, 0.3), ref=CH + " · p. 397", cnt=1, w=1.3)),
 vo("c3", "Nine days earlier, at a cabin in the Maryland woods, agency officers had put L.S.D. into his after-dinner drink without telling him. His widow and children would not learn that for more than twenty-one years.",
    P("mk_deepcreek", [[1.05, 0.5, 0.5], [1.2, 0.45, 0.5]], grade="cool", loc="Deep Creek Lake, western Maryland", credit="Nicolas Raymond, CC BY 2.0"),
    DOC("mk_ford_meet@1", "apologized on behalf of the U. S. Government", at=0.3, z=(1.8, 2.1), tab="WHITE HOUSE", ref="White House statement · July 21, 1975", cnt=2)),
 vo("c4", "The program behind it had a code name. {M.K. Ultra|MKULTRA}. In January 1973, on the director's order, its records were destroyed. For years, everyone believed they were gone. They were not.",
    T(["MKULTRA"], sfx="tick"),
    DOC("mk_destr75@1", "31 January 1973", at=0.35, d=0.25, z=(1.9, 2.2), tab="INSPECTOR GENERAL", ref="CIA Inspector General · Oct. 20, 1975", cnt=3, stamps=[ST("DESTROYED", 0.6, 0.55, 0.62, rot=-10)])),
 vo("c5", "This is what the surviving pages say. What the agency did, how it hid the work, and what is still missing.",
    D("mk_hearing@1", [[1.0, 0.5, 0.5], [1.12, 0.5, 0.45]], ref="Joint Senate hearing record · 1977", cnt=4), tail=0.8),
 opening("CIA · MKULTRA · 1953–1973", ref="JOINT HEARING · 95TH CONGRESS · AUG. 3, 1977"),
 title("PROJECT MKULTRA", "The CIA's secret drug experiments, and the files that survived"),

 # ---------------- FILE 01 ----------------
 chap("FILE 01", "The Cabin", id="ch1"),
 vo("a1", "Frank Olson was a civilian biochemist employed by the Army, an expert in airborne disease at Camp Detrick, Maryland, the Army's biological warfare center.",
    P("mk_detrick", [[1.05, 0.5, 0.5], [1.18, 0.55, 0.5]], grade="cool", loc="Fort Detrick, Frederick, Maryland (gate, recent photo)"),
    DOC("mk_ford_sign@1", "civilian biochemist", at=0.3, z=(1.8, 2.1), ref="President Ford, statement on S. 3035 · 1976", cnt=5)),
 vo("a2", "His unit, the Special Operations Division, had three jobs. Judge how open American bases were to germ attack. Develop ways to use biological weapons offensively. And do biological research for the C.I.A.",
    DOC("mk_hearing@78", "three primary functions", at=0.2, z=(1.6, 1.9), ref=CH + " · p. 395", cnt=6),
    T(["1 · VULNERABILITY TO BIOLOGICAL ATTACK", "2 · OFFENSIVE BIOLOGICAL WEAPONS", "3 · BIOLOGICAL RESEARCH FOR THE CIA"], left=True, sfx="tick"),
    P("mk_detrick_sphere", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="bw", loc="Camp Detrick test sphere, 1950s")),
 vo("a3", "His superior, Colonel Vincent Ruwet, described him as outstanding at his work, and wrote that before the experiment he noticed nothing to suggest Olson was of unsound mind.",
    D("mk_ruwet53@1", [[1.25, 0.5, 0.3], [1.5, 0.5, 0.24]], ref="Statement of Lt. Col. Vincent L. Ruwet · 1953", cnt=7, tab="EXHIBIT"),
    DOC("mk_hearing@78", "unsound mind", at=0.3, z=(1.9, 2.2), ref=CH + " · p. 395", cnt=6)),
 vo("a4", "On November eighteenth, 1953, ten scientists from Camp Detrick and the C.I.A. gathered for a review meeting at a cabin on Deep Creek Lake, in western Maryland. Three of them came from the agency's Technical Services Staff.",
    M([[-78.2, 39.3, 180], [-78.3, 39.3, 380]], pins=[dict(ll=DCL, name="Deep Creek Lake", sub="Nov. 18–20, 1953", at=0.35, red=True, side="l"), dict(ll=DET, name="Camp Detrick", at=0.15), dict(ll=DC, name="Washington", at=0.2)], sfx="whoosh"),
    DOC("mk_hearing@78", "Deep Creek Lake", at=0.2, z=(1.7, 2.0), extra_hl=HH("mk_hearing@78", "Technical Serv-", 0.6, 0.2), ref=CH + " · p. 395", cnt=6)),
 vo("a5", "One of the three was Sidney Gottlieb, a chemist who ran the chemical division of that staff. With him was another agency officer, Doctor Robert Lashbrook.",
    PR("mk_gottlieb", "SIDNEY GOTTLIEB · CHIEF, CHEMICAL DIVISION, TSS", tab="PERSONNEL", stamps=[ST("SUBJECT", 0.3, 0.75, 0.78, rot=-8)], credit="U.S. Government photo, via National Security Archive")),
 vo("a6", "After dinner on Thursday, November nineteenth, a bottle of Cointreau was passed around. Lashbrook had put L.S.D. in the bottle. Olson drank about seventy micrograms.",
    DOC("mk_hearing@77", "Cointreau", at=0.2, d=0.2, z=(1.8, 2.1), extra_hl=HH("mk_hearing@77", "approximately 70 micrograms", 0.5, 0.25), ref=CH + " · p. 394", cnt=6, w=1.2),
    T(["THURSDAY, NOVEMBER 19, 1953", "≈ 70 MICROGRAMS OF LSD"], sfx="tick")),
 vo("a7", "About twenty minutes after they finished their drinks, Gottlieb told the group what they had swallowed. One agency official later claimed the Army men had agreed an unwitting experiment would be desirable.",
    DOC("mk_hearing@79", "About twenty minutes", at=0.2, z=(1.8, 2.1), ref=CH + " · p. 396", cnt=6),
    DOC("mk_hearing@78", "agreed that an unwitting experiment would", at=0.3, z=(1.8, 2.1), ref=CH + " · p. 395", cnt=6)),
 vo("a8", "Ruwet said there was no such discussion, and that he would remember one, because his scientists would have strenuously objected to testing on people who did not know.",
    DOC("mk_hearing@78", "strenuously objected", at=0.35, z=(1.8, 2.1), ref=CH + " · p. 395", cnt=6), tail=0.7),
 vo("a9", "Six months before, Richard Helms, a senior officer in the clandestine service, had warned that the drug was dynamite, and that he must be told every time anyone intended to use it. Gottlieb went ahead with only his immediate supervisor's approval.",
    P("mk_helms_p", [[1.08, 0.5, 0.38], [1.2, 0.5, 0.34]], grade="archive", lt=["RICHARD HELMS", "Assistant Deputy Director for Plans, 1953"], credit="CIA photo"),
    DOC("mk_hearing@78", "dynamite", at=0.25, d=0.2, z=(1.9, 2.2), ref=CH + " · p. 395", cnt=6)),
 vo("a10", "Within days Olson was frightened and confused. The Senate's report says he showed symptoms of paranoia. His colleagues took him to New York, to a doctor named Harold Abramson, whose own work on L.S.D. was funded indirectly by the agency.",
    DOC("mk_hearing@77", "symptoms of para-", at=0.25, d=0.25, z=(1.8, 2.1), ref=CH + " · p. 394", cnt=6),
    M([[-75.6, 39.8, 160], [-75.4, 39.9, 300]], pins=[dict(ll=DC, name="Washington", at=0.1), dict(ll=NYC, name="New York", sub="Nov. 24, 1953", at=0.45, red=True)], routes=[dict(pts=[DC, [-75.6, 39.9], NYC], at=0.25, d=0.4, red=True)], sfx="whoosh")),
 vo("a11", "Abramson was an allergist. He held no degree in psychiatry. But he was close to Washington, experienced with L.S.D., and cleared by the C.I.A.",
    DOC("mk_hearing@80", "He held no degree in psychia-", at=0.2, d=0.3, z=(1.9, 2.2), extra_hl=HH("mk_hearing@80", "cleared by the CIA", 0.65, 0.2), ref=CH + " · p. 397", cnt=6)),
 vo("a12", "On Thanksgiving Day they flew him home to his family. On the way from the airport, Olson said he was afraid to face them. So he and Lashbrook turned around and flew back to New York the same day.",
    T(["THURSDAY, NOVEMBER 26", "THANKSGIVING"], sfx="tick"),
    DOC("mk_hearing@80", "afraid to face his family", at=0.3, z=(1.9, 2.2), ref=CH + " · p. 397", cnt=6, w=1.2)),
 vo("a13", "On Friday night, with no flight until morning, they checked into the Statler. They had martinis and dinner. Lashbrook said Olson seemed cheerful, almost the man he had known before the experiment. At eleven, Olson left a wake-up call and went to bed.",
    P("mk_hotelpa2", [[1.3, 0.3, 0.5], [1.5, 0.25, 0.5]], grade="night", loc="Seventh Avenue entrance (recent photo)"),
    DOC("mk_hearing@80", "was cheerful and appeared to enjoy", at=0.3, z=(1.8, 2.1), extra_hl=HH("mk_hearing@80", "left a call with the hotel operator", 0.7, 0.2), ref=CH + " · p. 397", cnt=6, w=1.2)),
 vo("a14", "At about two thirty in the morning, the glass broke.",
    P("mk_hotelpa", [[1.2, 0.5, 0.4], [1.45, 0.5, 0.35]], grade="night", label=REP, loc="A room in the same hotel, decades later", sfx={"src": "hit", "vol": 0.5, "at": 0.55}), tail=1.4),
 vo("a15", "Lashbrook's first call was to Gottlieb, at home. Then the hotel desk. Then Abramson, who said at first he wanted to be kept out of the thing completely.",
    DOC("mk_hearing@81", "telephoned Gottlieb at his home", at=0.15, d=0.25, z=(1.8, 2.1), extra_hl=HH("mk_hearing@81", "kept out of the thing completely", 0.6, 0.25), ref=CH + " · p. 398", cnt=6)),
 vo("a16", "The agency made sure the family received death benefits. It did not tell them how he had died. And it gave Lashbrook complete cover, so his connection to the C.I.A. would stay secret.",
    DOC("mk_hearing@81", "did not notify the Olsons", at=0.2, z=(1.8, 2.1), extra_hl=HH("mk_hearing@81", "supplied complete cover", 0.6, 0.25), ref=CH + " · p. 398", cnt=6)),
 vo("a17", "Inside, the agency's General Counsel called the failure to take reasonable precautions culpable negligence. Director Allen Dulles sent letters criticizing poor judgment. A note told the men these were not reprimands, and nothing would go in their files.",
    DOC("mk_hearing@81", "culpable negligence", at=0.25, d=0.2, z=(1.8, 2.1), ref=CH + " · p. 398", cnt=6),
    P("mk_dulles", [[1.05, 0.5, 0.35], [1.18, 0.5, 0.3]], grade="bw", lt=["ALLEN W. DULLES", "Director of Central Intelligence, 1953–61"]),
    DOC("mk_hearing@82", "These are not reprimands", at=0.25, z=(1.9, 2.2), ref=CH + " · p. 399", cnt=6)),
 vo("a18", "And the experiment that ended Frank Olson's life did not end the testing. It was the start of ten more years of it.",
    P("mk_ciahq", [[1.1, 0.5, 0.5], [1.3, 0.55, 0.5]], grade="cool", loc="CIA headquarters, Langley, Virginia"), tail=1.0),

 # ---------------- FILE 02 ----------------
 chap("FILE 02", "The Umbrella", id="ch2"),
 vo("b1", "To understand why, go back to the early nineteen fifties. Washington believed the Soviet Union and China were using drugs in interrogation and brainwashing. The C.I.A. had reports that Moscow had tried to buy the world's supply of L.S.D.",
    DOC("mk_hearing@75", "brainwashing", at=0.2, d=0.2, z=(1.7, 2.0), extra_hl=HH("mk_hearing@75", "world's supply", 0.6, 0.2), ref=CH + " · p. 392", cnt=6),
    M([[20, 45, 3.6], [30, 47, 4.6]], pins=[dict(ll=[37.6, 55.75], name="Moscow", at=0.3, red=True), dict(ll=[116.4, 39.9], name="Beijing", at=0.45, red=True), dict(ll=DC, name="Washington", at=0.15)], sfx="whoosh")),
 vo("b2", "One officer told the Senate it was hard to convey how frightening it all seemed at the time. We were literally terrified, he said.",
    Q("…we were literally terrified, because this was the one material that we had ever been able to locate that really had potential fantastic possibilities if used wrongly.", "A CIA officer, as quoted in the Church Committee report, 1976", size=52), tail=0.6),
 vo("b3", "On April third, 1953, Richard Helms proposed a special way to pay for highly sensitive research into the covert use of biological and chemical materials. Ten days later, Director Allen Dulles approved it.",
    P("mk_dulles53", [[1.05, 0.5, 0.45], [1.18, 0.5, 0.4]], grade="bw", loc="Allen Dulles sworn in as Director, Feb. 26, 1953", credit="CIA photo"),
    DOC("mk_hearing@73", "April 13, 1953", at=0.3, d=0.2, z=(1.9, 2.2), ref=CH + " · p. 390", cnt=6)),
 vo("b4", "Helms spelled out the goal. A chemical that causes a reversible, non-toxic, aberrant mental state. Something that could help in discrediting individuals, eliciting information, and implanting suggestions and other forms of mental control.",
    DOC("mk_hearing@82", "reversible non-toxic aberrant mental state", at=0.15, d=0.3, z=(1.7, 2.0), extra_hl=HH("mk_hearing@82", "discrediting individuals, eliciting information, and implant-", 0.55, 0.35), ref="Helms to Dulles, 4/3/53, as quoted in the Church Committee report", cnt=6, w=1.4)),
 vo("b5", "In 1963 the agency's Inspector General defined the program in one sentence. Research and development of chemical, biological, and radiological materials capable of employment in clandestine operations to control human behavior.",
    DOC("mk_ig63@1", "The MKULTRA activity is concerned with the research", at=0.15, d=0.2, z=(1.6, 1.85), extra_hl=HH("mk_ig63@1", "and development of chemical, biological, and radiological", 0.38, 0.17) + [H([0.182, 0.424, 0.80, 0.443], 0.56, 0.15), H(R("mk_ig63@1", "control human behavior")[0], 0.72, 0.12)],
        tab="INSPECTOR GENERAL", ref="CIA IG · Report of Inspection of MKULTRA · July 26, 1963", cnt=8, stamps=[ST("SECRET", 0.05, 0.72, 0.08, rot=-6)], w=1.3)),
 vo("b7", "Under the original plan, six percent of the technical division's research budget could be spent with no formal contracts at all, because contracts would reveal government interest. That share, the Inspector General found, was eventually set at twenty percent.",
    BARS("SHARE OF TSD RESEARCH BUDGET", [["1953 · spent without contracts", 6], ["Eventually set at", 20]], unit="%", src="Church Committee report; CIA Inspector General, 1963", hi=1),
    DOC("mk_ig63@1", "eventually set at 2o%", at=0.3, d=0.2, z=(1.8, 2.1), tab="INSPECTOR GENERAL", ref="CIA IG · July 26, 1963 · p. 1", cnt=8)),
 vo("b8", "Outside researchers got grants from what looked like private foundations. Their own universities and hospitals were not told the money came from the C.I.A.",
    DOC("mk_hearing@74", "ostensible research foundation auspices", at=0.2, d=0.3, z=(1.8, 2.1), extra_hl=HH("mk_hearing@74", "concealing the", 0.6, 0.15), ref=CH + " · p. 391", cnt=6)),
 vo("b9", "The chain of command looked like this. The Director approved. The clandestine service oversaw it. Gottlieb's chemists designed the work. Front organizations carried the money. And at the far end were universities, hospitals, prisons, and federal narcotics agents.",
    ORG("WHO RAN MKULTRA", [
        N("dci", "Director of Central Intelligence", "Allen Dulles · approved April 13, 1953", 0.5, 0.17, 0.02, dimg="mk_dulles"),
        N("ddp", "Clandestine service (DD/P)", "Richard Helms · proposed the program", 0.5, 0.38, 0.14, dimg="mk_helms_p"),
        N("tss", "Technical Services Staff · Chemical Division", "Sidney Gottlieb", 0.5, 0.59, 0.27, dimg="mk_gottlieb"),
        N("front", "Front foundations", "e.g. Society for the Investigation of Human Ecology", 0.2, 0.82, 0.42, red=True),
        N("inst", "Universities · hospitals · prisons", "80 institutions named in the surviving files", 0.5, 0.84, 0.55),
        N("fbn", "Bureau of Narcotics agents", "safehouses · New York, San Francisco", 0.8, 0.82, 0.68)],
        [["dci", "ddp"], ["ddp", "tss"], ["tss", "front", {"dash": True}], ["front", "inst", {"dash": True}], ["tss", "fbn", {"dash": True}]], focus="front", focusAt=0.5, w=1.6)),
 vo("b10", "The work was split into numbered subprojects. One hundred and forty-nine of them, according to the files that survived. Drugs and alcohol. Hypnosis. Sleep. Lie detectors. The tricks of stage magicians, for slipping a drug to someone unseen.",
    FILES(["SUBPROJECT 2", "SUBPROJECT 3", "SUBPROJECT 16", "SUBPROJECT 35", "SUBPROJECT 42", "SUBPROJECT 45", "SUBPROJECT 68", "SUBPROJECT 149"], 3, "MKULTRA · 149 SUBPROJECTS"),
    DOC("mk_hearing@10", "Aspects of magicians' art", at=0.35, d=0.2, z=(1.6, 1.9), extra_hl=HH("mk_hearing@10", "Research on hypnosis", 0.1, 0.15), ref="Adm. Stansfield Turner, prepared statement · " + HEAR, cnt=9)),
 vo("b11", "In May 1955, a draft memo listed what the chemical division was looking for. The first item reads: substances which will promote illogical thinking and impulsiveness to the point where the recipient would be discredited in public.",
    DOC("mk_hearing@125", "Suostances vhich vill premota illogical thinking", at=0.3, d=0.15, z=(1.7, 2.0), extra_hl=[H(R("mk_hearing@125", "and iroulsiveness to tha point whare the rocipient vould be")[0], 0.45, 0.15), H(R("mk_hearing@125", "diseredited in public.")[0], 0.6, 0.1)],
        tab="SUBPROJECT 35", ref="Draft memo, 5 May 1955 · hearing Appendix C, p. 123", cnt=10, w=1.4)),
 vo("b12", "Further down the list: materials that produce amnesia. Physical methods of producing shock and confusion. Substances to help a person withstand torture, coercion, and so-called brain-washing.",
    DOC("mk_hearing@125", "Materials and physical mathods vhich vill proauce", at=0.2, d=0.12, kb=[[1.6, 0.5, 0.55], [1.85, 0.5, 0.58]], extra_hl=[H(R("mk_hearing@125", "ammesia for ovents")[0], 0.33, 0.1), H(R("mk_hearing@125", "9. Physical nothods cf prccueing caock")[0], 0.5, 0.12), H(R("mk_hearing@125", "interrogation snd co-called")[0], 0.72, 0.12)],
        tab="SUBPROJECT 35", ref="Draft memo, 5 May 1955 · hearing Appendix C, p. 123", cnt=10)),
 vo("b13", "That memo sat in the file of Subproject Thirty-five. Through an intermediary, the agency gave {three hundred and seventy-five thousand dollars|$375,000} to the building fund of a private medical institution, so it looked like a private gift. Federal money then matched it.",
    DOC("mk_hearing@11", "contribution of $375,000 to a building fund", at=0.2, d=0.3, z=(1.75, 2.05), extra_hl=HH("mk_hearing@11", "matched by federal funds.", 0.7, 0.2), ref="Adm. Turner, prepared statement · " + HEAR, cnt=9),
    S("given secretly, through a cutout, to a hospital building fund", n=375000, pre="$", srcl="CIA statement to the Senate, 1977")),
 vo("b14", "In return the agency got space for its own research, and, in the words of one proposal, human patients and volunteers for experimental use.",
    DOC("mk_hearing@141", "Human patients and volunteers", at=0.3, d=0.3, z=(1.9, 2.2), tab="SUBPROJECT 35", ref="Subproject 35 proposal · hearing Appendix C, p. 139", cnt=11)),
 vo("b15", "At the federal addiction center in Lexington, Kentucky, prisoners serving drug sentences were given hallucinogens. As a reward, the Senate found, the addicts were provided with the drug of their addiction.",
    P("mk_lexington", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="bw", loc="U.S. Public Health Service Hospital, Lexington, Kentucky"),
    DOC("mk_hearing@74", "provided with the druz of their addiction", at=0.35, d=0.25, z=(1.9, 2.2), ref=CH + " · p. 391", cnt=6)),
 vo("b16", "In 1977 the agency counted the outsiders named in the surviving files. One hundred and eighty-five researchers and assistants, at eighty institutions. Forty-four colleges and universities. Fifteen foundations or drug companies. Twelve hospitals or clinics. Three prisons.",
    BARS("INSTITUTIONS NAMED IN THE MKULTRA FILES", [["Colleges & universities", 44], ["Foundations & drug companies", 15], ["Hospitals & clinics", 12], ["Penal institutions", 3]], unit="institutions", src="Adm. Turner, Senate hearing, Aug. 3, 1977", hi=0),
    DOC("mk_hearing@11", "44 colleges or universities", at=0.2, d=0.2, z=(1.8, 2.1), extra_hl=HH("mk_hearing@11", "and 3 penal institutions.", 0.6, 0.2), ref="Adm. Turner, prepared statement · " + HEAR, cnt=9)),
 vo("b17", "But the work that broke every rule did not happen in a laboratory. It happened in rented apartments in New York and San Francisco, run not by scientists, but by a narcotics agent.",
    M([[-98, 39, 10.5], [-98, 39.5, 12]], pins=[dict(ll=NYC, name="New York", at=0.3, red=True), dict(ll=SF, name="San Francisco", at=0.5, red=True, side="l")], sfx="whoosh"), tail=0.9),

 # ---------------- FILE 03 ----------------
 chap("FILE 03", "The Safehouses", id="ch3"),
 vo("d1", "Three days after Frank Olson died, an internal memo recorded that the C.I.A. had furnished a limited quantity of L.S.D. to a Mr. George White, Chief of the New York District of the Treasury's Narcotics Division.",
    DOC("mk_kirk53@1", "furnished a limited quantity of LSD", at=0.25, d=0.35, z=(1.7, 2.0), tab="INSPECTOR GENERAL", ref="Memo for the Inspector General, 'Use of LSD' · Dec. 1, 1953", cnt=12, stamps=[ST("SECRET", 0.05, 0.7, 0.06, rot=-5)], w=1.4)),
 vo("d2", "In the Senate's words, the final phase of testing was surreptitious administration to unwitting, non-volunteer subjects, in normal life settings, by undercover officers of the Bureau of Narcotics acting for the C.I.A.",
    DOC("mk_hearing@74", "surreptitious administration", at=0.15, d=0.2, z=(1.75, 2.05), extra_hl=HH("mk_hearing@74", "cover officers of the Bureau of Narcotics acting for the CIA.", 0.5, 0.3), ref=CH + " · p. 391", cnt=6)),
 vo("d3", "The method was simple. Make contact with someone, sometimes picked at random in a bar. Invite them back to a safehouse. Put the drug in their food or drink. Then watch, through a one-way mirror, with a tape recorder running in the next room.",
    P("mk_telegraph", [[1.05, 0.5, 0.5], [1.22, 0.48, 0.45]], grade="night", loc="San Francisco, Telegraph Hill (recent photo)", label=REP, credit="Guilhem Vellut, CC BY 2.0"),
    DOC("mk_hearing@83", "selected at random in a bar.", at=0.12, d=0.15, z=(1.8, 2.1), extra_hl=HH("mk_hearing@83", "one-way mirror and tape recorder", 0.65, 0.2), ref=CH + " · p. 400", cnt=6, w=1.3)),
 vo("d4", "There was no consent. No medical screening. No doctors on hand, and no follow-up. The Inspector General noted that some subjects became ill for hours or days, and at least one ended up in hospital.",
    T(["NO CONSENT", "NO MEDICAL SCREENING", "NO DOCTORS · NO FOLLOW-UP"], left=True, sfx="tick"),
    DOC("mk_hearing@83", "hospitalization in at least one case", at=0.35, d=0.25, z=(1.9, 2.2), ref="CIA IG, 1963, as quoted in the Church Committee report", cnt=6)),
 vo("d5", "The files name the subprojects. Subproject Three, in New York. Then Sixteen, called a continuation of Three, for realistic testing. Then Forty-two, which moved the work and paid a seaman to run it.",
    DOC("mk_hearing@116", "realistic testing", at=0.3, d=0.2, z=(1.9, 2.2), tab="SUBPROJECT 16", ref="Subproject 16 · hearing Appendix C, p. 114", cnt=13),
    DOC("mk_hearing@155", "seaman", at=0.35, d=0.15, z=(2.0, 2.3), tab="SUBPROJECT 42", ref="Subproject 42 · hearing Appendix C, p. 153", cnt=14)),
 vo("d6", "In August 1956, Gottlieb signed a memo about Subproject Forty-two's unusual accounts. It existed, he wrote, to give the agency a facility for conducting experiments involving the covert administration of physiologically active materials to unwitting subjects.",
    DOC("mk_sp42@1", "a facility for conducting experiments involving the covert administration of", at=0.3, d=0.2, kb=[[1.45, 0.5, 0.32], [1.8, 0.5, 0.29]], extra_hl=HH("mk_sp42@1", "physiologically active materials to unwitting subjects.", 0.52, 0.18),
        tab="SUBPROJECT 42", ref="Gottlieb, memo for the record · Aug. 17, 1956", cnt=15, stamps=[ST("SECRET", 0.05, 0.72, 0.04, rot=-5)], w=1.4)),
 vo("d7", "Helpers were paid small sums in cash, at irregular intervals. Normal receipts were not possible, he explained, because of the highly unorthodox nature of the work. Someone has written two words in the margin. George White.",
    DOC("mk_sp42@1", "in cash at irregular intervals.", at=0.15, d=0.15, kb=[[1.5, 0.5, 0.45], [1.8, 0.5, 0.45]], extra_hl=HH("mk_sp42@1", "3. Due to the highly unorthodox nature", 0.45, 0.2), tab="SUBPROJECT 42", ref="Gottlieb, memo for the record · Aug. 17, 1956", cnt=15, w=1.2),
    D("mk_sp42@1", [[1.5, 0.5, 0.36], [2.4, 0.56, 0.31]], tab="SUBPROJECT 42", ref="Handwritten in the margin: \"George White\"", cnt=15)),
 vo("d8", "In 1977, Senator Edward Kennedy read from the receipts for the San Francisco apartment. Two-way mirrors. Red bedroom curtains. French can-can dancers. Three framed Toulouse-Lautrec posters with black silk mats.",
    DOC("mk_hearing@52", "two-way mirrors", at=0.12, d=0.12, z=(1.6, 1.9), extra_hl=HH("mk_hearing@52", "French can-can dancers", 0.45, 0.12) + HH("mk_hearing@52", "three framed Toulouse Lautrec", 0.62, 0.15), ref="Sen. Kennedy · " + HEAR, cnt=16, w=1.3)),
 vo("d9", "And a phrase from the agent's own paperwork: called to the operation, midnight, and climax. Later writers would call the whole thing Operation Midnight Climax.",
    DOC("mk_hearing@52", "called to the operation, midnight, and climax.", at=0.25, d=0.3, z=(2.0, 2.3), ref="Sen. Kennedy · " + HEAR, cnt=16, stamps=[ST("MIDNIGHT CLIMAX", 0.7, 0.55, 0.86, rot=-9)]), tail=0.6),
 vo("d10", "Kennedy asked the C.I.A. director, Admiral Stansfield Turner, how many people had been drugged this way. No idea, Turner said. The agency's principal agent had been dead for two years.",
    P("mk_turner_p", [[1.05, 0.5, 0.35], [1.15, 0.5, 0.32]], grade="archive", lt=["ADM. STANSFIELD TURNER", "Director of Central Intelligence, 1977"]),
    DOC("mk_hearing@42", "No idea.", at=0.3, d=0.15, z=(2.0, 2.3), ref=HEAR + " · p. 38", cnt=16)),
 vo("d11", "The secrecy was deliberate. In 1957, the Inspector General wrote that precautions must be taken not only against enemy forces, but to conceal these activities from the American public in general.",
    DOC("mk_hearing@77", "tivities from the American public in general.", at=0.3, d=0.25, z=(1.8, 2.1), ref="CIA IG survey of TSD, 1957, as quoted by the Church Committee", cnt=6)),
 vo("d13", "In the spring of 1963, an inspector named John Vance stumbled onto the safehouse testing during a routine survey. The Inspector General's report on it was typed in a single copy.",
    D("mk_ig63@1", [[1.0, 0.5, 0.5], [1.25, 0.5, 0.42]], tab="INSPECTOR GENERAL", ref="CIA IG · July 26, 1963", cnt=8, stamps=[ST("EYES ONLY", 0.4, 0.62, 0.86, rot=-6)]),
    DOC("mk_hearing@75", "John Vance", at=0.25, d=0.15, z=(2.0, 2.3), ref=CH + " · p. 392", cnt=6)),
 vo("d14", "It contains a sentence that explains a great deal of what came later. Present practice is to maintain no records of the planning and approval of test programs.",
    D("mk_ig63@16", [[1.5, 0.5, 0.3], [1.95, 0.55, 0.35]], red=[RB(r, 0.35) for r in R("mk_ig63@16", "Present practice is to maintain") + R("mk_ig63@16", "no records of the planning and approval of test programs.")],
      hl=HH("mk_ig63@16", "Present practice is to maintain", 0.55, 0.12) + HH("mk_ig63@16", "no records of the planning and approval of test programs.", 0.67, 0.18),
      tab="INSPECTOR GENERAL", ref="CIA IG · Report of Inspection of MKULTRA · 1963 · p. 14", cnt=8, w=1.3)),
 vo("d15", "Helms, by then head of the clandestine service, told the Inspector General he had briefed Director John McCone, and that the Director indicated no disagreement, and therefore the testing will continue.",
    DOC("mk_hearing@84", "the Director indicated no disagreement and therefore", at=0.35, d=0.3, z=(1.9, 2.2), ref=CH + " · p. 401", cnt=6)),
 vo("d16", "It was suspended anyway. In November 1963, Helms, Gottlieb, and the agency's top managers met in the office of the Deputy Director, General Carter. Gottlieb argued for continuing the unwitting tests, because controlled testing, he said, cannot be depended upon for accurate results.",
    D("mk_ig63memo@1", [[1.4, 0.45, 0.4], [1.75, 0.45, 0.46]], hl=HH("mk_ig63memo@1", "certain drugs on unwitting U.S.citizens.", 0.2, 0.15) + HH("mk_ig63memo@1", "unwitting testing,using as the principal point that controlled testing", 0.5, 0.15) + HH("mk_ig63memo@1", "cannot be depended upon for accurate results.", 0.66, 0.12),
      tab="MEMO FOR THE RECORD", ref="CIA memo for the record · Nov. 29, 1963", cnt=17, w=1.3)),
 vo("d17", "Helms kept pushing. Unwitting testing, he argued, was the only realistic method, because real operational targets would certainly be unwitting. A year later, he put down in writing: we have no answer to the moral issue.",
    DOC("mk_hearing@84", "the only realistic method", at=0.2, d=0.2, z=(1.8, 2.1), ref=CH + " · p. 401", cnt=6),
    DOC("mk_hearing@85", "we have no answer to the moral", at=0.3, d=0.25, z=(2.0, 2.3), ref="Helms to the DCI, Nov. 9, 1964, as quoted by the Church Committee", cnt=6)),
 vo("d18", "The safehouse tests ended. But the money had been flowing elsewhere for years, and one subproject was running across the border, in Canada.",
    M([[-74, 43, 40], [-73.6, 45.4, 90]], pins=[dict(ll=MTL, name="Montreal", sub="Canada", at=0.4, red=True), dict(ll=NYC, name="New York", at=0.15)], sfx="whoosh"), tail=0.8),

 # ---------------- FILE 04 ----------------
 chap("FILE 04", "Montreal", id="ch4"),
 vo("e1", "Subproject Sixty-eight. A draft memo dated February twenty-sixth, 1957, describes a study of the effects upon human behavior of the repetition of verbal signals.",
    D("mk_sp68@1", [[1.3, 0.6, 0.3], [1.65, 0.64, 0.24]], hl=HH("mk_sp68@1", "search program, the'eifects upon human behavior of the repetition of", 0.45, 0.2) + HH("mk_sp68@1", "verbal signais.", 0.65, 0.1),
      tab="SUBPROJECT 68", ref="CIA draft memo for the record · Feb. 26, 1957", cnt=18, stamps=[ST("DRAFT", 0.1, 0.2, 0.1, rot=-6, col="blue")], w=1.2)),
 vo("e2", "The researcher was Doctor Ewen Cameron, chairman of the department of psychiatry at McGill University, and director of its psychiatric hospital, the Allan Memorial Institute, in a mansion on the side of Mount Royal.",
    PR("mk_cameron", "DR. D. EWEN CAMERON · McGILL UNIVERSITY", tab="PERSONNEL", credit="CMAJ, public domain"),
    P("mk_allan", [[1.05, 0.5, 0.5], [1.22, 0.55, 0.42]], grade="cool", loc="Allan Memorial Institute (Ravenscrag), Montreal", credit="Thomas1313, CC BY-SA 3.0")),
 vo("e3", "The plan called for drugs to break down the ongoing patterns of a patient's behavior. Artane. Anectine. Bulbocapnine. Curare. L.S.D.",
    D("mk_sp68@1", [[1.5, 0.62, 0.42], [1.85, 0.64, 0.45]], hl=HH("mk_sp68@1", "(1) A search for chemical agents which will breakdowm the ongoing", 0.25, 0.2) + HH("mk_sp68@1", "patterns of behavior:", 0.45, 0.1), tab="SUBPROJECT 68", ref="CIA draft memo · Feb. 26, 1957", cnt=18),
    T(["ARTANE", "ANECTINE", "BULBOCAPNINE", "CURARE", "LSD-25"], left=True, sfx="tick")),
 vo("e4", "The money came through the Society for the Investigation of Human Ecology, acting, the memo says, in the capacity of a cover organization. Thirty-eight thousand, one hundred and eighty dollars, for two years.",
    D("mk_sp68@2", [[1.4, 0.62, 0.25], [1.75, 0.66, 0.27]], hl=HH("mk_sp68@2", "Investigation cf Human Ecology,: Inc. The Society:will act in the capacity", 0.2, 0.15) + HH("mk_sp68@2", "of a cover organization.", 0.36, 0.12) + HH("mk_sp68@2", "years will be $38, 180.00.", 0.7, 0.15), tab="SUBPROJECT 68", ref="CIA draft memo · Feb. 26, 1957 · p. 2", cnt=18, w=1.3),
    S("for two years of Subproject 68, paid through a cover foundation", n=38180, pre="$", srcl="CIA memo, Feb. 26, 1957")),
 vo("e5", "Then one line. Doctor Cameron, the principal investigator, and his staff will remain completely unwitting of U.S. Government interest.",
    D("mk_sp68@2", [[1.6, 0.64, 0.66], [2.0, 0.68, 0.69]], red=[RB(r, 0.3) for r in R("mk_sp68@2", "1) Dr: Cameron, the principal investigator, and his staii") + R("mk_sp68@2", "will remain. completely unwitting of U.S. Government")],
      hl=HH("mk_sp68@2", "will remain. completely unwitting of U.S. Government", 0.5, 0.2), tab="SUBPROJECT 68", ref="CIA draft memo · Feb. 26, 1957 · p. 2", cnt=18, stamps=[ST("UNWITTING", 0.8, 0.55, 0.78, rot=-8)]), tail=0.7),
 vo("e6", "So the memo says even the doctor was not to know who was paying. His patients certainly did not. Most had come to the hospital for ordinary treatment.",
    P("mk_allan2", [[1.05, 0.5, 0.5], [1.2, 0.45, 0.45]], grade="cool", loc="Allan Memorial Institute, Montreal", credit="The Cosmonaut, CC BY-SA 2.5 CA")),
 vo("e7", "Canadian reporting and the patients' own accounts describe what Cameron did. Drug-induced sleep for days or weeks. Repeated electroshock. L.S.D. And tape-recorded messages played to patients for hours on end, a technique he called psychic driving.",
    T(["DRUG-INDUCED SLEEP", "REPEATED ELECTROSHOCK", "LSD", "\"PSYCHIC DRIVING\""], left=True, sfx="tick"),
    P("mk_allan", [[1.5, 0.45, 0.45], [1.8, 0.45, 0.42]], grade="night")),
 vo("e9", "One patient was Velma Orlikow, the wife of a Canadian member of Parliament. She was admitted in 1957 for depression after giving birth. Her family says she was never the same.",
    T(["VELMA ORLIKOW", "ADMITTED 1957 · POSTPARTUM DEPRESSION"], left=True)),
 vo("e10", "She sued the C.I.A., and in 1988 the agency paid compensation to her and other former patients. In 1992 Canada, which had also funded Cameron's work, offered one hundred thousand dollars each to surviving patients. More than seventy were paid.",
    S("Canadian payments to surviving former patients, 1992", n=100000, pre="$", post=" each", srcl="CBC News")),
 vo("e11", "By the late nineteen sixties, the program was winding down. In 1973 the two men most responsible for it were both about to leave the agency. Before they went, they made a decision about the files.",
    P("mk_ciahq", [[1.3, 0.5, 0.5], [1.5, 0.52, 0.48]], grade="night"), tail=0.9),

 # ---------------- FILE 05 ----------------
 chap("FILE 05", "Shred Everything", id="ch5"),
 vo("f1", "January 1973. Richard Helms was the C.I.A. director, and on his way out. Sidney Gottlieb, now chief of the Technical Services Division, was retiring too.",
    P("mk_helms", [[1.2, 0.33, 0.4], [1.4, 0.3, 0.38]], grade="archive", lt=["RICHARD HELMS", "Director of Central Intelligence, 1966–73"], credit="Yoichi Okamoto, White House (NARA)")),
 vo("f2", "Helms later told the Senate how it happened. Gottlieb came to him and said that he was retiring and that I was retiring, and he thought it would be a good idea if these files were destroyed.",
    DOC("mk_hearing@86", "came to me and said that he was retiring", at=0.2, d=0.3, z=(1.8, 2.1), extra_hl=HH("mk_hearing@86", "were destroyed.", 0.65, 0.15), ref="Helms testimony, 9/11/75, as quoted by the Church Committee", cnt=6, w=1.2)),
 vo("f3", "Why? So that anybody who assisted us in the past, Helms said, would not be subject to follow-up or questions. Embarrassment, if you will.",
    DOC("mk_hearing@87", "embarrassment, if you will.", at=0.35, d=0.25, z=(2.0, 2.3), ref="Helms testimony, 9/11/75 · Church Committee report, p. 404", cnt=6)),
 vo("f4", "It broke the agency's own rule on records, which said retiring files must ensure that the complete story can be reconstructed in later years. At least one of Gottlieb's assistants protested.",
    DOC("mk_hearing@87", "reconstructed", at=0.25, d=0.2, z=(1.8, 2.1), extra_hl=HH("mk_hearing@87", "at least one assistant to Dr. Gottlieb protested", 0.65, 0.2), ref=CH + " · p. 404", cnt=6)),
 vo("f5", "A 1975 Inspector General memo fixed the dates. Destruction notices, dated January thirtieth. Then, on Gottlieb's instruction, January thirty-first, 1973. Both the branch files, and records called back from the archives, were destroyed.",
    D("mk_destr75@1", [[1.5, 0.42, 0.62], [1.85, 0.42, 0.67]], hl=HH("mk_destr75@1", "show that therecords were destroyed on theinstruction ofDr.", 0.35, 0.15) + HH("mk_destr75@1", "Sidney Gottlieb,then Chief;TSD,on 31 January 1973..Both Branch", 0.5, 0.15) + HH("mk_destr75@1", "files and records retrieved from Archives were destroyed.", 0.65, 0.15), tab="INSPECTOR GENERAL", ref="CIA Inspector General · Oct. 20, 1975", cnt=3, w=1.3),
    D("mk_destr75@2", [[1.5, 0.45, 0.27], [1.85, 0.42, 0.28]], hl=HH("mk_destr75@2", "detection)were destroyed on 30 January 1973rather than the", 0.3, 0.2), tab="INSPECTOR GENERAL", ref="CIA Inspector General · Oct. 20, 1975 · p. 2", cnt=3)),
 vo("f6", "A presidential commission later counted what was lost. A total of one hundred and fifty-two separate files.",
    CNT(152, "separate MKULTRA files ordered destroyed in 1973", unit="FILES", srcl="Rockefeller Commission, 1975"),
    DOC("mk_rock75@2", "152 separate tiles.", at=0.3, d=0.2, z=(1.9, 2.2), ref="Report to the President, Commission on CIA Activities · 1975 · p. 226", cnt=19)),
 vo("f7", "The same memo recorded one more loss. A box of {M.K. Ultra|MKULTRA} material, retired in March 1974, was recalled by the technical office in January 1975. It was missing, with no satisfactory explanation.",
    D("mk_destr75@2", [[1.6, 0.42, 0.44], [1.95, 0.42, 0.48]], hl=HH("mk_destr75@2", "materia1 was recalled from Archives.by 0TS on 8 January 1975", 0.3, 0.15) + HH("mk_destr75@2", "however, that the material is'missingwith no satisfactory", 0.6, 0.15), tab="INSPECTOR GENERAL", ref="CIA Inspector General · Oct. 20, 1975 · p. 2", cnt=3, stamps=[ST("MISSING", 0.7, 0.62, 0.52, rot=-8)])),
 vo("f9", "Then came 1975. A commission chaired by Vice President Nelson Rockefeller reported on C.I.A. activities inside the United States. One paragraph described an employee of the Army who was given L.S.D. without his knowledge, and jumped from a tenth floor window.",
    P("mk_rockrep", [[1.05, 0.5, 0.5], [1.2, 0.45, 0.45]], grade="archive", loc="President Ford receives the commission's report, June 1975", credit="Gerald R. Ford Library"),
    DOC("mk_rock75@3", "tenth floor window", at=0.35, d=0.2, z=(1.9, 2.2), ref="Rockefeller Commission report · June 1975 · p. 227", cnt=19, w=1.3)),
 vo("f10", "It did not name him. But when the Washington Post reported it, the Olson family recognized the story.",
    D("mk_ford_meet@2", [[1.3, 0.5, 0.4], [1.6, 0.5, 0.45]], tab="FAMILY STATEMENT", ref="Olson family statement · July 1975 (Ford Library)", cnt=2)),
 vo("f11", "On July twenty-first, 1975, President Gerald Ford met Alice Olson and her three grown children at the White House, and apologized on behalf of the U.S. Government.",
    DOC("mk_ford_meet@1", "apologized on behalf of the U. S. Government", at=0.35, d=0.25, z=(1.8, 2.1), tab="WHITE HOUSE", ref="White House statement · July 21, 1975", cnt=2)),
 vo("f12", "Congress passed a private bill for the family. Signing it, Ford said the drug would appear to have been a proximate cause of his death, and that he was opposed to giving people drugs without their knowledge and consent.",
    DOC("mk_ford_sign@1", "proximate cause of his death", at=0.3, d=0.2, z=(1.9, 2.2), ref="President Ford, statement on S. 3035 · 1976", cnt=5)),
 vo("f13", "The Senate's Church Committee dug into the drug programs that same year. Helms testified. Gottlieb testified. And the answer was always the same. The records were gone.",
    D("mk_hearing@72", [[1.2, 0.5, 0.55], [1.5, 0.5, 0.6]], hl=HH("mk_hearing@72", "MKULTRA records were destroyed", 0.4, 0.2), ref=CH + " · p. 389", cnt=6)),
 vo("f14", "As Senator Kennedy put it, no one could be found who remembered the details. Not the director who ordered the documents destroyed. Not the official responsible for the program. Nor any of his associates.",
    DOC("mk_hearing@7", "not the official responsible for the program", at=0.3, d=0.25, z=(1.8, 2.1), ref="Sen. Kennedy, opening statement · " + HEAR, cnt=20)),
 vo("f15", "We believed that the record, incomplete as it was, was as complete as it was going to be, Kennedy said. Then one man filed a request.",
    DOC("mk_hearing@7", "as complete as it was going to be", at=0.3, d=0.3, z=(1.9, 2.2), ref="Sen. Kennedy · " + HEAR, cnt=20), tail=1.0),

 # ---------------- FILE 06 ----------------
 chap("FILE 06", "The Boxes", id="ch6"),
 vo("g1", "John Marks was a former State Department official turned writer. He filed Freedom of Information requests for the C.I.A.'s records on behavior control. One was logged as {F seventy-six, three seventy-four|F-76-374}.",
    DOC("mk_hearing@106", "F-76-374", at=0.4, d=0.15, z=(2.0, 2.3), tab="OTS MEMO", ref="Office of Technical Service memo · June 22, 1977 · hearing Appendix B", cnt=21)),
 vo("g2", "A records officer, Frank Laubinger, took it on. He got permission to search the Retired Records Center, and looked not only in the expected files, but in every file the branch had any conceivable connection with.",
    DOC("mk_hearing@18", "Retired Records Center", at=0.2, d=0.15, z=(1.8, 2.1), extra_hl=HH("mk_hearing@18", "through every file with which the", 0.5, 0.25), ref="Adm. Turner · " + HEAR + " · p. 14", cnt=22)),
 vo("g3", "Very late in March 1977, he found seven boxes.",
    DOC("mk_hearing@18", "Very late in March, he discovered these seven boxes.", at=0.25, d=0.3, z=(2.0, 2.3), ref="Adm. Turner · " + HEAR + " · p. 14", cnt=22, stamps=[ST("FOUND", 0.7, 0.62, 0.62, rot=-8)]), tail=1.0),
 vo("g4", "They were not the program files. They were working copies kept by the Budget and Fiscal Section, sent to the records center in 1970. Turner's letter to the Senate put it plainly. Filed under financial accounts.",
    DOC("mk_hearing@9", "Budget and Fiscal", at=0.25, d=0.15, z=(1.8, 2.1), ref="Adm. Turner, prepared statement · " + HEAR, cnt=9),
    DOC("mk_hearing@109", "filed under financial accounts", at=0.3, d=0.2, z=(1.9, 2.2), tab="DCI LETTER", ref="Turner to Sen. Inouye · July 15, 1977", cnt=23)),
 vo("g5", "A memo from June 1977 explains why they survived. Gottlieb had retrieved and destroyed all the {M.K. Ultra|MKULTRA} documents he was able to locate. These, filed with the accountants, he had missed.",
    D("mk_hearing@106", [[1.6, 0.55, 0.52], [1.9, 0.58, 0.56]], red=[RB(r, 0.45) for r in R("mk_hearing@106", "retrieved and destroyed all the MKULTRA documents he was able to locate")],
      tab="OTS MEMO", ref="Office of Technical Service memo · June 22, 1977", cnt=21, w=1.3)),
 vo("g6", "Turner first estimated five thousand pages. It turned out to be closer to eight thousand. One hundred and forty-nine subprojects, and papers on thirty-three more.",
    CNT(8000, "pages in the seven boxes, by the CIA's estimate", unit="PAGES", srcl="Adm. Turner, Senate hearing, 1977"),
    DOC("mk_hearing@18", "closer to 8,000 pages", at=0.3, d=0.2, z=(1.9, 2.2), ref="Adm. Turner · " + HEAR + " · p. 14", cnt=22)),
 vo("g7", "The agency took more than three months to tell Congress. On July fifteenth, Turner wrote to the Senate Intelligence Committee. I find it my duty to report to you now, he wrote, that our continuing search has uncovered certain papers.",
    DOC("mk_hearing@109", "I find it my duty to report", at=0.35, d=0.25, z=(1.8, 2.1), tab="DCI LETTER", ref="Turner to Sen. Inouye · July 15, 1977", cnt=23, w=1.2),
    P("mk_turner", [[1.05, 0.5, 0.45], [1.2, 0.55, 0.4]], grade="archive", loc="Turner sworn in as Director, with President Carter · March 9, 1977", credit="CIA photo")),
 vo("g8", "On August third, 1977, at seven minutes past nine in the morning, a joint hearing of two Senate committees opened in room twelve-oh-two of the Dirksen Senate Office Building.",
    DOC("mk_hearing@5", "WEDNESDAY, AUGUST 3, 1977", at=0.2, d=0.2, z=(1.6, 1.9), ref=HEAR + " · p. 1", cnt=20),
    T(["AUGUST 3, 1977 · 9:07 A.M.", "ROOM 1202 · DIRKSEN BUILDING"], sfx="tick")),
 vo("g9", "Kennedy opened with this. One individual, through a Freedom of Information request, accomplished what two U.S. Senate committees could not.",
    DOC("mk_hearing@7", "accomplished what two U.S. Senate committees", at=0.25, d=0.3, z=(1.9, 2.2), ref="Sen. Kennedy · " + HEAR, cnt=20, w=1.2), tail=0.6),
 vo("g10", "What the boxes added. Six subprojects with evidence of tests on unwitting subjects. Unwitting testing on criminal sexual psychopaths confined at a state hospital. Research on a knockout drug, run in parallel with work on painkillers for cancer patients.",
    DOC("mk_hearing@10", "6 subprojects involving tests on unwitting subjects.", at=0.15, d=0.15, z=(1.8, 2.1), ref="Adm. Turner, prepared statement · " + HEAR, cnt=9),
    DOC("mk_hearing@11", "criminal sexual psychopaths", at=0.3, d=0.2, z=(1.8, 2.1), extra_hl=HH("mk_hearing@11", "knock-out", 0.6, 0.12), ref="Adm. Turner, prepared statement · " + HEAR, cnt=9)),
 vo("g11", "And the names. Of researchers, and of institutions, many of whom never knew who was really paying. The C.I.A., Kennedy said, funded leading researchers, often without their knowledge.",
    DOC("mk_hearing@7", "It funded leading researchers, often without their knowledge.", at=0.35, d=0.3, z=(1.9, 2.2), ref="Sen. Kennedy · " + HEAR, cnt=20)),
 vo("g12", "Senator Daniel Inouye, the committee chairman, asked the agency to report back in three months on what it had done to find the victims, and to help them.",
    DOC("mk_hearing@39", "report back to this committee in 3 months", at=0.3, d=0.25, z=(1.9, 2.2), ref="Sen. Inouye · " + HEAR + " · p. 35", cnt=20)),
 vo("g15", "So what do the documents prove? That the director of the C.I.A. approved a program to find drugs that could control human behavior. That it tested them on Americans who never agreed.",
    D("mk_hearing@73", [[1.2, 0.5, 0.35], [1.45, 0.5, 0.35]], hl=HH("mk_hearing@73", "April 13, 1953", 0.2, 0.15), ref=CH + " · p. 390", cnt=6),
    PR("mk_gottlieb", "SIDNEY GOTTLIEB · RETIRED 1973", tab="PERSONNEL")),
 vo("g16", "That it hid the money behind foundations, the work from Congress, and the truth from a grieving family. And that when the testing ended, no one involved was disciplined.",
    DOC("mk_hearing@86", "none of the individuals involved were subject", at=0.35, d=0.25, z=(1.9, 2.2), ref=CH + " · p. 403", cnt=6)),
 vo("g17", "And what is still missing? The full files. The names of most of the people dosed in the safehouses. Even how many there were. That number was in the records that were destroyed.",
    D("mk_destr75@1", [[1.0, 0.5, 0.5], [1.15, 0.5, 0.45]], tab="INSPECTOR GENERAL", cnt=3, stamps=[ST("DESTROYED", 0.2, 0.55, 0.62, rot=-10)])),
 vo("g18", "For Frank Olson's sons, even the official account of his death stayed open. In 1994 they had his body exhumed. A forensic team led by James Starrs reported a head injury it believed came before the fall. Other experts disputed that.",
    T(["1994 · EXHUMATION", "FAMILY'S FORENSIC TEAM: HEAD INJURY BEFORE THE FALL", "DISPUTED BY OTHER EXPERTS"], left=True, sfx="tick")),
 vo("g19", "In 2012 the sons sued the C.I.A., alleging their father had been murdered. A federal judge dismissed the case the following year. The claim has never been proven, and the agency's account has never been fully believed by the family.",
    T(["2012 · FAMILY SUES THE CIA", "2013 · CASE DISMISSED"], left=True, sfx="tick")),
 vo("g20", "Twenty years after the glass broke on the tenth floor, the men in charge made sure no one could reconstruct the story. They almost succeeded.",
    P("mk_hotelpa", [[1.2, 0.5, 0.4], [1.45, 0.5, 0.35]], grade="night", label=REP)),
 vo("g21", "What saved it was a filing decision nobody remembered, seven boxes kept with the accountants, and one man who kept asking.",
    DOC("mk_hearing@8", "seven boxes", at=0.3, d=0.2, z=(1.9, 2.2), ref="Adm. Turner, prepared statement · " + HEAR, cnt=24), tail=2.0),
 end(["PROJECT MKULTRA", "Documents: U.S. Senate (1977 hearing, Church Committee report); CIA (Inspector General 1963 & 1975; MKULTRA subproject files, via CIA reading room and the National Security Archive); Rockefeller Commission (1975); Gerald R. Ford Library",
      "Photographs: public domain U.S. Government; Kurt Kaiser (CC0); Nicolas Raymond, Guilhem Vellut (CC BY 2.0); Thomas1313 (CC BY-SA 3.0); The Cosmonaut (CC BY-SA 2.5 CA)",
      "Music: Kevin MacLeod (incompetech.com), CC BY 3.0 · Narration: AI voice"]),
 brand(),
]

MUSIC = [
    dict(at="open", until="title", src="mu_drone_d", vol=0.42, fin=20),
    dict(at="ch1", until="a14", src="mu_dark_fog", vol=0.2, fin=40),
    dict(at="a15", until="ch2", src="mu_heartbreaking", vol=0.16, fin=40),
    dict(at="ch2", until="b17", uoff=8, src="mu_gathering_darkness", vol=0.18, fin=40),
    dict(at="ch3", until="d10", src="mu_interloper", vol=0.17, fin=40),
    dict(at="d11", until="ch4", src="mu_ossuary_air", vol=0.17, fin=40),
    dict(at="ch4", until="ch5", src="mu_lightless_dawn", vol=0.17, fin=40),
    dict(at="ch5", until="f15", src="mu_dark_walk", vol=0.18, fin=40),
    dict(at="ch6", until="g17", src="mu_echoes_of_time", vol=0.17, fin=40),
    dict(at="g18", until="brand", uoff=6, src="mu_long_note_two", vol=0.22, fin=40),
]
SFX = [dict(at="c4", src="subhum", vol=0.2), dict(at="g3", src="boom_hit", vol=0.35, off=1.2), dict(at="f6", src="boom1_far", vol=0.3)]

write(__file__, "dc-mkultra", "PROJECT MKULTRA", SEQ, MUSIC, sfx=SFX, docs_total=24, case="MKULTRA",
      credits={"mk_helms_p": "CIA photo", "mk_dulles53": "CIA photo", "mk_cameron": "CMAJ, public domain", "mk_hotelpa": "Kurt Kaiser, CC0", "mk_hotelpa2": "CC0",
               "mk_turner_p": "U.S. Navy", "mk_turner": "CIA photo", "mk_rockrep": "Gerald R. Ford Library", "mk_detrick": "U.S. Army", "mk_detrick_sphere": "U.S. Army",
               "mk_lexington": "U.S. Public Health Service", "mk_ciahq": "Carol M. Highsmith (LOC)", "mk_gottlieb": "U.S. Government photo"})
