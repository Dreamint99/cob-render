"""THE DATA FILES · FILE 06 — IT WAS SCRIPTED. How WWE's "fake" works and how the audience was kept inside the illusion,
told only through state law, congressional letters, court records and SEC filings.
  python src/usdoc/films/df-wwe.py && python scripts/df_make.py df-wwe --check
Facts and sources: df-wwe.facts.md · media licences: work/datafiles/meta/df-wwe.json
Living people: Vince McMahon was acquitted in 1994, settled with the SEC in 2025 without admitting or denying, has never been
criminally charged in the 2022–25 matters and denies the 2024 lawsuit's allegations. Nothing beyond the record is said.
No WWE footage, logos or promotional photos: documents, Commons photos (fan / public-event / government), reconstructions.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from df_common import *

FID, TITLE, FILE_NO = "df-wwe", "IT WAS SCRIPTED", "06"
RAW = ROOT / "work/usdoc/raw"

NJ = "N.J. legislative history, L.1997 c.36"
NJF = "N.J. Legislative fiscal estimate, A2213, 1996"
K08 = "WWE Form 10-K for 2008 (SEC EDGAR)"
WAX = "U.S. House Oversight Committee, Waxman letter, Jan. 2, 2009"
SECO = "SEC Order, Release 34-102143, Jan. 10, 2025"
K21A = "WWE Form 10-K/A for 2021, Aug. 2022"
TKO24 = "TKO Group Form 10-K for 2024"
TKO25 = "TKO Group Form 10-K for 2025"
XBRL = "WWE Forms 10-K (SEC XBRL data)"
Mn1 = {"pre": "$", "unit": "M", "dec": 1}
CR = {"df_wwe_nj97": "New Jersey State Law Library · legislative history of L.1997, c.36",
      "df_wwe_secorder": "U.S. Securities and Exchange Commission · Release No. 34-102143",
      "df_wwe_waxman09": "U.S. House Committee on Oversight and Government Reform · Jan. 2, 2009"}

_docs = {}
def _find(name, page, phrase):
    import pymupdf
    if name not in _docs: _docs[name] = pymupdf.open(str(RAW / f"{name}.pdf"))
    p = _docs[name][page - 1]; W_, H_ = p.rect.width, p.rect.height
    rs = p.search_for(phrase)
    if not rs:
        print("  HL NOT FOUND:", name, page, phrase[:50]); return []
    lines = {}
    for r in rs: lines.setdefault(round(r.y0 / 6), []).append(r)
    return [[round(min(r.x0 for r in v) / W_, 3) - 0.004, round(min(r.y0 for r in v) / H_, 3) - 0.003,
             round(max(r.x1 for r in v) / W_, 3) + 0.004, round(max(r.y1 for r in v) / H_, 3) + 0.003] for _, v in sorted(lines.items())]

def _kb(rects, z, cx):
    cy = (sum((r[1] + r[3]) / 2 for r in rects) / len(rects)) if rects else 0.4
    cy = min(0.8, max(0.2, cy))
    return [[z[0], cx, round(cy - 0.012, 3)], [z[1], cx, round(cy + 0.01, 3)]] if rects else [[1.0, 0.5, 0.35], [1.15, 0.5, 0.42]]

def D(name, page, *phrases, z=(1.4, 1.65), at=0.12, d=0.5, cx=0.5, w=1, **k):
    """document page with highlighter sweeps on the exact phrases (found in the PDF text layer)"""
    rects = [r for ph in phrases for r in _find(name, page, ph)]
    n = max(1, len(rects)); step = d / n
    hl = [H(r, round(at + i * step, 3), round(max(0.12, step * 0.9), 3)) for i, r in enumerate(rects)]
    k.setdefault("credit", CR.get(name, ""))
    return PDF(name, page, _kb(rects, z, cx), hl=hl, w=w, **k)

def RV(name, page, phrase, ink=None, hl=None, peel=0.3, z=(1.45, 1.7), cx=0.5, w=1, **k):
    """REVEAL on a PDF page: a redaction bar over `phrase` peels away, then the highlighter sweeps it, then the ink stamp"""
    rects = _find(name, page, phrase)
    extra = [r for ph in (hl or []) for r in _find(name, page, ph)]
    red = [dict(r=r, peel=round(peel + i * 0.04, 3)) for i, r in enumerate(rects)]
    hls = [dict(r=r, at=round(peel + 0.1 + i * 0.06, 3), d=0.16) for i, r in enumerate(rects + extra)]
    if ink: k["ink"] = ink
    k.setdefault("credit", CR.get(name, ""))
    return REVEAL(w=w, img=f"{name}@{page}", red=red, hl=hls, kb=_kb(rects, z, cx), **k)

def RT(head, lines, red_line, ink=None, hl_lines=None, peel=0.3, w=1, **k):
    """REVEAL on a typed transcription page (filing excerpts): bar over one line peels, highlighter, stamp"""
    hl = [dict(line=i, at=round(peel + 0.1 + j * 0.1, 3), d=0.15) for j, i in enumerate([red_line] + (hl_lines or []))]
    if ink: k["ink"] = ink
    return REVEAL(w=w, head=head, lines=lines, red=[dict(line=red_line, peel=peel)], hl=hl,
                  kb=k.pop("kb", [[1.0, 0.5, 0.45], [1.14, 0.5, 0.5]]), **k)

# places [lon, lat]
TRE, ATC, NYC, STA, HAR = [-74.76, 40.22], [-74.42, 39.36], [-73.99, 40.75], [-73.54, 41.05], [-72.68, 41.76]
MTL, PON, FAY, WAS, LVS, LGT = [-73.57, 45.50], [-83.25, 42.65], [-84.45, 33.45], [-77.03, 38.9], [-115.17, 36.09], [-121.96, 37.24]
BRK, ASB = [-73.99, 40.70], [-74.01, 40.22]

SEQ = [
    # ================= COLD OPEN =================
    hold(3.6, S("tax on one night of wrestling, New Jersey, 1989", n=93000, pre="$", srcl="N.J. Legislative fiscal estimate (1996)", red=True), id="open", chapter="Cold open: Trenton, 1989"),
    vo("o01", "February, nineteen eighty-nine. Trenton, New Jersey. The biggest wrestling company in America sends its people to the State Senate, with a request that sounds like a confession.",
       P("df_wwe_statehouse", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.42]], loc="New Jersey State House · Trenton", grade="cool"),
       M([[-74.6, 40.1, 160], [-74.7, 40.2, 260]], geo="usa", pins=[dict(ll=TRE, name="Trenton", sub="State Senate", at=0.15, red=True), dict(ll=NYC, name="New York", at=0.35), dict(ll=ATC, name="Atlantic City", at=0.5, side="l")], sfx="whoosh")),
    vo("o02", "Its representatives told the senators, in effect, that professional wrestling was not a sport. The winners were decided in advance. It was entertainment. A performance, not a contest. For decades, nobody in the business had said that in public.",
       T(["\"ENTERTAINMENT\"", "NOT A CONTEST · AS REPORTED, FEB. 1989"], sfx="tick"),
       P("df_wwe_boardwalk", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.45]], loc="Boardwalk Hall · Atlantic City, New Jersey")),
    vo("o03", "Why would a company tell the government its own product was fake? Follow the money. In New Jersey, every wrestling ticket was taxed like a sporting event. Up to six percent.",
       TX("New Jersey athletic tax on wrestling tickets (pre-1997)", ["Ticket sales", "Tax rate", "Status"],
          [["First $25,000", "3%", "TAXED"], ["Next $50,000", "4%", "TAXED"], ["Next $125,000", "5%", "TAXED"], ["Above $200,000", "6%", "TAXED"]],
          NJF, widths=[1.4, 1, 1], at=0.6)),
    vo("o04", "That year, one televised wrestling show in New Jersey sold one point six million dollars in tickets. The state's cut was about ninety-three thousand.",
       COUNT(93000, "paid in New Jersey gross receipts tax on one 1989 televised wrestling event, on $1.6 million in ticket sales", NJF, fmt=USD, kicker="New Jersey · 1989", c="amber"),
       D("df_wwe_nj97", 11, "$1.6 million", "$93,000")),
    vo("o06", "In front of a government, the people who sold the illusion had said the quiet part out loud. So here is the real question. If wrestling is scripted, what in it is real? The money. The injuries. The lawsuits. And the paper trail.",
       T(["NOT A SPORT.", "A SHOW."], sfx="boom1_far"),
       P("df_wwe_ring", [[1.05, 0.5, 0.5], [1.22, 0.5, 0.45]], label=REP, grade="cool"), tail=0.8),
    hold(5.5, OPEN("WWE Admitted It: The Documents"), id="dfopen"),
    vo("o07", "This is the world's biggest wrestling company, told only through documents. State law. Congress. The courts. Federal regulators. Every number on screen is sourced.",
       P("df_wwe_hq", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="WWE headquarters · Stamford, Connecticut (2012)")),
    title_card(TITLE, "What the documents say about the world's biggest wrestling company"),

    # ================= CHAPTER 1 · THE WORK =================
    card("Chapter One", "The Work", id="ch1"),
    vo("c101", "Wrestlers have a word for the illusion. Kayfabe. It means you never admit that the show is a show. Not in the ring, not in the street, not to a reporter. Heroes and villains travelled separately. Injuries were sold as real. Friendships were hidden.",
       T(["KAYFABE", "never admit the show is a show"]),
       P("df_wwe_ach", [[1.04, 0.5, 0.45], [1.18, 0.5, 0.4]], label=REP)),
    vo("c102", "In the nineteen eighties, Vince McMahon took over his father's regional promotion, the World Wrestling Federation, and turned it into a national television brand. Cable, syndication and pay-per-view carried it into millions of homes. The bigger the audience, the more there was to protect.",
       P("df_wwe_mcm_sr", [[1.0, 0.5, 0.5], [1.15, 0.5, 0.45]], fit="print", grade="bw", loc="Vince McMahon Sr. and Vince McMahon"),
       P("df_wwe_mcm86", [[1.0, 0.5, 0.4], [1.14, 0.5, 0.35]], fit="print", loc="Vince McMahon · circa 1986")),
    vo("c103", "Kayfabe was guarded hard. In December nineteen eighty-four, a reporter for ABC, John Stossel, told a wrestler at Madison Square Garden that he thought wrestling was fake. The wrestler slapped him to the floor. Twice.",
       P("df_wwe_msg", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="Madison Square Garden · New York"),
       P("df_wwe_stossel", [[1.04, 0.5, 0.35], [1.16, 0.5, 0.3]], loc="John Stossel (2013)")),
    vo("c104", "Stossel sued. His settlement was reported at four hundred and twenty-five thousand dollars. The wrestler, David Schultz, was soon gone from the company.",
       S("Stossel's settlement, as reported by UPI (1987)", n=425000, pre="$", srcl="UPI, 1987 (reported; some accounts say $400,000)")),
    vo("c105", "In May nineteen eighty-seven, police in New Jersey stopped a car on the way to a show. Inside were two men who were supposed to hate each other. Hacksaw Jim Duggan, the flag-waving hero. And the Iron Sheik, the villain.",
       SPLIT("df_wwe_duggan", "Stopped together · May 26, 1987", [dict(l="On TV", vt="bitter enemies"), dict(l="In the car", vt="riding together"), dict(l="Where", vt="New Jersey, en route to a show"), dict(l="Hero", vt="\"Hacksaw\" Jim Duggan"), dict(l="Villain", vt="The Iron Sheik")],
             src2="Contemporary reports; wrestling histories"),
       P("df_wwe_sheik", [[1.0, 0.5, 0.4], [1.14, 0.5, 0.35]], fit="print", loc="The Iron Sheik · 1982")),
    vo("c106", "Both men were charged with drug offences, and both were taken off the company's shows. But in later interviews, wrestlers said the bigger sin was something else. The hero and the villain had been caught riding together. The illusion had been seen with its make-up off.",
       T(["ARRESTED TOGETHER", "THE HERO AND THE VILLAIN"])),
    vo("c107", "Even the crowd was part of the act. In March nineteen eighty-seven, WrestleMania Three at the Pontiac Silverdome was announced at ninety-three thousand, one hundred and seventy-three. An indoor record.",
       P("df_wwe_silverdome", [[1.04, 0.5, 0.5], [1.18, 0.48, 0.5]], loc="Pontiac Silverdome · Michigan"),
       M([[-84, 42.4, 90], [-83.4, 42.6, 160]], geo="usa", pins=[dict(ll=PON, name="Pontiac Silverdome", sub="Mar. 29, 1987", at=0.2, red=True)], sfx="whoosh")),
    vo("c108", "Later reporting, including by the wrestling journalist Dave Meltzer, put the real crowd closer to seventy-eight thousand five hundred. Still the biggest crowd of its time. But the company's website still lists the bigger figure.",
       CMP("WrestleMania III attendance", dict(l="Announced", v=93173, sub="WWE figure", c="amber"), dict(l="Reported", v=78500, sub="later reporting, via Meltzer", c="grey"),
           "WWE.com · Deadspin (2018), citing Dave Meltzer", verdict="≈ 14,700 FEWER", vc="red")),
    vo("c109", "So by the late nineteen eighties, the business ran on numbers that were part true, part performance. Which brings us back to Trenton.",
       P("df_wwe_statehouse2", [[1.08, 0.3, 0.5], [1.08, 0.6, 0.5]], loc="New Jersey State House · Trenton"), tail=0.6),
    vo("c110", "The nineteen eighty-nine deregulation bill passed the State Senate with a single vote against. Then it stalled. Wrestling stayed regulated, and taxed, in New Jersey.",
       TL([["Feb. 1989", "WWF testifies: entertainment"], ["1989", "Senate passes bill, 1 vote against"], ["1989–96", "bill dies · still taxed"]])),
    vo("c111", "And the company's big televised shows stopped coming. Seven years later, a fiscal report for New Jersey lawmakers noted it plainly. No televised wrestling events had been held in the state since nineteen eighty-nine. The big shows went to New York, Connecticut and Pennsylvania instead.",
       D("df_wwe_nj97", 12, "since 1989", "no televised", z=(1.5, 1.75)),
       COLS("New Jersey tax take from wrestling", [["1989 · one TV event", 93000, "amber"], ["1995 · 44 live events", 22324, "grey"], ["1995 at 6% sales tax", 35341, "grey"]],
            NJF, fmt=USD, sub="the 1989 figure is approximate")),
    vo("c112", "In nineteen ninety-six, the company came back to the statehouse with a new bill. This time it passed both houses. And it wrote a definition of professional wrestling into New Jersey law.",
       D("df_wwe_nj97", 1, "DATE OF APPROVAL", "A2213", z=(1.3, 1.5))),
    vo("c113", "An activity in which participants struggle hand-in-hand, primarily for the purpose of providing entertainment to spectators, rather than conducting a bona fide athletic contest.",
       RV("df_wwe_nj97", 3, "struggle hand-in-hand primarily for the purpose of providing", hl=["entertainment to spectators rather than conducting a bona fide athletic"],
          ink={"text": "SCRIPTED", "at": 0.7, "x": 0.66, "y": 0.24}, peel=0.2, w=1.5, tag="N.J. A2213 · §1(m) · 1997"), tail=1.0),
    vo("c114", "On March seventeenth, nineteen ninety-seven, Governor Christine Todd Whitman signed it into law. Her words. We are recognizing that professional wrestling is entertainment, not a sport.",
       P("df_wwe_whitman", [[1.0, 0.5, 0.35], [1.12, 0.5, 0.3]], fit="print", loc="Christine Todd Whitman · official portrait (EPA)"),
       RV("df_wwe_nj97", 15, "entertainment, not a sport", ink={"text": "NOT A SPORT", "at": 0.66, "x": 0.6, "y": 0.22}, peel=0.25)),
    vo("c115", "The hundred-thousand-dollar media tax on televised wrestling was gone. In the governor's press release, the company's president, Linda McMahon, said the W W F had been anxious to bring its programs back into New Jersey. Within months, two major broadcasts were booked for the state. The governor said the old tax had chased the shows away and raised no money at all.",
       SPLIT("df_wwe_linda", "New Jersey · L.1997, c.36", [dict(l="Media tax on TV wrestling", v=100000, fmt=USD), dict(l="After the law", vt="$0 · no longer applies"), dict(l="TV events in N.J. since 1989", vt="0"),
             dict(l="WWF TV events planned per year", vt="up to 3")], src2=NJ + " · Gov. news release, Mar. 17, 1997", credit="Linda McMahon · official portrait, U.S. Dept. of Education (2025)"),
       P("df_wwe_trumpplaza", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="Atlantic City, New Jersey")),
    vo("c116", "Meanwhile, the illusion was cracking from the inside. On May nineteenth, nineteen ninety-six, at Madison Square Garden, two wrestlers who were leaving for a rival company worked their last show.",
       P("df_wwe_nash", [[1.04, 0.5, 0.35], [1.16, 0.5, 0.3]], loc="Kevin Nash (later photo)")),
    vo("c117", "When the main event ended, four men who played enemies on television hugged in the middle of the ring, in front of the crowd. Fans call it the Curtain Call. Years later, the company published the four men's own account of that night. To fans, it was the moment the curtain slipped in public.",
       FLOW("May 19, 1996 · on TV vs. in real life", [
           dict(id="m", l="Shawn Michaels", sub="on TV: hero", x=0.5, y=0.05, at=0.0),
           dict(id="n", l="Kevin Nash", sub="on TV: his opponent", x=0.08, y=0.55, c="red", at=0.1),
           dict(id="h", l="Scott Hall", sub="on TV: villain", x=0.92, y=0.55, c="red", at=0.15),
           dict(id="t", l="Hunter Hearst Helmsley", sub="on TV: villain", x=0.5, y=1.0, c="red", at=0.2)],
           [dict(a="m", b="n", v=2, l="cage match", c="red", at=0.1, dots=False), dict(a="t", b="h", v=2, l="match", c="red", at=0.2, dots=False),
            dict(a="n", b="h", v=4, l="real friends", at=0.5), dict(a="m", b="t", v=4, l="real friends", at=0.6)], "WWE.com, \"The Curtain Call\" roundtable", w=1.5)),
    vo("c118", "Kayfabe was bending. But the biggest break was still to come. Eighteen months later, in Montreal, the company would change the ending of a championship match without telling one of the two men in it.",
       P("df_wwe_molson", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.45]], loc="Molson Centre (now Bell Centre) · Montreal"), tail=1.2),

    # ================= CHAPTER 2 · THE SCRIPT =================
    card("Chapter Two", "The Script", id="ch2"),
    vo("c201", "To understand Montreal, you have to know how a wrestling show is made. And for that, the best witness is the company itself.",
       P("df_wwe_hq07", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="WWE headquarters · Stamford (2007)")),
    vo("c202", "Public companies must describe their business to federal regulators. In its annual report for two thousand eight, WWE wrote: Headed by our Chairman, Vincent K. McMahon, our creative team develops compelling characters, and weaves them into dynamic storylines.",
       RT(["WORLD WRESTLING ENTERTAINMENT, INC. · FORM 10-K", "fiscal year 2008 · filed March 2, 2009 · transcribed excerpt"],
          ["Creative Development and Production", "Headed by our Chairman, Vincent K. McMahon, our creative team develops compelling characters and weaves them into dynamic storylines that combine physical and emotional elements.",
           "Storylines are usually played out in the wrestling ring and unfold on our weekly television shows..."],
          1, ink={"text": "WRITTEN", "at": 0.68, "x": 0.66, "y": 0.18}, tag="SEC FILING · 10-K · FY2008")),
    vo("c203", "The same report said Mr. McMahon leads the creative team that develops the storylines and the characters. And it added one more line. Mr. McMahon is also an important member of our cast of performers.",
       Q("Mr. McMahon is also an important member of our cast of performers.", "WWE Form 10-K for 2008 · risk factors · SEC filing")),
    vo("c204", "Cast. Performers. Storylines. The language of television, filed with the Securities and Exchange Commission.",
       T(["CAST", "PERFORMERS", "STORYLINES"]), tail=0.6),
    vo("c205", "The same filing counted about a hundred and fifty wrestlers under exclusive contract. Not employees. Independent contractors, paid on the revenue they help bring in. That year the company ran two hundred and forty-two shows in North America, and seventy-seven more overseas. It listed five hundred and sixty-four employees. The wrestlers were not among them.",
       SPLIT("df_wwe_hq", "WWE · annual report for 2008", [dict(l="Wrestlers under contract", vt="≈150"), dict(l="Their status", vt="independent contractors"), dict(l="Live events, North America", v=242),
             dict(l="Average ticket", v=40.98, fmt={"pre": "$", "dec": 2}), dict(l="Net revenues", v=526.5e6, fmt=Mn)], src2=K08),
       P("df_wwe_mcm08", [[1.0, 0.5, 0.35], [1.14, 0.5, 0.3]], loc="Vince McMahon · December 2008 (U.S. Army photo)")),
    vo("c206", "So who decides what happens in a match? The company's filings and memos name the roles. This is a reconstruction of how they fit together.",
       FLOW("Who decides what · RECONSTRUCTION", [
           dict(id="c", l="Chairman", sub="leads creative (10-K)", x=0.0, y=0.5, c="amber", at=0.0),
           dict(id="w", l="Creative team", sub="characters · storylines", x=0.27, y=0.18, at=0.12),
           dict(id="a", l="Producers / \"agents\"", sub="lay out the match", x=0.52, y=0.72, at=0.25),
           dict(id="t", l="Talent", sub="independent contractors", x=0.78, y=0.22, at=0.38),
           dict(id="r", l="Referee", sub="in the ring", x=0.78, y=0.85, c="grey", at=0.45),
           dict(id="tv", l="Broadcast", sub="the audience", x=1.0, y=0.5, c="red", at=0.6)],
           [dict(a="c", b="w", v=4, l="the story", at=0.05), dict(a="w", b="a", v=3, l="the finish", at=0.18), dict(a="a", b="t", v=3, at=0.3),
            dict(a="a", b="r", v=2, c="grey", at=0.36), dict(a="t", b="tv", v=4, at=0.5), dict(a="r", b="tv", v=1, c="grey", at=0.55)],
           K08 + " · 1996 memo to talent, agents, referees, ring crew", w=1.6, sub="roles named in company documents · not an actual WWE script")),
    vo("c207", "Those roles are in the company's own paper. A nineteen ninety-six memo from McMahon was addressed to all talent, agents, referees and ring crew. Every person in the building with a part to play.",
       D("df_wwe_waxman09", 2, "All Talent, Agents, Referees and Ring Crew", z=(1.8, 2.05))),
    vo("c208", "On a television night, the plan becomes a rundown. Every segment, every finish, timed to the minute. This one is a reconstruction, made only to show the format.",
       TX("Weekly show rundown · RECONSTRUCTION (format only)", ["Time", "Segment", "Finish", "Status"],
          [["8:00", "Opening promo", "sets up main event", "WRITTEN"], ["8:12", "Match 1", "A def. B · pinfall", "DECIDED"], ["8:31", "Backstage", "attack on C", "WRITTEN"],
           ["8:45", "Match 2", "no contest · run-in", "DECIDED"], ["9:20", "Main event", "champion retains", "DECIDED"], ["9:58", "Close", "cliffhanger", "WRITTEN"]],
          "Format reconstructed from public descriptions · not a real WWE document", widths=[0.6, 1.2, 1.6, 0.9], at=0.65, w=1.4)),
    vo("c209", "The one party not in on it is the audience. Their reactions are real, and the company measures them. Its two thousand eight report said live events give it a real-time assessment of the popularity of its storylines and characters.",
       Q("...these events provide us with a real-time assessment of the popularity of our storylines and characters.", "WWE Form 10-K for 2008 · SEC filing")),
    vo("c210", "Now, Montreal. November ninth, nineteen ninety-seven. Survivor Series, at the Molson Centre. The champion was Bret Hart, a Canadian, wrestling in Canada.",
       M([[-80, 44, 40], [-73.6, 45.5, 300]], pins=[dict(ll=MTL, name="Montreal", sub="Molson Centre · Nov. 9, 1997", at=0.4, red=True), dict(ll=STA, name="Stamford", sub="WWF", at=0.2, side="l")], sfx="whoosh"),
       P("df_wwe_hart88", [[1.0, 0.5, 0.45], [1.14, 0.5, 0.4]], fit="print", loc="Bret Hart · circa 1988")),
    vo("c211", "Hart had agreed to leave for the rival company, World Championship Wrestling. But he still held the W W F title. His opponent that night was Shawn Michaels.",
       SPLIT("df_wwe_hart15", "Survivor Series · Nov. 9, 1997", [dict(l="Venue", vt="Molson Centre, Montreal"), dict(l="Champion", vt="Bret Hart"), dict(l="Challenger", vt="Shawn Michaels"),
             dict(l="Hart's next employer", vt="WCW (rival)"), dict(l="Referee", vt="Earl Hebner")], src2="ESPN · contemporary reports")),
    vo("c212", "The accounts agree on the core. Near the end, Michaels locked Hart in Hart's own finishing hold. Hart did not give up. The referee, Earl Hebner, called for the bell anyway.",
       P("df_wwe_hbk97", [[1.0, 0.5, 0.35], [1.14, 0.5, 0.3]], fit="print", loc="Shawn Michaels · WWF show, Birmingham, 1997"),
       T(["HART DID NOT SUBMIT", "THE BELL RANG ANYWAY"], sfx="boom_hit")),
    vo("c213", "McMahon was at ringside. Hart had not been told. The title changed hands on a finish that only some of the people in that ring knew about.",
       FLOW("Montreal · the finish that changed", [
           dict(id="p", l="Finish Hart agreed to", sub="not this one", x=0.0, y=0.15, c="grey", at=0.0),
           dict(id="o", l="Decision at ringside", sub="Hart not told", x=0.0, y=0.85, c="red", at=0.15),
           dict(id="r", l="Referee", sub="calls for the bell", x=0.45, y=0.6, at=0.3),
           dict(id="x", l="Title changes hands", sub="Michaels declared winner", x=0.95, y=0.5, c="amber", at=0.5)],
           [dict(a="p", b="r", v=1, c="grey", at=0.1, dots=False, l="replaced"), dict(a="o", b="r", v=4, c="red", at=0.25), dict(a="r", b="x", v=4, at=0.45)],
           "ESPN · contemporary reports", w=1.3)),
    vo("c214", "A scripted show, with a real double-cross inside it. Hart's exit was real too. Within weeks he was working for the rival company. For years afterwards, the people involved told different stories about who knew what, and when. Even inside a scripted business, the truth depended on who you asked.",
       P("df_wwe_bell", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], loc="Montreal · the arena today (Bell Centre)"),
       P("df_wwe_hbk04", [[1.0, 0.5, 0.35], [1.14, 0.5, 0.3]], loc="Shawn Michaels · 2004"), tail=0.6),
    vo("c215", "The company learned something that night. Real anger drew attention. Soon the owner himself was a character on television, the villain Mister McMahon. By then, though, the real man had already been on trial in a federal courtroom.",
       P("df_wwe_mcm_mid", [[1.0, 0.5, 0.35], [1.14, 0.5, 0.3]], loc="Vince McMahon · mid-2000s"), tail=1.2),

    # ================= CHAPTER 3 · THE BODY =================
    card("Chapter Three", "The Body", id="ch3"),
    vo("c301", "November nineteen ninety-three. Federal prosecutors in New York indicted Vince McMahon. The case was about steroids, and how wrestlers got them.",
       P("df_wwe_brooklyn", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.42]], loc="U.S. courthouse · Eastern District of New York")),
    vo("c302", "It began with a doctor in Pennsylvania, George Zahorian. In nineteen ninety-one he was convicted of illegally supplying steroids, and sentenced to three years. He cooperated with prosecutors.",
       TL([["1991", "Dr. Zahorian convicted · 3 years"], ["Nov. 1993", "McMahon indicted"], ["July 1994", "trial"]])),
    vo("c303", "Six counts were filed. Three were dropped before trial. The judge threw out the distribution counts, ruling prosecutors had not shown they happened in his district. In the end, one conspiracy count went to the jury.",
       DOTS("U.S. v. McMahon · counts", 6, 1, "count reached the jury: conspiracy. Three dropped before trial; distribution counts dismissed for venue.", "Court record as reported by The New York Times, 1994", big="1 of 6", cols=6, cell=110, c="amber")),
    vo("c304", "The star witness was Hulk Hogan, the face of the company, testifying under immunity. He told the court he had used steroids. He also said McMahon never told him to take them.",
       SPLIT("df_wwe_hogan85", "U.S. v. McMahon · 1994", [dict(l="Indicted", vt="November 1993"), dict(l="Key witness", vt="Hulk Hogan, under immunity"), dict(l="Jury deliberation", vt="≈16 hours"),
             dict(l="Verdict", vt="NOT GUILTY", c="amber")], src2="New York Times, July 1994 (trial coverage)")),
    vo("c305", "On July twenty-second, nineteen ninety-four, after about sixteen hours of deliberation, the jury found McMahon not guilty. He walked out of the courthouse a free man, and went back to running the company.",
       T(["JULY 22, 1994", "NOT GUILTY"], sfx="boom1_far"), tail=0.8),
    vo("c306", "Two years later, the company stopped drug-testing its wrestlers. A McMahon memo, dated October twenty-fifth, nineteen ninety-six, gave the reason. Congress later quoted it.",
       D("df_wwe_waxman09", 2, "is so slight that group testing is no longer cost effective or necessary", z=(1.5, 1.75))),
    vo("c307", "The incidence of illegal and performance enhancing drugs, it said, is so slight that group testing is no longer cost effective or necessary.",
       Q("...the incidence of illegal and performance enhancing drugs is so slight that group testing is no longer cost effective or necessary.", "Vince McMahon memo, Oct. 25, 1996 · as quoted by the House Oversight Committee, 2009"), tail=0.8),
    vo("c308", "Testing came back in March two thousand six, after press reports linked the death of a popular wrestler, Eddie Guerrero, to steroids. The first round was announced in advance. No penalties.",
       P("df_wwe_guerrero", [[1.0, 0.5, 0.35], [1.14, 0.5, 0.3]], loc="Eddie Guerrero · 2004"),
       TL([["Oct. 1996", "testing ends"], ["Nov. 2005", "Guerrero dies"], ["Mar. 2006", "testing returns · warned in advance"]])),
    vo("c309", "We know the results because Congress demanded them. Of a hundred and eighty-six wrestlers tested, seventy-five came back positive for steroids or other drugs. Forty percent. After being warned.",
       DOTS("WWE baseline drug tests · first year, from March 2006", 186, 75, "of 186 wrestlers tested positive for steroids or other drugs, after advance warning", WAX, big="75", cols=31, cell=26),
       RV("df_wwe_waxman09", 3, "75 of the", hl=["40%"], ink={"text": "40%", "at": 0.66, "x": 0.7, "y": 0.12}, peel=0.25)),
    vo("c310", "Penalties came in after that. But six months later, the policy was relaxed, so that suspended wrestlers could still appear on selected televised events and pay-per-views. Over the next two years, testing caught thirty-four more positive results for steroids, and twenty-three for other drugs, including cocaine.",
       BARS("WWE drug tests · positive results, 2006–2008", [dict(l="Baseline tests (warned)", v=75, c="red", note="from March 2006"), dict(l="Steroids", v=34, c="amber", note="Mar. 2006 – Mar. 2008"),
            dict(l="Other drugs", v=23, c="grey", note="incl. cocaine, ecstasy, methadone")], WAX),
       T(["AUG. 21, 2006", "SUSPENDED WRESTLERS MAY STILL WORK", "SELECTED TV EVENTS AND PAY-PER-VIEWS"], left=True)),
    vo("c310b", "In December two thousand seven, committee staff interviewed McMahon himself. He had admitted years earlier to using steroids in the past. Asked whether steroids carried long-term health risks, he said, I'm not a doctor. I don't know.",
       D("df_wwe_waxman09", 5, "I'm not a doctor", "long-term effects", z=(1.5, 1.75))),
    vo("c311", "One of the wrestlers in that program was Chris Benoit. According to company officials, he was tested four times. He failed three. He received no suspensions, and no other penalties.",
       P("df_wwe_benoit99", [[1.0, 0.5, 0.35], [1.12, 0.5, 0.3]], loc="Chris Benoit · 1999"),
       DOTS("Chris Benoit · steroid tests before June 2007", 4, 3, "positive. No suspensions or other penalties, per WWE officials.", WAX, big="3 of 4", cols=4, cell=130)),
    vo("c312", "In June two thousand seven, at home in Georgia, Benoit killed his wife and their young son, and then himself.",
       M([[-84.4, 33.6, 200], [-84.45, 33.45, 420]], geo="usa", pins=[dict(ll=FAY, name="Fayette County, Georgia", sub="June 2007", at=0.3, red=True)], sfx="whoosh"), tail=1.2),
    vo("c313", "Georgia's chief medical examiner reported testosterone in his body at about ten times normal. He also said no one could say whether that played any role. The district attorney said everything still pointed to a murder-suicide.",
       P("df_wwe_fayette", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="Fayette County, Georgia"),
       Q("Everything still leads us to believe it was a murder-suicide.", "Scott Ballard, Fayette County district attorney · AP, July 17, 2007")),
    vo("c314", "Congress opened an investigation. The chairman of the House oversight committee, Henry Waxman, later wrote that steroid use was pervasive in professional wrestling. A show, he noted, watched regularly by more than three million children and teens. His letter went to the White House drug policy office, with a request to look at the whole industry's testing.",
       P("df_wwe_waxman", [[1.0, 0.5, 0.35], [1.12, 0.5, 0.3]], loc="Rep. Henry Waxman · official portrait"),
       D("df_wwe_waxman09", 1, "pervasive", "3 million children", z=(1.5, 1.7))),
    vo("c315", "The committee found something else. In pre-contract tests in two thousand seven and two thousand eight, five wrestlers tested positive for steroids. The company hired four of them.",
       DOTS("Pre-contract steroid tests, 2007–2008", 5, 4, "of 5 wrestlers who tested positive were hired anyway", WAX, big="4 of 5", cols=5, cell=120)),
    vo("c316", "Then came the brain injuries. About fifty former wrestlers sued WWE in federal court in Connecticut, alleging the company hid the long-term risks of blows to the head.",
       P("df_wwe_hartford", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.45]], loc="Federal building · Hartford, Connecticut")),
    vo("c317", "A federal judge dismissed the claims in twenty eighteen, and sanctioned the wrestlers' lawyer. The appeals court agreed in twenty twenty: the claims were filed too late. In twenty twenty-one, the Supreme Court declined to hear it.",
       TX("Concussion lawsuits against WWE", ["Court", "Date", "Ruling", "Result"],
          [["U.S. District Court, Conn.", "2018", "claims dismissed", "DISMISSED"], ["2nd Circuit Court of Appeals", "Sept. 9, 2020", "time-barred", "AFFIRMED"],
           ["U.S. Supreme Court", "Apr. 26, 2021", "review declined", "REJECTED"]], "Haynes v. WWE (2d Cir. 2020) · AP", widths=[1.6, 1, 1.1, 0.9], at=0.6)),
    vo("c318", "Not one of those cases reached a jury. WWE's lawyer told reporters the company had been completely vindicated.",
       Q("We were completely vindicated.", "Jerry McDevitt, WWE attorney · AP, April 2021"), tail=0.6),
    vo("c319", "In the ring, the falls are choreographed. The bodies that take them are not. And the man who had written himself into the cast was about to become the story.",
       P("df_wwe_mcm16", [[1.0, 0.5, 0.3], [1.14, 0.5, 0.26]], loc="Vince McMahon · 2016"), tail=1.4),

    # ================= CHAPTER 4 · OFF THE BOOKS =================
    card("Chapter Four", "Off the Books", id="ch4"),
    vo("c401", "June seventeenth, twenty twenty-two. WWE's board announces a special committee of independent directors, to investigate alleged misconduct by its chairman and chief executive, Vince McMahon.",
       P("df_wwe_stamford", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="Stamford, Connecticut")),
    vo("c402", "Five weeks later, on July twenty-second, McMahon resigned from every position he held. He kept control of the company. According to the SEC, he held about eighty percent of its voting stock.",
       DOTS("Who controlled WWE's votes · July 2022", 100, 80, "of WWE's voting stock held by Vince McMahon, per the SEC", SECO, big="≈80%", cols=20, cell=36, c="amber")),
    vo("c403", "Three days after that, the company disclosed what the investigation found. Payments McMahon had agreed to make, from two thousand six to twenty twenty-two, totaling fourteen point six million dollars, had never been recorded as company expenses.",
       RT(["WORLD WRESTLING ENTERTAINMENT, INC. · FORM 10-K/A", "amended annual report for 2021 · filed Aug. 16, 2022 · transcribed excerpt"],
          ["On July 25, 2022, the Company announced that it had determined that certain payments that Mr. McMahon agreed to make during the period from 2006 through 2022",
           "(including amounts paid and payable in the future totaling $14.6 million)",
           "were not appropriately recorded as expenses in the Company's Consolidated Financial Statements."],
          1, ink={"text": "UNRECORDED", "at": 0.68, "x": 0.62, "y": 0.6}, hl_lines=[2], tag="SEC FILING · 10-K/A · 2022")),
    vo("c404", "Then two more turned up, from two thousand seven and two thousand nine. Another five million. In total, nineteen point six million dollars. McMahon paid all of it personally. But under the accounting rules, a payment made for a company's benefit belongs in the company's books, whoever writes the cheque. These weren't there.",
       COUNT(19.6e6, "in payments McMahon agreed to make that WWE had not recorded as expenses (2006–2022)", K21A, fmt=Mn1, kicker="Unrecorded expenses", c="red"),
       P("df_wwe_mcm_hof", [[1.0, 0.5, 0.35], [1.14, 0.5, 0.3]], grade="cool", loc="Vince McMahon")),
    vo("c405", "WWE revised its earlier financial statements in an amended annual report that August. And the story did not stop there.",
       LINE("WWE net income · annual reports", [dict(name="Net income", pts=[[2016, 33.8e6], [2017, 32.6e6], [2018, 99.6e6], [2019, 77.1e6], [2020, 131.8e6], [2021, 177.4e6], [2022, 195.6e6]], c="amber")],
            XBRL, fmt=Mn, marks=[dict(x=2018, text="overstated ≈8% (SEC)", c="red", left=True), dict(x=2021, text="≈1.7%", c="red", left=True, dy=40)], sub="the SEC later found 2018 and 2021 overstated")),
    vo("c406", "In January twenty twenty-three, McMahon came back, as executive chairman. That September, WWE merged with the owner of the UFC to form a new public company, TKO Group. McMahon became executive chairman of the combined company, which now owned the two biggest names in combat entertainment.",
       TL([["July 2022", "resigns"], ["Jan. 2023", "returns as executive chairman"], ["Sept. 2023", "WWE + UFC = TKO"]]),
       P("df_wwe_hq07", [[1.15, 0.5, 0.45], [1.3, 0.5, 0.4]], grade="cool", loc="WWE headquarters · Stamford")),
    vo("c407", "In July twenty twenty-three, according to TKO's annual report, federal agents executed a search warrant and served a grand jury subpoena on McMahon. He has not been charged with any crime in connection with these matters.",
       RT(["TKO GROUP HOLDINGS, INC. · FORM 10-K", "annual report for 2024 · risk factors · transcribed excerpt"],
          ["On July 17, 2023, federal law enforcement agents executed a search warrant and served a federal grand jury subpoena on Mr. McMahon."],
          0, ink={"text": "JULY 17, 2023", "at": 0.66, "x": 0.6, "y": 0.6, "c": "amber", "size": 56}, tag="SEC FILING · TKO 10-K · 2024"),
       T(["NO CRIMINAL CHARGES FILED"], sfx="tick")),
    vo("c408", "On January twenty-fifth, twenty twenty-four, a former WWE employee, Janel Grant, sued WWE, McMahon and another former executive in federal court in Connecticut. She alleges sexual assault and trafficking. McMahon denies the allegations.",
       RT(["TKO GROUP HOLDINGS, INC. · FORM 10-K", "the company's description of the lawsuit · transcribed excerpt"],
          ["On January 25, 2024, a former WWE employee filed a lawsuit against WWE, Mr. McMahon and another former WWE executive in the United States District Court for the District of Connecticut",
           "alleging, among other things, that she was sexually assaulted by Mr. McMahon and asserting claims under the Trafficking Victims Protection Act."],
          1, peel=0.35, tag="ALLEGATIONS · DENIED BY McMAHON")),
    vo("c409", "The next day, he resigned from TKO. As of the company's latest annual report, the case had not gone to trial, and WWE had asked the court to send it to private arbitration.",
       T(["JAN. 25, 2024 · LAWSUIT FILED", "JAN. 26, 2024 · RESIGNS FROM TKO", "ALLEGATIONS DENIED · NO TRIAL"], left=True)),
    vo("c410", "The company's filings show more claims came in after the first disclosure, and were settled. Eleven point one million dollars more before TKO was formed. Three point five million after. Again, paid by McMahon.",
       BARS("Payments recorded as WWE expenses, paid by McMahon", [dict(l="2006–2022 agreements", v=14.6e6, c="red"), dict(l="2007 and 2009 payments", v=5.0e6, c="red"),
            dict(l="Later claims, before TKO", v=11.1e6, c="amber"), dict(l="Later claims, 2023 after TKO", v=3.5e6, c="amber")], K21A + " · " + TKO24, fmt=Mn1, note="TOTAL ≈ $34.2 MILLION")),
    vo("c411", "Then, in January twenty twenty-five, the Securities and Exchange Commission published an order. It describes two of those agreements in detail.",
       M([[-76, 39.5, 120], [-77.03, 38.9, 900]], geo="usa", pins=[dict(ll=WAS, name="Washington, D.C.", sub="SEC · Jan. 10, 2025", at=0.4, red=True)], sfx="whoosh"),
       D("df_wwe_secorder", 1, "Release No. 102143 / January 10, 2025", "Vincent Kennedy", z=(1.25, 1.45))),
    vo("c412", "In two thousand nineteen, McMahon agreed to pay a former independent contractor seven and a half million dollars over five years. In twenty twenty-two, he agreed to pay a former employee three million. He signed both himself, and he signed both on behalf of WWE.",
       D("df_wwe_secorder", 3, "$7.5 million over five years", z=(1.6, 1.85)),
       TX("The two agreements described by the SEC", ["Agreement", "Signed", "Amount", "Told the board?"],
          [["Individual A", "Feb. 13, 2019", "$7.5M over 5 years", "NOT DISCLOSED"], ["Individual B", "2022", "$3M over 5 years", "NOT DISCLOSED"]],
          SECO, widths=[1, 1, 1.4, 1.2], at=0.55)),
    vo("c413", "But he did not tell the board. Or the legal department. Or the accountants. Or the auditor.",
       FLOW("Who was told · per the SEC order", [
           dict(id="m", l="McMahon", sub="signed for himself and WWE", x=0.0, y=0.5, c="amber", at=0.0),
           dict(id="b", l="Board of directors", x=0.85, y=0.0, c="grey", at=0.15),
           dict(id="l", l="Legal department", x=0.85, y=0.35, c="grey", at=0.25),
           dict(id="a", l="Accountants", x=0.85, y=0.68, c="grey", at=0.35),
           dict(id="u", l="Outside auditor", x=0.85, y=1.0, c="grey", at=0.45)],
           [dict(a="m", b="b", v=1, l="not told", c="red", at=0.15, dots=False), dict(a="m", b="l", v=1, l="not told", c="red", at=0.25, dots=False),
            dict(a="m", b="a", v=1, l="not told", c="red", at=0.35, dots=False), dict(a="m", b="u", v=1, l="not told", c="red", at=0.45, dots=False)], SECO)),
    vo("c414", "According to the SEC, that made WWE's profit for two thousand eighteen look about eight percent bigger than it really was. For the last quarter of that year, about twenty-two percent. For twenty twenty-one, about one point seven percent.",
       RV("df_wwe_secorder", 2, "overstated its 2018 net income by approximately 8%", ink={"text": "OVERSTATED", "at": 0.66, "x": 0.6, "y": 0.42}, peel=0.25),
       COLS("How much WWE's net income was overstated, per the SEC", [["2018", 8], ["Q4 2018", 22, "red"], ["2021", 1.7], ["Q4 2021", 4.9]], SECO, fmt={"post": "%", "dec": 1}, sub="approximate figures in the SEC order")),
    vo("c415", "McMahon settled. He agreed to a four hundred thousand dollar civil penalty, and to pay WWE back about one point three three million dollars. He did so without admitting or denying the findings. In comments reported by NBC News, he described it as a matter of minor accounting errors. The SEC's findings are about money, and about what the company was told.",
       RV("df_wwe_secorder", 1, "without admitting or denying the", ink={"text": "SETTLED", "at": 0.66, "x": 0.6, "y": 0.52}, peel=0.3),
       SQ("The SEC settlement, in scale", [dict(l="Civil penalty", v=0.4e6, c="red"), dict(l="Repaid to WWE (SOX 304)", v=1.331e6, c="red"), dict(l="The two agreements", v=10.5e6, c="amber")], SECO, fmt=Mn1)),
    vo("c416", "For decades, the company told its audience what to believe. The documents show its own board was sometimes told less. And the audience was more than a crowd. It was data. In twenty seventeen, part of that audience was left open on the internet.",
       P("df_wwe_servers", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], label=REP, grade="cool"), tail=1.2),

    # ================= CHAPTER 5 · THE AUDIENCE =================
    card("Chapter Five", "The Audience", id="ch5"),
    vo("c501", "July, twenty seventeen. A security researcher at a firm called Kromtech found a WWE database on an Amazon cloud server. It had no password. Anyone who found the address could read it.",
       P("df_wwe_servers2", [[1.04, 0.5, 0.5], [1.2, 0.45, 0.5]], label=REP, grade="cool")),
    vo("c502", "It held records on more than three million fans. Home addresses. Email addresses. Birth dates. Ethnicity. The age ranges of their children.",
       COUNT(3e6, "WWE fan records left in an unsecured cloud database (\"more than 3 million\")", "Kromtech via Forbes · CNBC, July 6, 2017", fmt={"unit": "M", "unitText": " million+", "dec": 0}, kicker="Exposed · July 2017", c="red"),
       TX("What was in the open database", ["Field", "Status"],
          [["Home address", "EXPOSED"], ["Email address", "EXPOSED"], ["Birth date", "EXPOSED"], ["Ethnicity", "EXPOSED"], ["Children's age ranges", "EXPOSED"], ["Credit cards, passwords", "NOT INCLUDED"]],
          "CNBC, July 6, 2017 · WWE statement", widths=[1.6, 1], at=0.6)),
    vo("c503", "A second open database held data on fans in Europe. WWE said no card numbers or passwords were in it, that it was investigating, and that the database had been secured.",
       Q("Although no credit card or password information was included, and therefore not at risk, WWE is investigating a vulnerability...", "WWE statement · CNBC, July 6, 2017")),
    vo("c504", "It was not the biggest leak that summer. A political data firm had exposed records on a hundred and ninety-eight million American voters. But it showed what a modern wrestling company really collects. Not just tickets. Names, homes, families. People.",
       SQ("Two cloud exposures, summer 2017", [dict(l="WWE fans", v=3e6, c="red", vt="3M+"), dict(l="U.S. voter records (Deep Root Analytics)", v=198e6, c="grey", vt="198M")], "SecurityWeek, July 2017")),
    vo("c505", "And that audience is worth more now than ever. In two thousand nine, WWE took in about four hundred and seventy-five million dollars. By twenty twenty-five, the wrestling business alone brought in one point seven billion. Most of that growth came from television rights. The crowd in the arena still matters. The real money is in the screen.",
       LINE("WWE revenue by year", [dict(name="WWE", pts=[[2009, 475.2e6], [2010, 477.7e6], [2011, 483.9e6], [2012, 484.0e6], [2013, 508.0e6], [2014, 542.6e6], [2015, 658.8e6], [2016, 729.2e6],
            [2017, 801.0e6], [2018, 930.2e6], [2019, 960.4e6], [2020, 974.2e6], [2021, 1095.2e6], [2022, 1291.5e6], [2024, 1398.1e6], [2025, 1709.4e6]], c="amber", area=True)],
            XBRL + " · " + TKO25, fmt=B, w=1.6, marks=[dict(x=2023, text="TKO formed · WWE segment from 2024", c="grey", left=True)], xticks=[2009, 2012, 2015, 2018, 2021, 2025]),
       P("df_wwe_control", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], label=REP)),
    vo("c506", "Profit grew even faster. About fifty million dollars in two thousand nine. Almost two hundred million in twenty twenty-two, its last full year as a stand-alone company.",
       COLS("WWE net income", [["2009", 50.3e6], ["2012", 31.4e6], ["2015", 24.1e6], ["2018", 99.6e6], ["2020", 131.8e6], ["2021", 177.4e6], ["2022", 195.6e6, "amber"]], XBRL, fmt=Mn)),
    vo("c507", "In January twenty twenty-four, Netflix agreed to stream Raw, the company's flagship weekly show. The deal was reported at more than five billion dollars over ten years.",
       SPLIT("df_wwe_netflix", "Netflix × WWE Raw · Jan. 2024", [dict(l="Reported value", vt="$5 billion+"), dict(l="Initial term", vt="10 years"), dict(l="Netflix options", vt="extend 10 yrs · opt out after 5"),
             dict(l="Start", vt="January 2025")], src2="ESPN / AP reports · " + TKO24, credit="Netflix headquarters, Los Gatos · Coolcaesar, CC BY-SA 3.0")),
    vo("c508", "Raw premiered there on January sixth, twenty twenty-five. Netflix said the first episode drew four point nine million views worldwide.",
       COUNT(4.9e6, "global views of Raw's first episode on Netflix, Jan. 6, 2025 (2.6 million U.S. households, per VideoAmp)", "Netflix, Jan. 9, 2025", fmt={"unit": "M"}, kicker="Netflix · first night"),
       M([[0, 25, 6], [-40, 35, 7]], pins=[dict(ll=LGT, name="Netflix", sub="Los Gatos", at=0.2), dict(ll=STA, name="WWE", sub="Stamford", at=0.35, red=True)], sfx="whoosh")),
    vo("c509", "Inside TKO, WWE is its own segment. In twenty twenty-five, media rights alone were worth about a billion dollars. Then live events, sponsors, and merchandise. Every one of those lines depends on the same thing. Millions of people caring about a story they know is written.",
       BARS("WWE segment revenue, 2025", [dict(l="Media rights & content", v=1000.6e6, c="amber"), dict(l="Live events & hospitality", v=412.8e6), dict(l="Partnerships & marketing", v=159.6e6),
            dict(l="Consumer products & other", v=136.4e6)], TKO25, fmt=Mn, note="TOTAL $1,709.4 MILLION"),
       P("df_wwe_msg2", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="Madison Square Garden · New York")),
    vo("c510", "In two thousand eight, the whole company took in five hundred and twenty-six million. In twenty twenty-five, the wrestling segment made more than three times that.",
       CMP("WWE revenue, then and now", dict(l="2008", v=526.5e6, sub="whole company (10-K)", c="grey"), dict(l="2025", v=1709.4e6, sub="WWE segment of TKO", c="amber"), K08 + " · " + TKO25, fmt={"pre": "$", "unit": "B", "dec": 2}, verdict="× 3.2")),
    vo("c511", "WrestleMania forty-one, in Las Vegas, drew more than a hundred and eighteen thousand people over two nights. That is the company's own count. After everything in this film, you can decide how much to trust it.",
       P("df_wwe_vegas", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.45]], loc="Las Vegas · WrestleMania 41, April 2025"),
       T(["118,000+", "ATTENDANCE · COMPANY FIGURE"])),
    vo("c512", "So why do millions keep watching something they know is written in advance? The documents can't answer that. Fans will tell you it was never about who wins. It's about the story, and the athletes who risk their bodies to tell it. The paper shows what sits underneath that story. Real injuries. Real drugs. Real money, and real secrets.",
       P("df_wwe_indie1", [[1.2, 0.5, 0.45], [1.4, 0.55, 0.42]], label=REP, grade="cool"),
       P("df_wwe_msg", [[1.15, 0.5, 0.5], [1.3, 0.5, 0.45]], grade="cool")),
    vo("c513", "New Jersey put it in law in nineteen ninety-seven. Entertainment, not a sport. The fans had known for years. What they did not know was everything that happened off the script.",
       RV("df_wwe_nj97", 3, "entertainment to spectators rather than conducting a bona fide athletic", ink={"text": "ENTERTAINMENT", "at": 0.6, "x": 0.6, "y": 0.27, "size": 60}, peel=0.2, z=(1.6, 1.9))),
    vo("c514", "In nineteen eighty-nine, the company told a room full of lawmakers that wrestling was just a show. It may have been the most honest thing it said for years. The hard part was never who won. It was everything nobody was supposed to see.",
       P("df_wwe_statehouse", [[1.0, 0.5, 0.5], [1.25, 0.5, 0.45]], grade="cool"), tail=2.5),
] + end_cards(TITLE, ["Documents: N.J. legislative history, L.1997 c.36 · WWE / TKO Forms 10-K, 10-K/A (SEC EDGAR)",
                      "U.S. House Oversight Committee letter (Jan. 2009) · SEC Order 34-102143 (Jan. 2025)",
                      "Haynes v. WWE (2d Cir. 2020) · Photos: Wikimedia Commons (CC BY / BY-SA / PD), U.S. gov't (PD)",
                      "No WWE footage or promotional images used · Music: Kevin MacLeod, CC BY 3.0",
                      "Sources for every figure are listed in the description"])

MUSIC = [
    dict(at="open", until="o03", src="mu_dark_fog", vol=0.45, fin=30),
    dict(at="o03", until="dfopen", src="mu_interloper", vol=0.26, fin=20),
    dict(at="dfopen", until="title", src="mu_long_note_three", vol=0.3, fin=10),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="c101", until="c109", src="mu_echoes_of_time", vol=0.24),
    dict(at="c109", until="ch2", src="mu_ossuary_air", vol=0.24),
    dict(at="c201", until="c210", src="mu_dark_walk", vol=0.24),
    dict(at="c210", until="ch3", src="mu_gathering_darkness", vol=0.25),
    dict(at="c301", until="c311", src="mu_phantom_from_space", vol=0.24),
    dict(at="c311", until="ch4", src="mu_drone_d", vol=0.3),
    dict(at="c401", until="c411", src="mu_long_note_two", vol=0.25),
    dict(at="c411", until="ch5", src="mu_darkest_child", vol=0.24),
    dict(at="c501", until="c510", src="mu_ossuary_turn", vol=0.24),
    dict(at="c510", until="c513", src="mu_interloper", vol=0.24),
    dict(at="c513", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="o06", src="subhum", vol=0.22), dict(at="c212", src="subhum", vol=0.24), dict(at="c312", src="subhum", vol=0.2), dict(at="c407", src="subhum", vol=0.22)]

if __name__ == "__main__":
    write(FID, TITLE, FILE_NO, SEQ, MUSIC, SFX, here=__file__)
    kinds = [s["k"] for b in SEQ for s in b.get("shots", [])]
    df = [k for k in kinds if k in ("bars", "cols", "line", "counter", "flow", "compare", "squares", "tx", "dots", "split")]
    from collections import Counter
    print("charts", len(df), dict(Counter(df)), "maps", kinds.count("map"), "reveals", kinds.count("reveal"))
