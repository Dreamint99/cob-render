"""THE DATA FILES · FILE 02 — THE $65 BILLION NUMBER. Bernie Madoff: the returns that were too smooth, the math one man
sent the SEC for eight years, the bank account where the money really went, and what the victims really lost.
  python src/usdoc/films/df-madoff.py && python scripts/df_make.py df-madoff --check
Facts and sources: df-madoff.facts.md · media licences: work/datafiles/meta/df-madoff.json
Victims are never named. Family members only as in official records (Peter Madoff: guilty plea 2012, 10 years).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from df_common import *

FID, TITLE, FILE_NO = "df-madoff", "THE $65 BILLION NUMBER", "02"
RAW = ROOT / "work/usdoc/raw"

OIG = "SEC Inspector General, Report OIG-509, Aug. 2009"
INFO = "U.S. v. Madoff, Criminal Information, Mar. 2009"
SECC = "SEC v. Madoff, complaint, Dec. 11, 2008"
CMPL = "U.S. v. Madoff, criminal complaint, Dec. 11, 2008"
DPA = "U.S. v. JPMorgan Chase Bank, Statement of Facts, Jan. 2014"
HFSC = "House Financial Services hearing, Feb. 4, 2009"
FS = "Fairfield Sentry return stream, court exhibit (Picard v. Merrill Lynch Int'l)"
SPX = "S&P 500 total returns · Damodaran, NYU Stern"
TRU = "SIPA Trustee Irving H. Picard, madofftrustee.com (Nov. 24, 2026)"
SIPC = "SIPC, Feb. 27, 2026"
MVF = "U.S. Dept. of Justice · Madoff Victim Fund, Dec. 2024"
SENT = "U.S. Attorney SDNY, June 29, 2009"
CR = {"df_madoff_oig": "SEC Office of Inspector General · Report OIG-509, Aug. 31, 2009",
      "df_madoff_m2005": "Markopolos submission, Nov. 2005 · SEC OIG Exhibit 268",
      "df_madoff_m2000": "Markopolos submission, May 2000 · SEC OIG Exhibit 134",
      "df_madoff_seccomp": "SEC v. Madoff · complaint, Dec. 11, 2008",
      "df_madoff_complaint": "U.S. v. Madoff · criminal complaint, Dec. 11, 2008",
      "df_madoff_arrestpr": "U.S. Attorney SDNY · Dec. 11, 2008",
      "df_madoff_info": "U.S. v. Madoff · Criminal Information, Mar. 10, 2009",
      "df_madoff_plea": "U.S. v. Madoff · plea transcript, Mar. 12, 2009",
      "df_madoff_pleapr": "U.S. Attorney SDNY · Mar. 12, 2009",
      "df_madoff_sentpr": "U.S. Attorney SDNY · June 29, 2009",
      "df_madoff_dpa": "U.S. v. JPMorgan Chase Bank · DPA and Statement of Facts, Jan. 2014",
      "df_madoff_hrg": "House Financial Services Committee · hearing, Feb. 4, 2009",
      "df_madoff_peterinfo": "U.S. v. Peter Madoff · Information, 2012"}

_docs = {}
def _find(name, page, phrase):
    import pymupdf
    if name not in _docs: _docs[name] = pymupdf.open(str(RAW / f"{name}.pdf"))
    p = _docs[name][page - 1]; W_, H_ = p.rect.width, p.rect.height
    rs = p.search_for(phrase)
    if not rs:
        print("  HL NOT FOUND:", name, page, phrase[:50]); return []
    lines = {}
    for r in rs: lines.setdefault(round(r.y0 / 4), []).append(r)
    return [[round(min(r.x0 for r in v) / W_, 3) - 0.004, round(min(r.y0 for r in v) / H_, 3) - 0.002,
             round(max(r.x1 for r in v) / W_, 3) + 0.004, round(max(r.y1 for r in v) / H_, 3) + 0.002] for _, v in sorted(lines.items())]

def _kb(rects, z, cx, cy):
    if cy is None: cy = (sum((r[1] + r[3]) / 2 for r in rects) / len(rects)) if rects else 0.4
    cy = min(0.8, max(0.2, cy))
    return [[z[0], cx, round(cy - 0.012, 3)], [z[1], cx, round(cy + 0.01, 3)]] if rects else [[1.0, 0.5, 0.35], [1.15, 0.5, 0.42]]

def D(name, page, *phrases, z=(1.4, 1.65), at=0.12, d=0.5, cx=0.5, cy=None, w=1, **k):
    """document page with highlighter sweeps on the exact phrases (found in the PDF text layer)"""
    rects = [r for ph in phrases for r in _find(name, page, ph)]
    n = max(1, len(rects)); step = d / n
    hl = [H(r, round(at + i * step, 3), round(max(0.12, step * 0.9), 3)) for i, r in enumerate(rects)]
    k.setdefault("credit", CR.get(name, ""))
    return PDF(name, page, _kb(rects, z, cx, cy), hl=hl, w=w, **k)

def DR(name, page, rects, z=(1.35, 1.6), at=0.12, d=0.5, cx=0.5, cy=None, w=1, **k):
    """scanned page (no text layer): highlighter on hand-measured rectangles"""
    n = max(1, len(rects)); step = d / n
    hl = [H(r, round(at + i * step, 3), round(max(0.12, step * 0.9), 3)) for i, r in enumerate(rects)]
    k.setdefault("credit", CR.get(name, ""))
    return PDF(name, page, _kb(rects, z, cx, cy), hl=hl, w=w, **k)

def PG(name, page, kb=None, w=1, **k):
    k.setdefault("credit", CR.get(name, ""))
    return PDF(name, page, kb or [[1.0, 0.5, 0.4], [1.14, 0.5, 0.33]], w=w, **k)

# ---------- data ----------
# Fairfield Sentry monthly net returns, Dec 1990 .. Jul 2007 (200 months) — FS exhibit
FS_M = [2.77, 3.01, 1.4, 0.52, 1.32, 1.82, 0.3, 1.98, 1, 0.73, 2.75, 0.01, 1.56, 0.42, 2.72, 0.94, 2.79, -0.27, 1.22, -0.09, 0.86, 0.33, 1.33, 1.36, 1.36, -0.09, 1.86, 1.79, -0.01, 1.65, 0.79, 0.02, 1.71, 0.28, 1.71, 0.19, 0.39, 2.11, -0.44, 1.45, 1.75, 0.44, 0.23, 1.71, 0.35, 0.75, 1.81, -0.64, 0.6, 0.85, 0.69, 0.78, 1.62, 1.65, 0.43, 1.02, -0.24, 1.63, 1.53, 0.44, 1.03, 1.42, 0.66, 1.16, 0.57, 1.34, 0.15, 1.86, 0.2, 1.16, 1.03, 1.51, 0.41, 2.38, 0.67, 0.8, 1.1, 0.57, 1.28, 0.68, 0.28, 2.32, 0.49, 1.49, 0.36, 0.85, 1.23, 1.68, 0.36, 1.69, 1.22, 0.76, 0.21, 0.98, 1.86, 0.78, 0.26, 1.99, 0.11, 2.22, 0.29, 1.45, 1.7, 0.36, 0.87, 0.66, 1.05, 1.54, 0.32, 2.14, 0.13, 1.77, 0.27, 1.3, 0.73, 0.58, 1.26, 0.18, 0.86, 0.62, 0.36, 2.14, 0.08, 1.07, 1.26, 0.26, 0.17, 0.38, 0.94, 0.66, 1.22, 1.14, 0.12, -0.04, 0.53, 0.39, 1.09, 2.05, 0.19, 3.29, -0.14, 0.06, 0.66, 0.1, 0, -0.35, -0.05, 1.85, 0.03, 0.9, 0.93, 1.37, 0.16, 0.86, 1.26, -0.14, 0.25, 0.88, 0.44, -0.01, 0.37, 0.59, 1.21, 0.02, 1.26, 0.46, 0.03, 0.79, 0.24, 0.51, 0.37, 0.85, 0.14, 0.63, 0.46, 0.13, 0.16, 0.89, 1.61, 0.75, 0.54, 0.7, 0.2, 1.31, 0.94, 0.7, 0.51, 1.06, 0.77, 0.68, 0.42, 0.86, 0.86, 0.29, -0.11, 1.64, 0.98, 0.81, 0.34, 0.17]
assert len(FS_M) == 200 and sum(1 for x in FS_M if x < 0) == 14
FS_YR = {}
for y in range(1991, 2007):
    g = 1.0
    for r in FS_M[1 + (y - 1991) * 12: 1 + (y - 1990) * 12]: g *= 1 + r / 100
    FS_YR[y] = round((g - 1) * 100, 1)
SP_YR = {1991: 30.23, 1992: 7.49, 1993: 9.97, 1994: 1.33, 1995: 37.20, 1996: 22.68, 1997: 33.10, 1998: 28.34, 1999: 20.89,
         2000: -9.03, 2001: -11.85, 2002: -21.97, 2003: 28.36, 2004: 10.74, 2005: 4.83, 2006: 15.61}
def growth(yr):
    out, g = [[1990, 100.0]], 100.0
    for y in range(1991, 2007): g *= 1 + yr[y] / 100; out.append([y, round(g, 1)])
    return out
G_FS, G_SP = growth(FS_YR), growth(SP_YR)

# places [lon, lat]
NYC, BOS, GRW, WAS = [-74.0, 40.71], [-71.06, 42.36], [-73.62, 41.03], [-77.01, 38.9]
LIP, CRT, WST = [-73.9717, 40.7579], [-74.0010, 40.7140], [-74.0090, 40.7060]
LON, BUT = [-0.147, 51.511], [-78.76, 36.13]

SEQ = [
    # ================= COLD OPEN =================
    hold(3.0, T(["NEW YORK · DECEMBER 10, 2008", "MADOFF'S MANHATTAN APARTMENT"]), id="open", chapter="Cold open"),
    vo("o01", "December the tenth, two thousand eight. In his apartment in Manhattan, a seventy-year-old investment manager tells two senior employees that his business is finished. On paper, his clients own sixty-four point eight billion dollars.",
       P("df_madoff_housearrest", [[1.04, 0.5, 0.5], [1.16, 0.48, 0.45]], grade="night", loc="Outside Madoff's apartment building · Manhattan, December 2008", w=0.8),
       COUNT(64.8e9, "on the November 2008 statements of about 4,800 Madoff client accounts", INFO, fmt=B, kicker="On paper · Dec. 1, 2008", c="amber", w=1.4)),
    vo("o02", "He has, he tells them, absolutely nothing. It is all just one big lie. Basically, a giant Ponzi scheme.",
       D("df_madoff_seccomp", 6, "nothing,", "one big lie", "giant Ponzi scheme", z=(1.5, 1.75))),
    vo("o03", "The next day, an FBI agent comes to his door, and says they are there to find out if there is an innocent explanation. Bernard Madoff answers him. There is no innocent explanation.",
       D("df_madoff_complaint", 4, "innocent explanation", z=(1.5, 1.75)),
       Q("There is no innocent explanation.", "Bernard L. Madoff to an FBI agent, Dec. 11, 2008 · criminal complaint"), tail=0.5),
    vo("o04", "When the government and his own bank later added it up, the real assets came to about three hundred million dollars. Against sixty-five billion on paper. Less than half of one percent.",
       CMP("Madoff Securities at the collapse, December 2008", dict(l="Client statements", v=64.8e9, c="grey"), dict(l="Real assets", v=0.3e9, c="red", sub="incl. ≈$234M cash at JPMorgan"), INFO + " · " + DPA, fmt=B, verdict="≈ 0.5%"),
       P("df_madoff_lipstick2", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.4]], grade="night", loc="The Lipstick Building · 885 Third Avenue, Manhattan")),
    vo("o05", "The returns were invented. The trades were invented. And for years, the numbers that should have given it away sat in plain view. In his clients' statements, and in the government's own files.",
       D("df_madoff_oig", 40, "more than ample information", z=(1.45, 1.7)),
       P("df_madoff_sechq", [[1.04, 0.5, 0.5], [1.15, 0.45, 0.45]], grade="cool", loc="U.S. Securities and Exchange Commission · Washington")),
    vo("o06", "So here is the question. How does a sixty-five billion dollar number that never existed survive for decades, in plain sight?",
       BLACK(), T(["$65 BILLION THAT NEVER EXISTED.", "HOW DID IT SURVIVE?"]), tail=1.0),
    hold(5.5, OPEN("The $65 Billion Number"), id="dfopen"),
    vo("o07", "This film follows the numbers. Court records. The bank's own admissions. The inspector general's report. And the trustee's accounts, which are still being added up today.",
       PG("df_madoff_oig", 1, w=0.9), DR("df_madoff_dpa", 23, [[0.235, 0.546, 0.96, 0.563], [0.235, 0.565, 0.96, 0.582]])),
    vo("o08", "They show a fraud that was not hidden in complexity. It was hidden in smoothness. In returns too steady to be real. And they show one man in Boston who did the math, and kept sending it to the government.",
       P("df_madoff_markopolos", [[1.04, 0.5, 0.45], [1.15, 0.5, 0.38]], grade="archive", lt=["Harry Markopolos", "Options analyst · Boston"]),
       T(["2000 · 2001 · 2005 · 2007 · 2008", "FIVE SUBMISSIONS TO THE SEC"])),
    title_card(TITLE, "Bernie Madoff and the math nobody checked"),

    # ================= CHAPTER ONE =================
    card("Chapter One", "Too Smooth", id="ch1"),
    vo("c101", "Bernard L. Madoff Investment Securities was founded in nineteen sixty. By the two thousands it was one of the best-known names on Wall Street. Madoff himself had been chairman of the board of the Nasdaq stock market.",
       SPLIT("df_madoff_lipstick1", "Bernard L. Madoff Investment Securities LLC", [dict(l="Founded", vt="1960 · New York"), dict(l="Founder's past role", vt="Chairman, NASDAQ board"),
             dict(l="Firm capital it advertised", vt="more than $700 million"), dict(l="Offices", vt="885 Third Avenue")], src2=SECC),
       P("df_madoff_nyse08", [[1.04, 0.5, 0.5], [1.15, 0.55, 0.45]], loc="Wall Street · New York")),
    vo("c102", "Its offices filled several floors of an oval tower in Midtown Manhattan, nicknamed the Lipstick Building. The firm had a real business, trading stocks for other brokers. And on a separate floor, it had something else.",
       M([[-73.985, 40.735, 2400], [-73.972, 40.757, 5200]], pins=[dict(ll=LIP, name="885 Third Avenue", sub="Madoff Securities", at=0.25, red=True), dict(ll=WST, name="Wall Street", at=0.1, side="l")], sfx="whoosh"),
       P("df_madoff_lipstick3", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.42]])),
    vo("c103", "The investment advisory business. It took money from individuals, from charities and pension funds, and from feeder funds, big funds that gathered investors' money and handed almost all of it to Madoff to manage.",
       P("df_madoff_lipstick_top", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.4]], grade="cool"),
       D("df_madoff_seccomp", 5, "separate floor", z=(1.45, 1.7))),
    vo("c104", "By late November two thousand eight, the advisory business had about four thousand eight hundred client accounts.",
       COUNT(4800, "client accounts at Madoff's investment advisory business, Nov. 30, 2008", INFO, kicker="Accounts", c="amber"),
       D("df_madoff_info", 7, "4,800", z=(1.5, 1.75))),
    vo("c105", "What did those clients get? Not spectacular returns. Steady ones. Roughly ten to twelve percent a year, year after year, whatever the market did.",
       P("df_madoff_nysefloor", [[1.04, 0.5, 0.5], [1.16, 0.45, 0.5]], grade="archive", label=REP)),
    vo("c106", "The clearest record comes from the largest feeder fund, Fairfield Sentry, run by the Fairfield Greenwich Group. Its monthly returns, filed years later as an exhibit in the trustee's lawsuits, run from December nineteen ninety to July two thousand seven.",
       M([[-73.9, 40.9, 60], [-73.7, 41.0, 140]], geo="usa", pins=[dict(ll=GRW, name="Greenwich, Conn.", sub="Fairfield Greenwich Group", at=0.3, red=True), dict(ll=NYC, name="New York", sub="Madoff Securities", at=0.15, side="l")],
         routes=[dict(pts=[GRW, NYC], at=0.45, d=0.4)], sfx="whoosh"),
       P("df_madoff_greenwich", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.45]], loc="Greenwich, Connecticut")),
    vo("c107", "Calendar year by calendar year, they look like this. Seventeen point six percent in nineteen ninety-one. Then thirteen point seven. Ten point eight. Ten point six. Twelve. Twelve. Thirteen. Twelve and a half. Thirteen. Not one losing year.",
       COLS("Fairfield Sentry · reported return by calendar year (%)", [[str(y), FS_YR[y], "amber"] for y in range(1991, 2007)], FS + " · annual figures compounded from monthly", fmt=PCT, w=1.6)),
    vo("c108", "Now put the stock market beside it. A hundred dollars in the S and P five hundred at the end of nineteen ninety, with dividends reinvested, grew to about five hundred and eighty-four dollars by the end of two thousand six. In Fairfield Sentry, to about five hundred and twenty-four.",
       LINE("Growth of $100 · end-1990 to end-2006", [dict(name="S&P 500 (total return)", pts=G_SP, c="grey"), dict(name="Fairfield Sentry (reported)", pts=G_FS, c="amber", area=True)],
            FS + " · " + SPX, fmt=USD, ymin=0, ymax=650, xticks=[1990, 1994, 1998, 2002, 2006], marks=[dict(x=2002, text="2000–2002 · market falls three years running", c="red", left=True)], w=1.6),
       P("df_madoff_nysefloor", [[1.15, 0.4, 0.5], [1.28, 0.6, 0.45]], grade="bw", label=REP)),
    vo("c109", "So Madoff did not beat the market. He did not need to. What was impossible was the shape of the line. The market lurches. Fairfield's line barely bends.",
       LINE("Annual return · S&P 500 vs. Fairfield Sentry (%)", [dict(name="S&P 500", pts=[[y, SP_YR[y]] for y in range(1991, 2007)], c="grey"), dict(name="Fairfield Sentry", pts=[[y, FS_YR[y]] for y in range(1991, 2007)], c="amber")],
            FS + " · " + SPX, fmt=PCT, ymin=-25, ymax=40, yticks=[-20, 0, 20, 40], xticks=[1991, 1996, 2001, 2006], w=1.5)),
    vo("c110", "From two thousand to two thousand two, the S and P five hundred lost nine percent, then nearly twelve, then twenty-two. Fairfield Sentry reported gains in all three years. Ten point seven. Nine point eight. Eight point four.",
       P("df_madoff_wallst", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="cool"),
       T(["2000 · 2001 · 2002", "MARKET  −9%  −12%  −22%", "FAIRFIELD  +10.7%  +9.8%  +8.4%"])),
    vo("c111", "Now count the months. Two hundred monthly returns. Only fourteen are negative. The worst, in November nineteen ninety-four, is minus zero point six four percent. That was the worst month in seventeen years.",
       DOTS("Fairfield Sentry · 200 reported months, Dec. 1990 – Jul. 2007", 200, 14, "months with a loss. The worst: −0.64%, November 1994.", FS, big="14", cols=20, cell=30, w=1.5)),
    vo("c112", "From September nineteen ninety-five to the end of two thousand one, Fairfield reported seventy-six months in a row without a loss.",
       T(["SEPT 1995 → DEC 2001", "76 MONTHS. NO LOSS."], sfx="boom1_far")),
    vo("c113", "Madoff said he did it with a strategy called split-strike conversion. Buy a basket of big stocks from the S and P one hundred. Buy put options to protect against a fall. Sell call options to help pay for them. And move in and out of the market, into Treasury bills, at the right moments.",
       FLOW("Split-strike conversion · as Madoff described it", [
           dict(id="i", l="Investors' money", x=0.0, y=0.5, at=0.0),
           dict(id="m", l="Madoff Securities", sub="advisory business", x=0.3, y=0.5, c="amber", at=0.1),
           dict(id="s", l="S&P 100 stocks", sub="a basket of 35–50", x=0.66, y=0.15, c="grey", at=0.3),
           dict(id="p", l="Index put options", sub="bought · the floor", x=0.66, y=0.5, c="grey", at=0.42),
           dict(id="c", l="Index call options", sub="sold · the ceiling", x=0.66, y=0.85, c="grey", at=0.52),
           dict(id="t", l="Treasury bills", sub="out of the market", x=1.0, y=0.5, c="grey", at=0.7)],
           [dict(a="i", b="m", v=6, at=0.05), dict(a="m", b="s", v=4, at=0.25), dict(a="m", b="p", v=2, at=0.38), dict(a="m", b="c", v=2, at=0.48), dict(a="s", b="t", v=3, l="timing", at=0.66)], OIG + " · " + SECC, w=1.7)),
    vo("c114", "On paper, a strategy like that limits losses. It also caps gains. What it cannot do is produce that line. A climb so steady it went straight through crashes and recessions.",
       P("df_madoff_cbotfloor", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.55]], label=REP, grade="archive")),
    vo("c115", "Madoff did not take the usual hedge fund fees. He said he earned his money from commissions on the trades, about four cents a share. The feeder funds charged the fees. Fairfield Sentry, Harry Markopolos later told Congress, was getting about two hundred and eighty million dollars a year.",
       D("df_madoff_hrg", 50, "$280 million a year", z=(1.5, 1.75)),
       P("df_madoff_greenwich", [[1.2, 0.35, 0.5], [1.32, 0.45, 0.48]], grade="cool")),
    vo("c116", "In January two thousand eight, Madoff's firm finally filed a form with the S E C describing its advisory business. It reported more than seventeen billion dollars under management. And twenty-three clients.",
       D("df_madoff_seccomp", 4, "23 clients", "$17 billion", z=(1.45, 1.7)),
       T(["FORM ADV · JANUARY 2008", "$17 BILLION · 23 CLIENTS"])),
    vo("c117", "Smooth returns. Hardly any losing months. Fees left for others to collect. To one options analyst in Boston, it took about five minutes to see the problem.",
       P("df_madoff_markopolos", [[1.06, 0.5, 0.42], [1.2, 0.5, 0.36]], grade="bw"), tail=0.6),

    # ================= CHAPTER TWO =================
    card("Chapter Two", "Five Minutes of Math", id="ch2"),
    vo("c201", "Harry Markopolos worked at Rampart Investment Management, a Boston firm that traded options. His employer asked him to work out how Madoff's split-strike strategy could produce those returns, so it could offer something similar.",
       SPLIT("df_madoff_markopolos", "Harry Markopolos", [dict(l="Firm", vt="Rampart Investment Mgmt. · Boston"), dict(l="Speciality", vt="Options and derivatives"), dict(l="Submissions to the SEC", v=5), dict(l="First one", vt="May 2000")], src2=HFSC + " · " + OIG),
       M([[-73.5, 41.3, 50], [-72.5, 41.6, 70]], geo="usa", pins=[dict(ll=BOS, name="Boston", sub="Rampart · SEC Boston office", at=0.2, red=True), dict(ll=NYC, name="New York", sub="Madoff", at=0.4, side="l")],
         routes=[dict(pts=[BOS, NYC], at=0.5, d=0.35)], sfx="whoosh")),
    vo("c202", "Years later, he told Congress how long it took. It took me five minutes, he said. But I did about four hours of modeling.",
       D("df_madoff_hrg", 19, "It took me 5 minutes", "about 4 hours of modeling", z=(1.5, 1.75))),
    vo("c203", "In May two thousand, he took an eight-page complaint to the S E C's regional office in Boston. His conclusion was blunt. The entire fund, he wrote, is nothing more than a Ponzi scheme.",
       PG("df_madoff_m2000", 1, [[1.0, 0.5, 0.35], [1.15, 0.5, 0.3]]),
       D("df_madoff_oig", 47, "nothing more than a Ponzi Scheme", z=(1.5, 1.75))),
    vo("c204", "His case was built on numbers. Madoff, he wrote, claimed to provide eighty percent of the market's return with only one third of the risk.",
       Q("Madoff claim[ed] to provide 80% of the market's return with only 1/3rd of the risk.", "Harry Markopolos · submission to the SEC, May 2000")),
    vo("c205", "And Madoff's returns barely moved with the market. A fund trading big S and P stocks should rise and fall with the index. Markopolos expected a correlation of around fifty percent. He measured six.",
       CMP("Correlation with the S&P 500", dict(l="Expected for that strategy", v=50, c="grey", sub="\"30 to 60 percent\""), dict(l="Madoff's returns", v=6, c="red"), OIG + " (Markopolos 2000 submission)", fmt=PCT, verdict="6% — \"OUTSIDE THE BOUNDS OF RATIONALITY\""),
       D("df_madoff_oig", 82, "six percent correlation", "50 percent similarity", z=(1.45, 1.7))),
    vo("c206", "He counted losing months too. Over the eighty-seven months he examined, Madoff reported only three down months. The market had twenty-six.",
       BARS("Down months over the same 87 months", [dict(l="S&P 500", v=26, c="grey"), dict(l="Madoff, as reported", v=3, c="red", hi=True)], OIG + " (Markopolos 2000 submission)", w=1.3),
       D("df_madoff_oig", 47, "only three down months", z=(1.5, 1.75))),
    vo("c207", "And when Madoff did lose, he barely lost. His worst month in that stretch, Markopolos wrote in two thousand one, was minus one point four four percent. The market's worst was minus fourteen point five eight.",
       P("df_madoff_nysefloor", [[1.2, 0.6, 0.4], [1.34, 0.55, 0.45]], grade="bw", label=REP),
       CMP("Worst single month", dict(l="The market", v=14.58, c="grey", vt="−14.58%"), dict(l="Madoff, as reported", v=1.44, c="red", vt="−1.44%"), OIG + " (Markopolos 2001 submission)", verdict="10× SMALLER")),
    vo("c208", "The Boston office sent his complaint to New York. New York decided not to investigate. In March two thousand one, the Inspector General later found, it made that decision one day after receiving it.",
       D("df_madoff_oig", 47, "one day after", z=(1.5, 1.75)),
       P("df_madoff_sechq", [[1.2, 0.5, 0.45], [1.32, 0.55, 0.4]], grade="cool")),
    vo("c209", "Markopolos kept going. In October two thousand five he gave the S E C a longer document, with a title nobody could miss.",
       PG("df_madoff_m2005", 1, [[1.25, 0.5, 0.22], [1.45, 0.5, 0.2]])),
    vo("c210", "The World's Largest Hedge Fund is a Fraud. It listed about thirty red flags, and two possible explanations. Madoff was trading ahead of his own brokerage customers, which Markopolos called unlikely. Or it was a Ponzi scheme. That, he wrote, was highly likely.",
       Q("The World's Largest Hedge Fund is a Fraud", "Title of Harry Markopolos's submission to the SEC · Oct. 25, 2005, resubmitted Nov. 4, 2005"),
       D("df_madoff_oig", 41, "Largest Hedge Fund is a Fraud", "highly likely", z=(1.45, 1.7))),
    vo("c211", "One red flag was plain arithmetic. To protect that much money, Madoff would need huge numbers of index put options. Even at three billion dollars, Markopolos had estimated in two thousand, Madoff would be at least one third of all the open interest in those options.",
       SQ("Index put options · open interest, 2000 estimate", [dict(l="Every other holder", v=2, c="grey", vt="≈ 2/3"), dict(l="Madoff alone, at only $3B", v=1, vt="≥ 1/3")], OIG + " (Markopolos 2000 submission)"),
       D("df_madoff_oig", 82, "1/3 of the open interest", z=(1.5, 1.75))),
    vo("c212", "By two thousand five, he wrote, Madoff would have to hold more than one hundred percent of all the index put options in existence on the exchange. More than the entire market.",
       D("df_madoff_oig", 259, "over 100% of the total OEX put option contract open interest", z=(1.45, 1.7)),
       T(["MORE THAN 100%", "OF THE WHOLE MARKET"], sfx="boom1_far")),
    vo("c213", "Madoff's answer, passed on by investors, was that he traded these options privately, over the counter, with big banks. Markopolos did the sum. That would mean twenty to fifty billion dollars in index put options every month, through only two firms.",
       FLOW("The over-the-counter explanation · as Markopolos tested it", [
           dict(id="m", l="Madoff", sub="\"$30 billion\" fund", x=0.0, y=0.5, c="amber", at=0.0),
           dict(id="o", l="Private option trades", sub="over the counter", x=0.45, y=0.5, at=0.2),
           dict(id="a", l="Dealer one", x=0.95, y=0.22, c="grey", at=0.4),
           dict(id="b", l="Dealer two", x=0.95, y=0.78, c="grey", at=0.45)],
           [dict(a="m", b="o", v=6, l="$20–50B a month", c="red", at=0.15, d=0.25), dict(a="o", b="a", v=3, at=0.38), dict(a="o", b="b", v=3, at=0.43)], OIG + " (Markopolos 2005 submission)", w=1.4),
       D("df_madoff_oig", 259, "only 2 firms", z=(1.5, 1.75))),
    vo("c214", "There was more. Madoff's statements showed him out of the market, entirely in cash, at the end of every year. And twelve percent average returns, with only seven losing months in fourteen and a half years, cannot possibly be achieved, Markopolos wrote, with that strategy.",
       D("df_madoff_oig", 258, "100% cash for every December", "only 7", z=(1.4, 1.6))),
    vo("c215", "It was all in the S E C's hands by November two thousand five. Two months later, the S E C finally opened an investigation. What it chose to look at is the next part of the story.",
       PG("df_madoff_m2005", 6, [[1.2, 0.5, 0.25], [1.35, 0.5, 0.3]]), tail=0.6),

    # ================= CHAPTER THREE =================
    card("Chapter Three", "Six Warnings", id="ch3"),
    vo("c301", "In two thousand nine, after the collapse, the S E C's own Inspector General, David Kotz, went back through everything the agency had received. His report runs to hundreds of pages.",
       PG("df_madoff_oig", 1, [[1.0, 0.5, 0.45], [1.18, 0.5, 0.35]]),
       P("df_madoff_sechq", [[1.04, 0.3, 0.5], [1.15, 0.4, 0.45]], grade="bw")),
    vo("c302", "It found that between June nineteen ninety-two and December two thousand eight, the S E C received six substantive complaints raising significant red flags about Madoff's trading. Arguably eight.",
       D("df_madoff_oig", 41, "six", "substantive complaints that raised significant", z=(1.45, 1.7))),
    vo("c303", "Here they are, in order, with what happened to each one.",
       TX("Complaints and tips received by the SEC, 1992–2008", ["Date", "Source and claim", "Outcome"],
          [["JUN 1992", "Unregistered fund: \"100%\" safe returns", "NOT VERIFIED"], ["MAY 2000", "Markopolos: \"a Ponzi Scheme\"", "NOT PURSUED"],
           ["MAR 2001", "Markopolos: new analysis", "REJECTED · 1 DAY"], ["MAY 2003", "Hedge fund manager", "EXAM · NOT VERIFIED"],
           ["APR 2004", "Another firm's e-mails", "EXAM · NOT VERIFIED"], ["OCT 2005", "Markopolos: ~30 red flags", "INVESTIGATED"],
           ["OCT 2005", "Anonymous informant", "NO REVIEW"], ["DEC 2006", "\"Concerned citizen\"", "ANSWER ACCEPTED"],
           ["MAR 2008", "Same tip: \"two sets of records\"", "REJECTED"]], OIG, widths=[0.7, 2, 1.3], hi=8, w=2.0)),
    vo("c304", "The first came in nineteen ninety-two, about an unregistered firm promising one hundred percent safe returns, which invested everything with Madoff. The S E C never checked his trades with an independent source. The Inspector General concluded there was an excellent chance the fraud could have been uncovered then.",
       D("df_madoff_oig", 43, "excellent chance", z=(1.5, 1.75)),
       T(["JUNE 1992", "THE FIRST CHANCE"])),
    vo("c305", "In two thousand three and two thousand four, two more warnings led to two examinations. Examiners caught Madoff in contradictions. But when his answers were implausible, the report says, they accepted them at face value.",
       D("df_madoff_oig", 43, "accepted them at face value", z=(1.5, 1.75)),
       P("df_madoff_lipstick4", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.42]], grade="cool")),
    vo("c306", "In October two thousand five, an anonymous informant wrote in. If my suspicions are true, the letter said, they are running a highly sophisticated scheme on a massive scale. That complaint, the Inspector General found, was never reviewed or analyzed.",
       Q("If my suspicions are true, then they are running a highly sophisticated scheme on a massive scale.", "Anonymous complaint to the SEC, October 2005 · quoted in " + OIG),
       D("df_madoff_oig", 57, "highly sophisticated scheme", z=(1.5, 1.75))),
    vo("c307", "The investigation opened in January two thousand six, after Markopolos's last big submission. Most of its effort, the report found, went into a narrower question. Whether Madoff should register as an investment adviser.",
       D("df_madoff_oig", 57, "should register as", z=(1.5, 1.75)),
       TL([["JAN 2006", "investigation opened"], ["MAY 2006", "Madoff testifies"], ["AUG 2006", "he registers"], ["JAN 2008", "case closed"]], focus=0)),
    vo("c308", "In May two thousand six, Madoff testified under oath. He gave the staff his account number at the Depository Trust Company, the central clearinghouse where real trades would have to show up.",
       PG("df_madoff_oig", 59, [[1.25, 0.5, 0.45], [1.4, 0.5, 0.5]]),
       P("df_madoff_wallst", [[1.15, 0.6, 0.5], [1.3, 0.6, 0.45]], grade="bw")),
    vo("c309", "He later told the Inspector General what he thought would happen next. I thought it was the end game, over. Monday morning they'll call D T C, and this will be over. And it never happened.",
       Q("I thought it was the end game, over. Monday morning they'll call DTC and this will be over . . . and it never happened.", "Bernard L. Madoff, interviewed by the SEC Inspector General, 2009"),
       D("df_madoff_oig", 59, "Monday morning", z=(1.5, 1.75)), tail=0.5),
    vo("c310", "The Inspector General made the comparison the staff never did. On January thirty-first, two thousand five, one feeder fund's statement alone showed about two and a half billion dollars of S and P one hundred stocks. Madoff's account at the clearinghouse held less than eighteen million dollars of them.",
       CMP("S&P 100 stocks · January 31, 2005", dict(l="On one feeder fund's statement", v=2.5e9, c="amber"), dict(l="At the clearinghouse (DTC)", v=18e6, c="red", vt="< $18M"), OIG, fmt=B, verdict="LESS THAN 1%"),
       D("df_madoff_oig", 59, "approximately $2.5 billion", z=(1.5, 1.75))),
    vo("c311", "In other words, less than one cent of real stock for every dollar on that one statement. It was the same in May two thousand six, and again that August.",
       DOTS("What the clearinghouse held, per $100 on that statement", 100, 1, "Under $18M vs. ≈$2.5B in Jan. 2005; under $24M in May 2006; under $28M in Aug. 2006.", OIG, big="< 1¢ per $1", cols=10, cell=44, c="red")),
    vo("c312", "After the collapse, the report noted, confirming that the trades did not exist took a few days, and a phone call to the clearinghouse.",
       D("df_madoff_oig", 60, "a few days", z=(1.5, 1.75))),
    vo("c313", "Instead, the investigation went quiet. Madoff registered as an adviser in August two thousand six, and the case was effectively over. It sat inactive for about eighteen months, and was formally closed in January two thousand eight.",
       COUNT(18, "months the investigation sat inactive before it was closed, January 2008", OIG, kicker="Months", c="red"),
       TL([["JAN 2006", "investigation opened"], ["MAY 2006", "Madoff testifies"], ["AUG 2006", "he registers"], ["JAN 2008", "case closed"]])),
    vo("c314", "In December two thousand six, a concerned citizen wrote that a wealthy, long-time investor's assets had been mixed with Madoff's own. The staff asked Madoff's lawyer, and accepted the answer that Madoff had never managed that investor's money. This turned out to be false.",
       D("df_madoff_oig", 61, "This turned out to be false", z=(1.5, 1.75)),
       P("df_madoff_nycnight", [[1.04, 0.5, 0.5], [1.15, 0.55, 0.5]], grade="night")),
    vo("c315", "In March two thousand eight, the same source wrote again. Mister Bernard Madoff keeps two sets of records. The reply from the enforcement staff: we will not be pursuing the allegations in it.",
       D("df_madoff_oig", 61, "keeps two (2) sets of records", "will not be pursuing the allegations", z=(1.4, 1.6))),
    vo("c316", "The Inspector General added a footnote. The allegation that Madoff kept two sets of records also turned out to be true.",
       Q("The allegation that Madoff kept two sets of records also turned out to be true.", "SEC Inspector General · Report OIG-509, footnote 14"), tail=0.5),
    vo("c317", "Markopolos's own estimate of the fraud kept growing. Three to seven billion dollars in two thousand. Twelve to twenty billion in two thousand one. Thirty billion in two thousand five. By the time he testified to Congress, fifty.",
       COLS("Markopolos's estimate of the fraud's size, by year (upper figure)", [["2000", 7, "grey", "$3–7B"], ["2001", 20, "grey", "$12–20B"], ["2005", 30, "amber", "$30B"], ["2009", 50, "red", "$50B"]], HFSC, fmt=B, hiFrom=3),
       D("df_madoff_hrg", 11, "$12- to $20 billion", "grown to $50 billion", z=(1.4, 1.6))),
    vo("c318", "In June two thousand seven he sent one more e-mail. When Madoff finally does blow up, he wrote, it's going to be spectacular.",
       D("df_madoff_oig", 61, "When Madoff finally does blow up", z=(1.5, 1.75))),
    vo("c319", "Three examinations. Two investigations. Not once did the S E C verify Madoff's trading with an independent third party. In the end, it was not a regulator that brought him down. It was the market.",
       D("df_madoff_oig", 41, "three examinations and two", z=(1.5, 1.75)),
       P("df_madoff_nyse08", [[1.15, 0.5, 0.5], [1.28, 0.45, 0.45]], grade="bw"), tail=0.6),

    # ================= CHAPTER FOUR =================
    card("Chapter Four", "The 703 Account", id="ch4"),
    vo("c401", "In two thousand eight, the stock market did what Madoff's returns never did. The S and P five hundred fell thirty-seven percent, its worst year since nineteen thirty-one.",
       P("df_madoff_nysefloor", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.42]], grade="bw", label=REP),
       T(["2008", "S&P 500  −36.55%"], sfx="boom1_far")),
    vo("c402", "Investors who needed cash asked for it from the places that looked safest. In the first week of December alone, Madoff's clients asked to withdraw about seven billion dollars.",
       COUNT(7e9, "in redemption requests from Madoff clients, first week of December 2008", SECC, fmt=B, kicker="One week", c="red"),
       D("df_madoff_seccomp", 5, "$7 billion", z=(1.5, 1.75))),
    vo("c403", "To see why that broke him, follow the account where the money really went. Number one four zero, zero eight one seven zero three, at JPMorgan Chase and the banks that became it. Prosecutors called it the seven-oh-three account.",
       DR("df_madoff_dpa", 23, [[0.235, 0.79, 0.96, 0.806], [0.235, 0.808, 0.96, 0.825]]),
       P("df_madoff_270park", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.4]], loc="JPMorgan Chase headquarters · 270 Park Avenue, 2010s")),
    vo("c404", "From about nineteen eighty-six until his arrest, the seven-oh-three account took in about one hundred and fifty billion dollars, almost all of it from Madoff's investors. None of it was used to buy stocks, bonds or options. None of it went to other brokers to trade.",
       FLOW("The 703 Account · JPMorgan Chase, c. 1986 – Dec. 2008", [
           dict(id="i", l="Madoff investors", sub="deposits", x=0.0, y=0.5, at=0.0),
           dict(id="a", l="The 703 Account", sub="no. 140-081703", x=0.38, y=0.5, c="amber", at=0.12),
           dict(id="o", l="Other investors", sub="withdrawals · \"profits\"", x=0.85, y=0.2, c="red", at=0.4),
           dict(id="t", l="Stocks · bonds · options", sub="none bought", x=0.85, y=0.82, c="grey", at=0.6)],
           [dict(a="i", b="a", v=9, l="≈ $150 billion in", at=0.06, d=0.25), dict(a="a", b="o", v=8, l="paid back out", c="red", at=0.35, d=0.25), dict(a="a", b="t", v=0.5, l="$0", c="grey", at=0.6)], DPA, w=1.7),
       DR("df_madoff_dpa", 23, [[0.235, 0.92, 0.96, 0.937], [0.235, 0.938, 0.96, 0.955]])),
    vo("c405", "That is the whole machine. A Ponzi scheme pays old investors with new investors' money. It survives only as long as more comes in than goes out.",
       P("df_madoff_lipstick_top", [[1.15, 0.5, 0.35], [1.3, 0.5, 0.3]], grade="night"),
       T(["MONEY IN  >  MONEY OUT", "OR IT ENDS"])),
    vo("c406", "For years, more came in. The balance passed one billion dollars around two thousand five. In August two thousand eight it peaked at about five point six billion. Then the withdrawals began. By the day of his arrest, about two hundred and thirty-four million dollars were left.",
       LINE("703 Account balance (approximate)", [dict(name="703 Account", pts=[[2005, 1.0e9], [2007, 3.0e9], [2008.6, 5.6e9], [2008.94, 0.234e9]], c="amber", area=True)], DPA, fmt=B, ymin=0, ymax=6.5e9,
            xticks=[2005, 2006, 2007, 2008], marks=[dict(x=2008.6, text="Aug. 2008 · peak ≈ $5.6B", c="amber", left=True), dict(x=2008.94, text="Dec. 11 · ≈ $234M", c="red")], sub="2005: \"well more than $1 billion\" · 2007 point interpolated", w=1.5),
       DR("df_madoff_dpa", 24, [[0.18, 0.19, 0.88, 0.207], [0.18, 0.222, 0.6, 0.24]])),
    vo("c407", "Side by side, the scale is almost absurd. A hundred and fifty billion through the account. Sixty-four point eight billion on the statements. Five point six billion at the very top. And two hundred and thirty-four million at the end.",
       SQ("The 703 Account vs. the statements", [dict(l="Through the account, 1986–2008", v=150e9, c="grey", vt="≈ $150B"), dict(l="On client statements, Nov. 2008", v=64.8e9, c="grey", vt="$64.8B"),
           dict(l="Peak balance, Aug. 2008", v=5.6e9, c="amber", vt="≈ $5.6B"), dict(l="Left at arrest", v=0.234e9, c="red", vt="≈ $234M")], DPA + " · " + INFO, fmt=B, w=1.4)),
    vo("c408", "JPMorgan later admitted, in a statement of facts, that from the late nineteen nineties people in different parts of the bank had raised questions about Madoff. None of those concerns reached the anti-money-laundering staff in the United States who covered his accounts. The bank filed no suspicious activity report in the U.S. until after his arrest.",
       DR("df_madoff_dpa", 24, [[0.18, 0.268, 0.88, 0.285], [0.18, 0.305, 0.88, 0.36]], z=(1.3, 1.5)),
       P("df_madoff_270park", [[1.2, 0.5, 0.35], [1.32, 0.5, 0.3]], grade="bw")),
    vo("c409", "By early December, the withdrawals could not be met. On December ninth, Madoff told a senior employee he wanted to pay the year's bonuses early. The next day, at his apartment, he told two senior employees the truth.",
       D("df_madoff_seccomp", 5, "bonuses", z=(1.5, 1.75)),
       P("df_madoff_nycnight2", [[1.04, 0.5, 0.5], [1.16, 0.45, 0.5]], grade="night")),
    vo("c410", "He said he had about two to three hundred million dollars left, and planned to pay it to selected employees, family and friends, before turning himself in in about a week. The two employees, his lawyer later told the court, were his sons.",
       D("df_madoff_complaint", 4, "$200-300 million", "selected employees", z=(1.45, 1.7)),
       P("df_madoff_housearrest", [[1.15, 0.5, 0.45], [1.28, 0.5, 0.4]], grade="night")),
    vo("c411", "On December eleventh, the FBI was at his door. That day he was arrested and charged with securities fraud. The S E C filed its own emergency case the same day.",
       PG("df_madoff_arrestpr", 1, [[1.1, 0.5, 0.3], [1.25, 0.5, 0.28]]),
       PG("df_madoff_seccomp", 1, [[1.05, 0.5, 0.35], [1.2, 0.5, 0.3]])),
    vo("c412", "Three months later, on March twelfth, two thousand nine, he pleaded guilty to all eleven counts against him. There was no plea agreement.",
       PG("df_madoff_info", 1, [[1.05, 0.5, 0.3], [1.2, 0.5, 0.28]]),
       P("df_madoff_court1", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.42]], loc="Daniel Patrick Moynihan U.S. Courthouse · Manhattan")),
    vo("c413", "In court he read a statement. For many years, he said, up until my arrest, I operated a Ponzi scheme. He said he knew what he was doing was wrong. Indeed criminal.",
       D("df_madoff_plea", 23, "I operated a Ponzi scheme", "indeed criminal", z=(1.45, 1.7)),
       M([[-74.0, 40.725, 3000], [-74.001, 40.716, 6000]], pins=[dict(ll=CRT, name="500 Pearl Street", sub="U.S. District Court", at=0.25, red=True)], sfx="whoosh")),
    vo("c414", "I never invested these funds, he said. Instead, those funds were deposited in a bank account at Chase Manhattan Bank. The seven-oh-three account.",
       D("df_madoff_plea", 24, "I never invested these funds", "Chase Manhattan Bank", z=(1.45, 1.7))),
    vo("c415", "He said the fraud began in the early nineteen nineties. Prosecutors said it began at least as early as the nineteen eighties. We do not agree with all the assertions made by Mister Madoff today, the acting U.S. Attorney said.",
       D("df_madoff_plea", 25, "early 1990s", z=(1.5, 1.75)),
       D("df_madoff_pleapr", 2, "do not agree with all the assertions", z=(1.45, 1.7))),
    vo("c416", "He was taken to jail that afternoon.",
       P("df_madoff_mug", [[1.02, 0.5, 0.45], [1.1, 0.5, 0.4]], grade="bw", credit="U.S. Department of Justice · 2009"), tail=0.6),
    vo("c417", "On June twenty-ninth, two thousand nine, Judge Denny Chin sentenced him to one hundred and fifty years in prison, the maximum the law allowed. The judge called the fraud extraordinarily evil.",
       COUNT(150, "years in prison · the statutory maximum", SENT, kicker="Sentence · June 29, 2009", c="red"),
       D("df_madoff_sentpr", 1, "extraordinarily evil", z=(1.5, 1.75))),
    vo("c418", "He was also ordered to forfeit one hundred and seventy point eight billion dollars. A legal measure of the money involved in his crimes, not a sum anyone expected to collect.",
       D("df_madoff_sentpr", 1, "$170,799,000,000", z=(1.5, 1.75)),
       P("df_madoff_court2", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], grade="cool")),
    vo("c419", "Sixty-five billion on paper. A hundred and seventy billion forfeited. Fifty billion, by Madoff's own guess. So how much did his victims actually lose?",
       BLACK(), T(["$64.8B · $170.8B · $50B", "WHICH NUMBER IS REAL?"]), tail=0.8),

    # ================= CHAPTER FIVE =================
    card("Chapter Five", "The Real Number", id="ch5"),
    vo("c501", "There are at least five official numbers for the Madoff fraud. They measure very different things.",
       BARS("Five official numbers for one fraud", [dict(l="Forfeiture judgment, June 2009", v=170.8, c="grey", vt="$170.8B"), dict(l="Client statements, Nov. 2008", v=64.8, c="grey", vt="$64.8B"),
            dict(l="Madoff's own estimate, Dec. 2008", v=50, c="grey", vt="≈ $50B"), dict(l="Principal lost · approved claims", v=17.5, c="red", hi=True, vt="≈ $17.5B"),
            dict(l="Government's \"conservative\" loss estimate, 2009", v=13, c="grey", vt="≈ $13B")], SENT + " · " + INFO + " · " + SECC + " · SIPC", w=1.5)),
    vo("c502", "The statements were mostly invented profit. The number that matters to victims is principal. The cash they put in, minus what they took out. For customers with approved claims, the trustee and the Securities Investor Protection Corporation put that at about seventeen point five billion dollars.",
       CMP("On paper vs. principal actually lost", dict(l="Client statements", v=64.8e9, c="grey"), dict(l="Principal lost (approved claims)", v=17.5e9, c="red"), INFO + " · SIPC / trustee filings", fmt=B, verdict="≈ 27%"),
       P("df_madoff_lipstick4", [[1.15, 0.5, 0.4], [1.28, 0.5, 0.35]], grade="night")),
    vo("c503", "That cash-in, cash-out rule was fought over all the way to the appeals courts, and it held. Investors who had withdrawn more than they ever put in had no claim at all. Some were sued to give the difference back.",
       P("df_madoff_court2", [[1.18, 0.5, 0.4], [1.3, 0.5, 0.45]], grade="bw"),
       T(["NET EQUITY", "CASH IN − CASH OUT"])),
    vo("c504", "Even the smaller number puts Madoff in a class of his own. Allen Stanford's Ponzi scheme was about seven billion dollars. Tom Petters, three point seven billion. Scott Rothstein, one point two billion. All three were convicted.",
       BARS("Largest U.S. Ponzi schemes, by losses or size cited by prosecutors", [dict(l="Bernard Madoff · principal lost", v=17.5, hi=True, vt="≈ $17.5B"), dict(l="R. Allen Stanford · 110 years", v=7, c="grey", vt="$7B"),
            dict(l="Tom Petters · 50 years", v=3.7, c="grey", vt="$3.7B"), dict(l="Scott Rothstein · 50 years", v=1.2, c="grey", vt="$1.2B")], "SIPC · U.S. Dept. of Justice · FBI", w=1.3),
       P("df_madoff_court1", [[1.15, 0.5, 0.4], [1.28, 0.55, 0.35]], grade="cool")),
    vo("c505", "Since December two thousand eight, a court-appointed trustee, Irving Picard, has been trying to get the money back. From feeder funds, from banks, and from investors who took out fictitious profits. As of November twenty twenty-six, he reports fifteen point five billion dollars recovered or agreed.",
       COUNT(15.511e9, "recovered or agreed by the SIPA trustee for Madoff's customers", TRU, fmt=B, kicker="Recovered · Nov. 2026", c="amber")),
    vo("c506", "The biggest single recovery was five billion dollars from the estate of one investor, Jeffry Picower, in two thousand eleven, with another two point two billion forfeited to the government. Then came the Tremont funds, Kingate, Thema, JPMorgan, and Herald and Primeo.",
       BARS("Largest recoveries by the Madoff trustee", [dict(l="Picower estate · 2011", v=5000, hi=True, vt="$5.0B"), dict(l="Tremont · 2011", v=1025, c="grey", vt="$1.03B"), dict(l="Kingate · 2019", v=860, c="grey", vt="$860M"),
            dict(l="Thema · 2017", v=687, c="grey", vt="≈ $687M"), dict(l="JPMorgan · 2014", v=543, c="grey", vt="≈ $543M"), dict(l="Herald / Primeo · 2014", v=497, c="grey", vt="≈ $497M")], TRU, w=1.4),
       P("df_madoff_court2", [[1.04, 0.3, 0.5], [1.15, 0.4, 0.45]], grade="cool")),
    vo("c507", "Of two thousand two hundred and ninety-one customer accounts with approved claims, one thousand five hundred and forty-seven have now been repaid in full. About two in three.",
       DOTS("Customer accounts with approved claims · after 17th distribution, Feb. 2026", 100, 68, "fully repaid: 1,547 of 2,291 accounts", SIPC, big="68%", cols=10, cell=44, c="amber")),
    vo("c508", "In all, about fourteen point eight billion dollars has gone back to customers from the trustee's fund.",
       T(["$14.8 BILLION", "RETURNED TO CUSTOMERS · NOV. 2026"]),
       P("df_madoff_lipstick1", [[1.15, 0.5, 0.4], [1.3, 0.5, 0.35]], grade="night")),
    vo("c509", "A second pool, the Madoff Victim Fund, was run by the Justice Department with forfeited money. It paid out more than four billion dollars to over forty thousand victims, many of whom had invested through feeder funds. After its final payment in December twenty twenty-four, it said victims had recovered nearly ninety-four percent of their losses.",
       DOTS("Madoff Victim Fund · final distribution, Dec. 2024", 100, 94, "of eligible fraud losses recovered (93.71%) · ≈ $4.3B to 40,930 victims", MVF, big="94%", cols=10, cell=44, c="amber")),
    vo("c510", "Put the paper fortune, the real loss and the recovery side by side, and the sixty-five billion dollar number shrinks to what it always was. A story told on statements.",
       SQ("Paper, loss and recovery · trustee estate", [dict(l="Client statements, Nov. 2008", v=64.8e9, c="grey", vt="$64.8B"), dict(l="Principal lost · approved claims", v=17.5e9, c="red", vt="≈ $17.5B"), dict(l="Recovered by trustee", v=15.511e9, vt="$15.5B")],
          TRU + " · " + INFO + " · SIPC", fmt=B, note="VICTIM FUND ($4.3B) IS A SEPARATE POOL", w=1.4)),
    vo("c511", "Some of that money came from the bank. In January two thousand fourteen, JPMorgan entered a deferred prosecution agreement and paid one point seven billion dollars, for Madoff's victims. Plus about five hundred and forty-three million to the trustee.",
       DR("df_madoff_dpa", 2, [[0.2, 0.222, 0.95, 0.24]], z=(1.4, 1.65)),
       P("df_madoff_270park", [[1.15, 0.5, 0.55], [1.28, 0.5, 0.5]], grade="cool")),
    vo("c512", "Others went to prison. His brother Peter, the firm's chief compliance officer, pleaded guilty in twenty twelve and was sentenced to ten years. In twenty fourteen, a federal jury convicted five former employees of the firm.",
       TX("Held to account · criminal cases", ["Who", "Case", "Result"],
          [["Bernard L. Madoff", "pleaded guilty · 11 counts · 2009", "150 YEARS"], ["Peter Madoff · compliance chief", "pleaded guilty · 2012", "10 YEARS"],
           ["Five former employees", "jury trial · March 2014", "CONVICTED"], ["JPMorgan Chase Bank", "deferred prosecution · 2014", "$1.7B FORFEITED"]], "U.S. Attorney SDNY, 2009–2014", widths=[1.4, 1.6, 1.0], hi=0, w=1.4),
       PG("df_madoff_peterinfo", 1, [[1.05, 0.5, 0.3], [1.2, 0.5, 0.28]])),
    vo("c513", "And the S E C's Inspector General summed up his own agency in one sentence. Despite numerous credible and detailed complaints, the S E C never properly examined or investigated Madoff's trading.",
       D("df_madoff_oig", 61, "never properly examined or investigated", z=(1.5, 1.75)),
       P("df_madoff_sechq", [[1.15, 0.6, 0.45], [1.28, 0.6, 0.4]], grade="bw")),
    vo("c514", "Bernard Madoff died at the federal medical center in Butner, North Carolina, on April fourteenth, twenty twenty-one. He was eighty-two. He had served about twelve years of his one hundred and fifty.",
       M([[-77.0, 38.5, 45], [-78.5, 36.3, 70]], geo="usa", pins=[dict(ll=NYC, name="New York", at=0.1), dict(ll=BUT, name="Butner, N.C.", sub="FMC Butner · died April 14, 2021", at=0.45, red=True)],
         routes=[dict(pts=[NYC, [-76.5, 38.5], BUT], at=0.15, d=0.4, red=True)], sfx="whoosh"),
       P("df_madoff_butner", [[1.04, 0.5, 0.5], [1.14, 0.5, 0.45]], loc="Federal Correctional Complex · Butner, North Carolina")),
    vo("c515", "Go back to that apartment in December two thousand eight, and to the statements his clients had just been sent. Sixty-four point eight billion dollars. Almost none of it was ever there.",
       P("df_madoff_housearrest", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.42]], grade="night"),
       COUNT(64.8e9, "on paper · about 0.5% of it real", INFO + " · " + DPA, fmt=B, kicker="December 2008", c="red")),
    vo("c516", "The fraud was never hidden in the math. The math was the first thing to give it away. A return that never falls is not proof of safety. It is a question. For sixteen years, the people whose job it was to ask, did not.",
       P("df_madoff_lipstick2", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.35]], grade="night"),
       BLACK(), tail=1.5),
] + end_cards(TITLE, ["Documents quoted: U.S. v. Madoff (complaint, Information, plea and sentencing records) · SEC v. Madoff · SEC Inspector General Report OIG-509 (2009) · House Financial Services hearing (Feb. 2009) · U.S. v. JPMorgan Chase DPA (2014) · SIPA trustee and SIPC reports · DOJ Madoff Victim Fund",
                      "Photographs: U.S. Department of Justice, U.S. Bureau of Prisons, Library of Congress (Carol M. Highsmith) — public domain; Wikimedia Commons contributors (CC BY / CC BY-SA / CC0)",
                      "Music: Kevin MacLeod (incompetech.com), CC BY 3.0 · Sources for every figure are listed in the description"])

MUSIC = [
    dict(at="open", until="o04", src="mu_gathering_darkness", vol=0.46, fin=30),
    dict(at="o04", until="dfopen", src="mu_ossuary_air", vol=0.26, fin=20),
    dict(at="dfopen", until="title", src="mu_drone_d", vol=0.3, fin=10),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="c101", until="c109", src="mu_dark_walk", vol=0.24),
    dict(at="c109", until="ch2", src="mu_long_note_two", vol=0.25),
    dict(at="c201", until="c209", src="mu_interloper", vol=0.24),
    dict(at="c209", until="ch3", src="mu_phantom_from_space", vol=0.24),
    dict(at="c301", until="c309", src="mu_echoes_of_time", vol=0.24),
    dict(at="c309", until="ch4", src="mu_dark_fog", vol=0.25),
    dict(at="c401", until="c409", src="mu_darkest_child", vol=0.25),
    dict(at="c409", until="ch5", src="mu_long_note_three", vol=0.26),
    dict(at="c501", until="c510", src="mu_ossuary_turn", vol=0.24),
    dict(at="c510", until="c515", src="mu_drone_d", vol=0.3),
    dict(at="c515", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="o06", src="subhum", vol=0.22), dict(at="c312", src="subhum", vol=0.24), dict(at="c419", src="subhum", vol=0.22), dict(at="c410", src="boom_hit", vol=0.3)]

if __name__ == "__main__":
    write(FID, TITLE, FILE_NO, SEQ, MUSIC, SFX, here=__file__)
    import collections
    kinds = collections.Counter(s["k"] for b in SEQ for s in b.get("shots", []))
    charts = {k: v for k, v in kinds.items() if k in ("bars", "cols", "line", "counter", "flow", "compare", "squares", "tx", "dots", "split", "map")}
    print("charts", sum(charts.values()), charts)
    seq = [s["k"] for b in SEQ for s in b.get("shots", [])]
    for a, b_ in zip(seq, seq[1:]):
        if a == b_ and a in charts: print("  BACK-TO-BACK", a)
