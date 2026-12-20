"""THE DATA FILES · FILE 05 — TOO BIG TO JAIL. How cartel cash flowed through HSBC's Mexican and U.S. arms (2006–2010),
and why the 2012 settlement became the "too big to jail" case.
  python src/usdoc/films/df-hsbc.py && python scripts/df_make.py df-hsbc --check
Facts and sources: df-hsbc.facts.md · media licences: work/datafiles/meta/df-hsbc.json
Institutional story: no HSBC employee is named or accused; executives appear only for what they said at the July 2012 hearing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from df_common import *

FID, TITLE, FILE_NO = "df-hsbc", "TOO BIG TO JAIL", "05"
RAW = ROOT / "work/usdoc/raw"

SOF = "DOJ Statement of Facts, U.S. v. HSBC, Dec. 2012"
PSI = "U.S. Senate PSI report, July 2012"
HEAR = "U.S. Senate PSI hearing record, S. Hrg. 112-597"
TBTJ = "House Financial Services Committee staff report, July 2016"
CR = {"df_hsbc_sof": "DOJ · Statement of Facts (Attachment A to the DPA), Dec. 11, 2012",
      "df_hsbc_dpa": "DOJ · Deferred Prosecution Agreement, Dec. 11, 2012",
      "df_hsbc_hear": "U.S. Senate · PSI hearing record and report, July 17, 2012",
      "df_hsbc_tbtj": "House Financial Services Committee (majority staff), July 11, 2016",
      "df_hsbc_fin2010": "FinCEN advisory FIN-2010-A007",
      "df_hsbc_fin2013": "FinCEN advisory FIN-2013-A007"}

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

def D(name, page, *phrases, z=(1.4, 1.65), at=0.12, d=0.5, cx=0.5, cy=None, w=1, **k):
    """document page with highlighter sweeps on the exact phrases (found in the PDF text layer)"""
    rects = [r for ph in phrases for r in _find(name, page, ph)]
    n = max(1, len(rects)); step = d / n
    hl = [H(r, round(at + i * step, 3), round(max(0.12, step * 0.9), 3)) for i, r in enumerate(rects)]
    if cy is None: cy = (sum((r[1] + r[3]) / 2 for r in rects) / len(rects)) if rects else 0.4
    cy = min(0.8, max(0.2, cy))
    kb = [[z[0], cx, round(cy - 0.012, 3)], [z[1], cx, round(cy + 0.01, 3)]] if rects else [[1.0, 0.5, 0.35], [1.15, 0.5, 0.42]]
    k.setdefault("credit", CR.get(name, ""))
    return PDF(name, page, kb, hl=hl, w=w, **k)

# places [lon, lat]
CUL, MEX, NYC, LON = [-107.39, 24.80], [-99.13, 19.43], [-74.0, 40.71], [-0.02, 51.505]
WAS, BOG, CAY, HKG = [-77.03, 38.9], [-74.07, 4.71], [-81.38, 19.29], [114.16, 22.28]
LAR, ELP, LA, CHI, ATL = [-99.5, 27.5], [-106.45, 31.76], [-118.24, 34.05], [-87.63, 41.88], [-84.39, 33.75]

BLUE_ROUTE = [CUL, [-104.5, 23.0], MEX, [-99.4, 27.6], [-90, 36], NYC]

SEQ = [
    # ================= COLD OPEN =================
    hold(3.2, T(["MEXICO · 2008", "A BANK TELLER'S WINDOW"]), id="open", chapter="Cold open"),
    vo("o01", "The boxes were made to measure. Cardboard, packed with American cash, cut to the exact width of a bank teller's window. So they would slide straight through.",
       P("df_hsbc_cash1", [[1.05, 0.5, 0.5], [1.22, 0.46, 0.52]], label=REP, grade="cool"),
       D("df_hsbc_sof", 17, "drug traffickers designed specially shaped boxes that fit the precise dimensions of the teller windows", z=(1.5, 1.75))),
    vo("o02", "The people who built them were drug traffickers. The window belonged to a bank in Mexico. And the boxes kept coming. Hundreds of thousands of dollars a day, into the same accounts.",
       COUNT(7e9, "in physical U.S. dollars shipped by HSBC Mexico to its U.S. sister bank in two years, 2007–2008", PSI, fmt=B, kicker="Cash · 2007–2008", c="amber"),
       P("df_hsbc_cash3", [[1.04, 0.5, 0.5], [1.18, 0.52, 0.46]], label=REP)),
    vo("o03", "Over two years, that bank shipped seven billion dollars in paper money north, across the border, to its sister bank in the United States. More than any other bank in Mexico.",
       M([[-96, 28, 26], [-90, 31, 30]], pins=[dict(ll=CUL, name="Culiacán", at=0.1, red=True, side="l"), dict(ll=MEX, name="Mexico City", sub="HSBC Mexico", at=0.2), dict(ll=NYC, name="New York", sub="HSBC Bank USA", at=0.6)],
         routes=[dict(pts=BLUE_ROUTE, at=0.15, d=0.6)], sfx="whoosh"),
       P("df_hsbc_452", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.42]], loc="HSBC Bank USA · 452 Fifth Avenue, New York")),
    vo("o04", "The parent company was HSBC. At the time, one of the biggest banks in the world.",
       P("df_hsbc_canary", [[1.05, 0.5, 0.5], [1.2, 0.55, 0.4]], loc="HSBC Group headquarters · Canary Wharf, London")),
    vo("o05", "Years later, American prosecutors would say at least eight hundred and eighty-one million dollars in drug money moved through its U.S. arm without being detected. Including money from the Sinaloa Cartel.",
       D("df_hsbc_sof", 3, "at least $881 million in drug trafficking proceeds", "Sinaloa Cartel in Mexico and the Norte del Valle Cartel in Colombia", z=(1.5, 1.75)),
       S("in drug proceeds laundered through HSBC Bank USA, as admitted in 2012", n=881, pre="$", post=" million", srcl=SOF, red=True)),
    vo("o06", "So here is the question. How does one of the largest banks on Earth take in billions of dollars in cash from cartel country, and not notice?",
       BLACK(), T(["HOW DO YOU NOT NOTICE", "SEVEN BILLION DOLLARS?"]), tail=1.0),
    hold(5.5, OPEN("The Bank That Moved the Cartels' Cash"), id="dfopen"),
    vo("o09", "In December twenty twelve, HSBC admitted it, and paid one point nine two billion dollars. Not one person at the bank was charged with a crime. This is how the money moved, and how the case got its name.",
       P("df_hsbc_doj", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.45]], loc="U.S. Department of Justice · Washington"),
       T(["$1.92 BILLION", "0 PEOPLE CHARGED"], sfx="boom1_far")),
    title_card(TITLE, "How cartel cash flowed through HSBC"),

    # ================= CHAPTER 1 · THE FIFTH-LARGEST BANK =================
    card("Chapter One", "The Fifth-Largest Bank", id="ch1"),
    vo("c101", "HSBC began in eighteen sixty-five as the Hongkong and Shanghai Banking Corporation. By twenty twelve it was run from a tower in London's Canary Wharf, with about sixty-nine hundred offices in more than eighty countries.",
       SPLIT("df_hsbc_tower", "HSBC Holdings plc · 2012", [dict(l="Founded", vt="1865 · Hong Kong"), dict(l="Offices worldwide", v=6900), dict(l="Countries", vt="80+")], src2=SOF + " · HSBC history"),
       M([[0, 30, 6], [-0.1, 45, 9]], pins=[dict(ll=LON, name="London", sub="HSBC Holdings", at=0.15, red=True), dict(ll=HKG, name="Hong Kong", sub="founded 1865", at=0.3), dict(ll=NYC, name="New York", at=0.45), dict(ll=MEX, name="Mexico City", at=0.55)], sfx="whoosh")),
    vo("c102", "In November two thousand two, it bought a Mexican bank called Bital, for about one point one billion dollars. Bital was the fifth-largest bank in Mexico. Fourteen hundred branches. Six million customers.",
       D("df_hsbc_hear", 230, "for about $1.1 billion"),
       SPLIT("df_hsbc_reforma", "Bital → HSBC Mexico · 2002", [dict(l="Price", v=1.1e9, fmt=B), dict(l="Branches", v=1400), dict(l="Customers", vt="6 million"), dict(l="Rank in Mexico", vt="5th largest")], src2=SOF + " · " + PSI)),
    vo("c104", "Before the deal closed, HSBC looked inside. Its head of compliance summed it up. There was no recognizable compliance or money laundering function in Bital at present. Fixing it, the bank thought, would take one to four years.",
       D("df_hsbc_sof", 11, "no recognizable compliance or money laundering function in Bital at present"),
       TL([["2002", "\"one to four years\""], ["2006", "still not fixed"], ["2010", "still below group standard"]])),
    vo("c106", "Mexico was a hard place to run a clean bank. As early as two thousand, the State Department named it a jurisdiction of primary concern for money laundering. Drug money, its reports said, was the main source of funds laundered there.",
       M([[-102, 23, 30], [-102, 24, 36]], hl=["Mexico"], pins=[dict(ll=MEX, name="Mexico City", at=0.2), dict(ll=CUL, name="Sinaloa", at=0.35, red=True)], sfx="whoosh"),
       D("df_hsbc_sof", 6, "the illicit drug trade continues to be the principal source of funds laundered through the Mexican financial system")),
    vo("c107", "The method was simple. Dollars from drug sales in American cities were smuggled south in bulk, deposited in Mexico, and sent back north. By courier. By armored car. By wire.",
       M([[-99, 30, 22], [-97, 31, 24]], geo="world",
         routes=[dict(pts=[LA, ELP, [-106.1, 28.6], CUL], at=0.05, d=0.35, red=True), dict(pts=[CHI, [-95, 31], LAR, MEX], at=0.12, d=0.35, red=True),
                 dict(pts=[MEX, [-99.3, 25.5], LAR, ATL, NYC], at=0.55, d=0.4)],
         pins=[dict(ll=LA, name="Los Angeles", at=0.05, side="l"), dict(ll=CHI, name="Chicago", at=0.1), dict(ll=MEX, name="Mexico", at=0.45, red=True), dict(ll=NYC, name="back north", at=0.85)]),
       FLOW("Where the cash went", [
           dict(id="c", l="Drug cash", sub="U.S. street sales", x=0.0, y=0.5, c="red", at=0.0),
           dict(id="x", l="Casas de cambio", sub="exchange houses", x=0.25, y=0.2, at=0.15),
           dict(id="m", l="HSBC Mexico", sub="branch deposits", x=0.45, y=0.65, at=0.25),
           dict(id="u", l="HSBC Bank USA", sub="Banknotes, New York", x=0.72, y=0.35, at=0.45),
           dict(id="f", l="U.S. system", sub="Federal Reserve · wires", x=1.0, y=0.6, c="grey", at=0.65)],
           [dict(a="c", b="x", v=2, c="red", at=0.05), dict(a="c", b="m", v=3, c="red", at=0.12), dict(a="x", b="m", v=2, at=0.22),
            dict(a="m", b="u", v=7, l="$7B · 2007–08", at=0.35, d=0.2), dict(a="u", b="f", v=5, at=0.6)], PSI + " · " + SOF, w=1.6)),
    vo("c109", "HSBC Mexico had something else, too. A branch in the Cayman Islands.",
       M([[-90, 21, 40], [-83, 20, 70]], pins=[dict(ll=CAY, name="Cayman Islands", sub="HSBC Mexico branch", at=0.35, red=True), dict(ll=MEX, name="Mexico City", at=0.1, side="l")], sfx="whoosh"), tail=0.4),
    vo("c110", "Mexican law barred most people from holding U.S. dollar accounts at home. Offshore, they could. So HSBC Mexico offered dollar accounts in the Caymans, from a branch with no office there. Every account was run from Mexico.",
       P("df_hsbc_cayman", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.5]], loc="George Town, Grand Cayman"),
       D("df_hsbc_sof", 12, "essentially offshore in name only")),
    vo("c111", "In January twenty oh six, an internal audit looked at those accounts. More than half were missing basic information about the customer. Fifteen percent had none at all.",
       DOTS("Cayman U.S. dollar accounts · internal audit, Jan. 2006", 100, 15, "of audited accounts had no know-your-customer documents at all. Over 50% lacked proper KYC.", SOF, big="15%", cols=10, cell=44)),
    vo("c112", "There were about fifteen hundred of them then. Over the next two years, nothing was done to fix them. By twenty oh eight there were thirty-five thousand.",
       CMP("Cayman U.S. dollar accounts at HSBC Mexico", dict(l="January 2006", v=1500), dict(l="2008", v=35000, c="amber"), SOF, verdict="×23 IN TWO YEARS")),
    vo("c113", "At its peak, the Senate found, the branch held nearly fifty thousand client accounts, with two point one billion dollars in them. One HSBC Mexico compliance officer described the massive misuse of these accounts by organized crime.",
       D("df_hsbc_hear", 231, "nearly 50,000 client accounts and assets totaling $2.1 billion"),
       Q("...the massive misuse of [the HSBC Mexico Cayman Islands U.S. dollar accounts] by organized crime.", "HSBC Mexico compliance officer · as quoted in the DOJ Statement of Facts")),
    vo("c115", "All of this was reported up, to London. It was not reported across. HSBC Mexico never told its sister bank in the United States.",
       FLOW("How information moved inside HSBC", [
           dict(id="g", l="HSBC Group", sub="London", x=0.5, y=0.0, at=0.0),
           dict(id="m", l="HSBC Mexico", sub="AML problems", x=0.08, y=0.9, c="red", at=0.15),
           dict(id="n", l="HSBC North America", x=0.85, y=0.45, c="grey", at=0.3),
           dict(id="u", l="HSBC Bank USA", sub="took the dollars", x=0.85, y=1.0, at=0.4)],
           [dict(a="m", b="g", v=3, l="reported up", at=0.2), dict(a="g", b="n", v=1, c="grey", at=0.35, dots=False), dict(a="n", b="u", v=1, c="grey", at=0.45, dots=False),
            dict(a="m", b="u", v=6, l="$ cash + wires", c="red", at=0.55)], SOF, w=1.4)),
    vo("c116", "The group's head of compliance later explained why, in words prosecutors quoted. HSBC did not air the dirty linen of one affiliate with another. We go in and fix the problems.",
       Q("[HSBC does not] air the dirty linen of one affiliate with another . . . we go in and fix the problems.", "HSBC Group head of compliance · as quoted in the DOJ Statement of Facts")),
    vo("c117", "So the American bank took HSBC Mexico's dollars without knowing any of it. And it had its own list of who to worry about. Mexico was at the very bottom.",
       P("df_hsbc_452b", [[1.04, 0.5, 0.45], [1.18, 0.5, 0.35]]), tail=1.2),

    # ================= CHAPTER 2 · STANDARD RISK =================
    card("Chapter Two", "Standard Risk", id="ch2"),
    vo("c201", "HSBC Bank USA, with its main office in New York, was supposed to watch the wires that came in from abroad. It used software called CAMP, the Customer Account Monitoring Program.",
       D("df_hsbc_sof", 5, "Customer Account Monitoring Program")),
    vo("c202", "CAMP sorted every country into four boxes, from lowest risk to highest. Standard. Medium. Cautionary. High. Wires from customers in standard and medium countries were not run through automated monitoring, unless the customer itself was rated high risk.",
       TX("HSBC Bank USA · country risk categories, 2006–2009", ["Category", "Risk", "Automated wire monitoring"],
          [["STANDARD", "lowest", "NOT MONITORED"], ["MEDIUM", "low", "NOT MONITORED"], ["CAUTIONARY", "elevated", "MONITORED"], ["HIGH", "highest", "MONITORED"]], SOF, widths=[1.2, 1, 1.4], hi=0, w=1.3)),
    vo("c203", "From at least twenty oh six to twenty oh nine, the bank rated Mexico standard. Its lowest risk category.",
       D("df_hsbc_sof", 8, "HSBC Bank USA rated Mexico as standard risk, its lowest AML risk category"),
       T(["MEXICO", "\"STANDARD\" RISK"], sfx="boom1_far")),
    vo("c204", "That one setting had a price. From twenty oh six until May twenty oh nine, more than three hundred and sixteen thousand transfers from HSBC Mexico, worth more than six hundred and seventy billion dollars, were left out of monitoring.",
       COUNT(670e9, "in wire transfers from HSBC Mexico excluded from monitoring, 2006 – May 2009", SOF, fmt={"pre": "$", "unit": "B", "dec": 0}, per="316,000+ TRANSACTIONS", kicker="Never reviewed")),
    vo("c205", "Across the whole bank it was bigger still. In those four years HSBC USA processed more than three hundred trillion dollars in wires. More than two hundred trillion came from standard or medium risk countries, and was never reviewed by CAMP.",
       BARS("Wire transfers at HSBC Bank USA, 2006–2009", [dict(l="All wires processed", v=300e12, vt="$300 trillion+"), dict(l="Not reviewed in CAMP", v=200e12, c="red", vt="$200 trillion+"),
                                                            dict(l="From HSBC Mexico alone", v=670e9, hi=True, vt="$670 billion+")], SOF, log=True, note="LOG SCALE")),
    vo("c206", "And the warnings were public. A Treasury advisory on Mexican bulk cash in twenty oh six. Cases against exchange houses with accounts at HSBC Mexico. And in twenty oh eight, an investigation of another American bank, Wachovia, over Mexican exchange-house money. Mexico stayed standard.",
       TL([["2000", "Mexico: \"primary concern\""], ["2006", "FinCEN bulk-cash advisory"], ["2007–08", "exchange-house cases"], ["2008", "Wachovia probe public"]]),
       D("df_hsbc_sof", 7, "The federal money laundering investigation into Wachovia")),
    vo("c208", "Then there was the cash itself. Inside HSBC USA was a business called Banknotes. It traded paper currency in bulk, about sixty percent of the world market, for central banks, big banks, and Mexican exchange houses.",
       SPLIT("df_hsbc_cash2", "HSBC Bank USA · Banknotes", [dict(l="Share of global physical-currency trade", v=60, fmt=PCT), dict(l="Operations centers", vt="New York · London · Hong Kong · Singapore"), dict(l="Customers", vt="≈ 500–600")], src2=SOF),
       D("df_hsbc_sof", 8, "controlling approximately 60 percent of the global market")),
    vo("c210", "Cash is about the riskiest thing a bank can touch. Yet from twenty oh six to twenty oh nine, compliance for this whole business was one officer. At times, two. With no automated system, they were responsible for the transactions of about five hundred to six hundred customers.",
       DOTS("Banknotes AML compliance, 2006–2009", 600, 1, "compliance officer (at times two), reviewing by hand the transactions of ≈500–600 Banknotes customers", SOF, big="1", c="amber", cols=30, cell=16), w=1.3),
    vo("c211", "In April twenty oh six, the Treasury's financial crimes unit, FinCEN, warned of a dramatic increase in drug cash smuggled from the United States into Mexico, and then returned. The warning went to everyone at Banknotes who dealt with Mexico.",
       D("df_hsbc_sof", 9, "a dramatic increase in the smuggling of bulk cash proceeds"),
       Q("U.S. law enforcement has observed a dramatic increase in the smuggling of bulk cash proceeds from the sale of narcotics ... from the United States into Mexico.", "FinCEN advisory FIN-2006-A003, April 28, 2006")),
    vo("c212", "A few weeks later, in July twenty oh six, Banknotes stopped its regular monthly monitoring of HSBC's own affiliates. Including HSBC Mexico. It did not resume for three years.",
       D("df_hsbc_sof", 9, "Banknotes stopped regular monthly monitoring of transactions for HSBC Group Affiliates")),
    vo("c213", "At that moment, Banknotes was buying about seven billion dollars in U.S. cash out of Mexico every year. Nearly half of it came from HSBC Mexico.",
       SQ("U.S. cash bought from Mexico by Banknotes, per year (c. 2006)", [dict(l="All Mexican suppliers", v=7e9, c="grey", vt="≈ $7 billion"), dict(l="HSBC Mexico · \"nearly half\"", v=3.4e9, vt="≈ $3.4 billion")], SOF, note="HALF IS AN ESTIMATE FROM \"NEARLY HALF\"")),
    vo("c215", "Part of the reason was money. In twenty oh seven, senior executives told the compliance department to freeze its staffing, to cut costs and raise returns.",
       D("df_hsbc_sof", 10, "instructed the AML department to")),
    vo("c217", "By March twenty oh eight, an internal review found four employees reviewing thirteen to fifteen thousand suspicious wire alerts every month. After the scandal, the same work took about four hundred and thirty.",
       CMP("People reviewing suspicious wire alerts at HSBC Bank USA", dict(l="March 2008", v=4, sub="13,000–15,000 alerts a month"), dict(l="2012, after remediation", v=430, c="amber", sub="approx."), SOF, verdict="4 vs. 430")),
    vo("c218", "An employee warned that compliance was in the midst of a staffing crisis. By October twenty oh nine, a senior compliance executive wrote that anti-money laundering had gone down the hole in the past eighteen months.",
       Q("AML has gone down the hole in the past 18 months.", "Senior HSBC Bank USA compliance executive, Oct. 2009 · as quoted in the DOJ Statement of Facts"),
       D("df_hsbc_sof", 11, "AML has gone down the hole in the past 18 months")),
    vo("c219", "In Mexico, meanwhile, the dollars kept piling up. And a large share of them came from one city.",
       M([[-102, 24, 36], [-107.39, 24.8, 260]], pins=[dict(ll=CUL, name="Culiacán", sub="Sinaloa", at=0.55, red=True)], sfx="whoosh"), tail=1.2),

    # ================= CHAPTER 3 · SEVEN BILLION IN CASH =================
    card("Chapter Three", "Seven Billion in Cash", id="ch3"),
    vo("c301", "Culiacán is the capital of the state of Sinaloa, on Mexico's Pacific side. The Justice Department's statement of facts describes it in one line. Culiacán is home to the Sinaloa drug cartel.",
       P("df_hsbc_culiacan", [[1.04, 0.5, 0.5], [1.16, 0.55, 0.5]], loc="Culiacán, Sinaloa"),
       D("df_hsbc_sof", 14, "Culiacan is home to the Sinaloa drug cartel")),
    vo("c302", "From twenty oh six to twenty oh eight, HSBC Mexico sent more than one point one billion dollars in physical U.S. cash from Sinaloa state alone to its sister bank in the United States.",
       M([[-100, 28, 22], [-92, 31, 25]], pins=[dict(ll=CUL, name="Sinaloa", sub="$1.1B+ · 2006–08", at=0.1, red=True, side="l"), dict(ll=NYC, name="HSBC Bank USA", sub="New York", at=0.65)],
         routes=[dict(pts=BLUE_ROUTE, at=0.15, d=0.55, red=True)], sfx="whoosh"),
       D("df_hsbc_sof", 14, "exported over $1.1 billion in physical U.S. dollars from Sinaloa state")),
    vo("c303", "In twenty oh seven, HSBC's own emails described a massive money laundering scheme run by staff at several Sinaloa branches. The accounts were closed. The staff were let go. The branches kept taking dollars.",
       D("df_hsbc_sof", 14, "massive money-laundering scheme"),
       P("df_hsbc_culiacan2", [[1.0, 0.5, 0.45], [1.14, 0.5, 0.4]])),
    vo("c305", "Investigators call it the Black Market Peso Exchange. Cartels sell drugs in the United States for dollars. Colombian cartels want pesos at home. So a middleman, a peso broker, buys their dollars at a discount, and pays them in pesos that belong to businessmen in Colombia.",
       P("df_hsbc_cash4", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.5]], label=REP),
       FLOW("The Black Market Peso Exchange", [
           dict(id="d", l="Drug dollars", sub="U.S. cities", x=0.0, y=0.15, c="red", at=0.0),
           dict(id="b", l="Peso broker", sub="buys at a discount", x=0.3, y=0.15, at=0.15),
           dict(id="m", l="HSBC Mexico", sub="cash deposits", x=0.55, y=0.55, at=0.3),
           dict(id="e", l="U.S. exporters", sub="New York and others", x=0.82, y=0.15, at=0.5),
           dict(id="u", l="HSBC Bank USA", sub="Banknotes", x=0.82, y=0.95, at=0.55),
           dict(id="k", l="Colombia", sub="goods sold for pesos", x=0.2, y=0.95, c="grey", at=0.75)],
           [dict(a="d", b="b", v=3, c="red", at=0.05), dict(a="b", b="m", v=4, l="smuggled south", c="red", at=0.2),
            dict(a="m", b="e", v=3, l="wires", at=0.4), dict(a="m", b="u", v=4, l="bulk cash", at=0.48),
            dict(a="e", b="k", v=2, c="grey", l="goods", at=0.65)], SOF, w=2.0)),
    vo("c306", "The broker has the cash smuggled into Mexico and deposited. Then wires the dollars to exporters in New York and other American cities, to pay for goods. The goods are shipped to Colombia and sold for pesos. Everyone gets paid. The drug money has become a stack of invoices.",
       D("df_hsbc_sof", 17, "peso brokers then wire transferred the U.S. dollars to various exporters located in New York City"),
       M([[-88, 22, 13], [-86, 22, 15]], pins=[dict(ll=NYC, name="New York", sub="exporters", at=0.3), dict(ll=MEX, name="Mexico", at=0.1, side="l"), dict(ll=BOG, name="Colombia", sub="goods sold for pesos", at=0.6, red=True)],
         routes=[dict(pts=[MEX, [-90, 30], NYC], at=0.15, d=0.3), dict(pts=[NYC, [-72, 20], BOG], at=0.5, d=0.35, red=True)])),
    vo("c307", "In twenty oh eight, a federal task force in New York called El Dorado began tracing those wires. It found traffickers depositing hundreds of thousands of dollars in cash every day into HSBC Mexico accounts. In boxes built to fit the teller windows.",
       D("df_hsbc_sof", 17, "drug traffickers were depositing hundreds of thousands of dollars in bulk U.S. currency each day into HSBC Mexico accounts"),
       P("df_hsbc_cash1", [[1.25, 0.45, 0.5], [1.4, 0.45, 0.5]], label=REP, grade="cool")),
    vo("c308", "Because of its lax controls, the investigation found, HSBC Mexico was the preferred financial institution for drug cartels and money launderers.",
       Q("...because of its lax AML controls, HSBC Mexico was the preferred financial institution for drug cartels and money launderers.", "DOJ Statement of Facts, Dec. 2012 (¶ 51)"), tail=0.6),
    vo("c309", "The volumes told the same story. From twenty oh four to twenty oh seven, HSBC Mexico sent more than three billion dollars a year north through Banknotes. In twenty oh eight, more than four billion.",
       LINE("HSBC Mexico U.S.-dollar cash exports to HSBC Bank USA", [dict(name="HSBC Mexico", pts=[[2004, 3.0e9], [2005, 3.0e9], [2006, 3.0e9], [2007, 3.0e9], [2008, 4.1e9]], c="amber", area=True)],
            SOF + " · " + PSI, fmt=B, ymin=0, ymax=4.6e9, xticks=[2004, 2005, 2006, 2007, 2008], marks=[dict(x=2007.85, text="Nov. 2007 · central bank asks why", c="red", left=True)],
            sub="2004–2007: \"over $3 billion\" per year (minimum shown)")),
    vo("c310", "And it was out of all proportion to the bank's size. From January to September of twenty oh eight, HSBC Mexico repatriated three billion dollars. Thirty-six percent of the whole market. Banamex, the biggest bank in Mexico, sent one point three billion. Seventeen percent.",
       BARS("Share of U.S. dollars repatriated by Mexican banks · Jan.–Sept. 2008", [dict(l="HSBC Mexico · 5th-largest bank", v=36, hi=True, vt="36%  ·  $3.0B"), dict(l="Banamex · largest bank", v=17, vt="17%  ·  $1.3B"),
                                                                                    dict(l="All other banks", v=47, c="grey", vt="47% (remainder)")], PSI + " · HSBC email, Exhibit", fmt=PCT),
       D("df_hsbc_hear", 315, "which represented 36% of the market volume and double what the biggest bank in Mexico")),
    vo("c311", "The fifth-largest bank in the country was moving more than twice as many dollars as the largest.",
       SQ("U.S. dollars repatriated · Jan.–Sept. 2008", [dict(l="Banamex · largest bank in Mexico", v=1.3e9, c="grey"), dict(l="HSBC Mexico · fifth-largest", v=3.0e9)], PSI, fmt=B)),
    vo("c312", "The money was concentrated, too. In January twenty oh eight, three hundred and twelve customers accounted for about thirty-two percent of all the physical dollars deposited at the bank.",
       DOTS("HSBC Mexico physical U.S.-dollar deposits · January 2008", 100, 32, "of all physical dollar deposits came from just 312 customers", SOF, big="32%", cols=10, cell=44)),
    vo("c313", "Mexico noticed. In November twenty oh seven, the central bank, Banco de México, asked HSBC Mexico why its dollar exports were so much larger than its market share would suggest.",
       P("df_hsbc_banxico", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.45]], loc="Banco de México · Mexico City"),
       D("df_hsbc_sof", 13, "significantly larger than its market share would suggest")),
    vo("c314", "In February twenty oh eight, the head of HSBC Mexico was called in by the national banking regulator and the financial intelligence unit. Law enforcement in both countries, he was told, feared the dollars were drug money.",
       D("df_hsbc_sof", 13, "might represent drug trafficking proceeds"),
       P("df_hsbc_reforma", [[1.0, 0.5, 0.4], [1.14, 0.5, 0.3]], grade="cool")),
    vo("c315", "And he was told something else. Mexican law enforcement had a recording of a drug lord saying that HSBC Mexico was the place to launder money.",
       D("df_hsbc_sof", 13, "recording of a Mexican drug lord saying that HSBC Mexico was the place to launder money", z=(1.5, 1.8)),
       T(["\"THE PLACE TO", "LAUNDER MONEY\""], sfx="boom_hit"), tail=0.8),
    vo("c316", "The warning went straight up to HSBC's group chief executive in London. And in twenty oh eight, HSBC Mexico shipped more physical dollars north than in any year before. More than four point one billion.",
       TX("Warnings, and what followed", ["Date", "Warning", "Outcome"],
          [["APR 2006", "FinCEN advisory on bulk cash", "CIRCULATED"], ["JUL 2006", "Banknotes affiliate monitoring", "STOPPED"], ["NOV 2007", "Banco de México asks why", "NO CHANGE"],
           ["FEB 2008", "regulators: \"drug proceeds\"", "ESCALATED"], ["2008", "record exports: $4.1 billion", "RECORD YEAR"]], SOF, widths=[0.8, 2, 1.2], hi=4, w=1.3)),
    vo("c317", "Then there were the accounts the bank itself had flagged for possible money laundering and approved for closure. Every year, more of them stayed open. Sixteen from twenty oh five. Three hundred and nine from twenty oh eight.",
       COLS("HSBC Mexico accounts approved for closure (suspected laundering), by year approved", [["2005", 16], ["2006", 130], ["2007", 172], ["2008", 309, "red"]], SOF, hiFrom=0, w=1.3)),
    vo("c318", "In December twenty oh eight, six hundred and seventy-five of them were still waiting to be closed. All of them remained open into twenty oh nine, still moving money.",
       COUNT(675, "accounts pending closure for suspected money laundering — all still open into 2009", SOF, kicker="December 2008", c="red")),
    vo("c319", "Back in July twenty oh seven, a senior group compliance officer had warned HSBC Mexico in writing. We have seen this movie before, the email said, and it ends badly.",
       Q("We have seen this movie before, and it ends badly.", "Senior HSBC Group compliance officer, July 2007 · as quoted in the DOJ Statement of Facts")),
    vo("c320", "Only in November twenty oh eight, after Mexico's regulator took its concerns straight to the group chief executive, did HSBC Mexico stop accepting U.S. dollar cash at its branches. It was the first bank in Mexico to do so.",
       D("df_hsbc_sof", 14, "HSBC Mexico stopped accepting physical U.S. dollar deposits at its branches"),
       P("df_hsbc_reformanight", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.48]], grade="night")),
    vo("c321", "By then, regulators in Washington were starting to look at the American side. What they found took the Senate more than a million documents to piece together.",
       P("df_hsbc_capitol", [[1.04, 0.5, 0.5], [1.14, 0.5, 0.48]], grade="cool"), tail=1.2),

    # ================= CHAPTER 4 · THE HEARING =================
    card("Chapter Four", "The Hearing", id="ch4"),
    vo("c401", "In September twenty ten, the Office of the Comptroller of the Currency, the bank's main federal regulator, sent HSBC USA a thirty-one page letter listing its failures. In October it issued a cease and desist order.",
       D("df_hsbc_hear", 15, "In September 2010, the OCC issued a supervisory letter, 31 pages long"),
       T(["SEPTEMBER 2010 · 31-PAGE SUPERVISORY LETTER", "OCTOBER 6, 2010 · CEASE AND DESIST ORDER"], left=True)),
    vo("c402", "Near the top of the list was a backlog. More than seventeen thousand alerts about possibly suspicious activity that no one had reviewed.",
       COUNT(17000, "alerts of possible suspicious activity left unreviewed in HSBC Bank USA's monitoring system, early 2010", PSI, kicker="Unreviewed", c="red"), tail=0.4),
    vo("c404", "The regulator's list went on. Sixty trillion dollars a year in wire activity left unmonitored. Fifteen billion dollars in bulk cash from its affiliates, unchecked. And no due diligence at all on HSBC's own foreign banks before opening accounts for them.",
       TX("What the OCC found · supervisory letter, Sept. 2010", ["Finding", "Scale", "Status"],
          [["Alerts not reviewed", "17,000+", "BACKLOG"], ["Wire activity, \"lower-risk\" countries", "$60 trillion / year", "NOT MONITORED"],
           ["Bulk cash from affiliates, 2006–09", "$15 billion+", "NOT MONITORED"], ["Due diligence on HSBC affiliates", "80+ affiliates", "FAILED"]], PSI, widths=[2, 1.3, 1.1], hi=1, w=1.4)),
    vo("c406", "The Senate's Permanent Subcommittee on Investigations took up the case. Its investigators reviewed more than one point four million documents and interviewed HSBC officials around the world.",
       P("df_hsbc_dirksen", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="U.S. Senate · Dirksen Office Building"),
       D("df_hsbc_hear", 15, "more than 1.4 million documents")),
    vo("c407", "On July seventeenth, twenty twelve, the subcommittee held its hearing. The chairman, Senator Carl Levin of Michigan, opened with the numbers.",
       P("df_hsbc_levin", [[1.0, 0.5, 0.3], [1.1, 0.5, 0.28]], fit="print", lt=["Sen. Carl Levin", "Chairman, Permanent Subcommittee on Investigations"]),
       T(["JULY 17, 2012", "WASHINGTON"])),
    vo("c408", "Over two years, from two thousand seven to two thousand eight, he said, HSBC Mexico shipped seven billion dollars in physical U.S. dollars to HSBC's American bank. That was more than any other Mexican bank, even one twice its size.",
       D("df_hsbc_hear", 16, "Over 2 years, from 2007 to 2008, HBMX shipped $7 billion in", "physical U.S. dollars to HBUS. That was more than any other", "Mexican bank, even one twice HBMX", z=(1.6, 1.9), d=0.7), w=1.4),
    vo("c409", "The report went beyond Mexico. From two thousand one to two thousand seven, HSBC affiliates sent nearly twenty-five thousand transactions involving Iran through U.S. accounts. In eighty-five percent, an outside auditor found, the link to Iran was hidden.",
       DOTS("Iran-related transactions sent by HSBC affiliates through U.S. accounts, 2001–2007", 100, 85, "concealed any link to Iran. Nearly 25,000 transactions worth over $19 billion.", HEAR + " (Levin statement)", big="85%", cols=10, cell=44),
       D("df_hsbc_hear", 17, "nearly 25,000 transactions in")),
    vo("c410", "Then HSBC's head of group compliance, David Bagley, testified. He had held the job since two thousand two. HSBC, he told the senators, had fallen short of its own expectations and those of its regulators.",
       D("df_hsbc_hear", 33, "HSBC has fallen short of our own expectations and the ex", z=(1.5, 1.75)),
       P("df_hsbc_dirksen", [[1.25, 0.5, 0.5], [1.4, 0.5, 0.5]], grade="cool")),
    vo("c411", "At the end of his statement, he said this. I recommended to the group that now is the appropriate time, for me and for the bank, for someone new to serve as the head of group compliance. He was stepping down, at the witness table.",
       D("df_hsbc_hear", 34, "is the appropriate time, for me and for the bank, for someone new", "to serve as the head of Group Compliance", z=(1.6, 1.85)),
       Q("...now is the appropriate time, for me and for the bank, for someone new to serve as the head of Group Compliance.", "David Bagley, HSBC head of group compliance · Senate PSI testimony, July 17, 2012"), tail=0.8),
    vo("c412", "Five months later, on December eleventh, twenty twelve, the Justice Department announced the outcome.",
       T(["DECEMBER 11, 2012", "U.S. DEPARTMENT OF JUSTICE"]), P("df_hsbc_dojsign", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.5]])),
    vo("c413", "In Brooklyn, prosecutors filed four criminal counts. Two under the Bank Secrecy Act. Two under U.S. sanctions laws. HSBC accepted responsibility, and agreed to forfeit one point two five six billion dollars.",
       D("df_hsbc_dpa", 1),
       T(["4 FELONY COUNTS", "BANK SECRECY ACT × 2 · IEEPA · TWEA"], left=True, sfx="tick")),
    vo("c414", "Add the regulators. Five hundred million dollars to the O.C.C. One hundred and sixty-five million to the Federal Reserve. In total, one point nine two billion dollars.",
       COLS("HSBC's December 2012 settlement · $1.921 billion", [["DOJ forfeiture", 1.256e9, "amber", "$1.256B"], ["OCC penalty", 0.5e9, "grey", "$500M"], ["Federal Reserve", 0.165e9, "grey", "$165M"]], "DOJ press release, Dec. 11, 2012",
            fmt=B, note="OFAC $375M AND FINCEN $500M SATISFIED BY THESE")),
    vo("c415", "The U.S. Attorney in Brooklyn, Loretta Lynch, called it the largest penalty in any Bank Secrecy Act prosecution to date. The head of the Criminal Division, Lanny Breuer, called the record of dysfunction at HSBC astonishing.",
       P("df_hsbc_lynch", [[1.0, 0.5, 0.3], [1.1, 0.5, 0.28]], fit="print", lt=["Loretta Lynch", "U.S. Attorney, Eastern District of New York, 2012"]),
       Q("The record of dysfunction that prevailed at HSBC for many years was astonishing.", "Lanny Breuer, Assistant Attorney General · Dec. 11, 2012")),
    vo("c416", "But it was a deferred prosecution. If HSBC kept its promises for five years, the charges would be dropped. A monitor would watch the bank. The top executives would have part of their bonuses deferred.",
       D("df_hsbc_dpa", 2),
       T(["DEFERRED PROSECUTION · 5 YEARS", "INDEPENDENT MONITOR", "CHARGES DROPPED IF IT COMPLIES"], left=True)),
    vo("c417", "Was it a big number? In twenty twelve, HSBC reported a profit before tax of twenty point six billion dollars. The penalty came to about nine percent of that. Less than five weeks of profit.",
       CMP("The penalty vs. one year of HSBC profit", dict(l="Settlement, Dec. 2012", v=1.921e9, c="red"), dict(l="HSBC profit before tax, 2012", v=20.649e9, c="amber"), "HSBC Annual Report 2012 · DOJ", fmt=B, verdict="≈ 4.8 WEEKS OF PROFIT")),
    vo("c418", "And profits barely moved. Nineteen billion in twenty ten. Twenty-one point nine in twenty eleven. Twenty point six in the year of the settlement.",
       LINE("HSBC reported profit before tax", [dict(name="HSBC", pts=[[2010, 19.037e9], [2011, 21.872e9], [2012, 20.649e9]], c="amber", area=True)], "HSBC Annual Report 2012", fmt=B, ymin=0, ymax=25e9,
            xticks=[2010, 2011, 2012], marks=[dict(x=2011.95, text="Dec. 2012 · $1.92B settlement", c="red", left=True)])),
    vo("c419", "The bank kept its American charter. It kept its American customers. And not one HSBC employee was charged.",
       P("df_hsbc_canaryskyline", [[1.04, 0.5, 0.5], [1.16, 0.55, 0.5]])),
    vo("c420", "For a while it was the largest penalty of its kind. It has since been passed. Danske Bank, two billion dollars. TD Bank, about three billion. The crypto exchange Binance, four point three billion.",
       BARS("Largest U.S. money-laundering-related resolutions, selected", [dict(l="Binance · 2023", v=4.3e9, c="grey"), dict(l="TD Bank · 2024", v=3.0e9, c="grey", vt="≈ $3.0 billion"),
                                                                       dict(l="Danske Bank · 2022", v=2.0e9, c="grey"), dict(l="HSBC · 2012", v=1.921e9, hi=True), dict(l="Wachovia · 2010", v=0.16e9, c="grey", vt="$160 million")],
            "DOJ press releases 2010–2024", fmt=B, note="TOTALS INCL. REGULATORS WHERE ANNOUNCED")),
    vo("c421", "But the number was never the real question. The real question was the one nobody in Washington wanted to answer in public. Why not a criminal trial?",
       BLACK(), T(["WHY NOT A TRIAL?"], sfx="boom1_far"), tail=1.2),

    # ================= CHAPTER 5 · THE DECISION =================
    card("Chapter Five", "The Decision", id="ch5"),
    vo("c501", "In twenty sixteen, the Republican staff of the House Financial Services Committee published a report. It was built on Treasury Department emails the committee had subpoenaed. Its title was Too Big to Jail.",
       D("df_hsbc_tbtj", 1, "TOO BIG TO JAIL", z=(1.2, 1.35)),
       D("df_hsbc_tbtj", 7, "overruled an internal recommendation")),
    vo("c502", "According to those emails, the Justice Department's own money laundering section had recommended in September twenty twelve that HSBC be made to plead guilty.",
       D("df_hsbc_tbtj", 19, "AFMLS’s internal recommendation to ask the bank [to] plead guilty")),
    vo("c503", "On September tenth, Britain's finance minister, George Osborne, wrote to the Federal Reserve chairman, Ben Bernanke, with a copy to Treasury Secretary Timothy Geithner. Prosecuting a bank like HSBC, he warned, could lead to contagion, with very serious implications for financial stability in Europe and Asia.",
       M([[-40, 46, 8], [-38, 46, 9]], pins=[dict(ll=LON, name="London", sub="Chancellor Osborne", at=0.1), dict(ll=WAS, name="Washington", sub="Fed · Treasury", at=0.55, red=True, side="l")],
         routes=[dict(pts=[LON, [-38, 55], WAS], at=0.15, d=0.4)], sfx="whoosh"),
       D("df_hsbc_tbtj", 20, "could lead to [financial] contagion")),
    vo("c504", "On a call the next day, Britain's bank regulator, the F.S.A., called HSBC the second most systemically important bank in the world. Even the threat of losing its U.S. charter, they said, could result in a global financial disaster.",
       D("df_hsbc_tbtj", 21, "second most systemically important bank in the world", "even the threat of a charter revocation could result in a global financial disaster"),
       Q("...even the threat of a charter revocation could result in a global financial disaster.", "UK FSA view, as summarized in a Treasury email, Sept. 11, 2012 · " + TBTJ)),
    vo("c505", "The fear was specific. A guilty plea could force a hearing on revoking the bank's American charter. Without it, HSBC could not clear dollars.",
       D("df_hsbc_tbtj", 21, "revoking the bank’s U.S. charter")),
    vo("c506", "On November seventh, twenty twelve, HSBC executives met the Justice Department in Washington. According to a Treasury email, Attorney General Eric Holder himself made an appearance. The bank was offered a deferred prosecution agreement. Take it or leave it.",
       P("df_hsbc_holder", [[1.0, 0.5, 0.3], [1.1, 0.5, 0.28]], fit="print", lt=["Eric Holder", "U.S. Attorney General, 2009–2015"]),
       D("df_hsbc_tbtj", 23, "AG Holder himself put in an appearance", "The bank was offered a DPA")),
    vo("c507", "A Treasury summary the next morning said why a guilty plea had been dropped. It was likely to have serious collateral consequences for the bank, including a hearing on revoking its U.S. charter.",
       D("df_hsbc_tbtj", 23, "a guilty plea or conviction was likely to have serious collateral consequences for the bank")),
    vo("c508", "Three months after the deal, Holder told the Senate. I am concerned that the size of some of these institutions becomes so large that it does become difficult for us to prosecute them.",
       Q("I am concerned that the size of some of these institutions becomes so large that it does become difficult for us to prosecute them...", "Eric Holder, Attorney General · Senate Judiciary Committee, March 6, 2013", w=1.2),
       D("df_hsbc_tbtj", 14, "negative impact on the national economy, perhaps even the world economy")),
    vo("c509", "Two months later, he took it back. Banks are not too big to jail, he told the House. The Justice Department has said a bank's size was never the deciding factor. The committee's staff concluded the emails told a different story.",
       Q("Banks are not too big to jail.", "Eric Holder · House Judiciary Committee, May 15, 2013"),
       D("df_hsbc_tbtj", 24, "serious collateral consequences")),
    vo("c510", "Something did change. In June twenty ten, Mexico's finance ministry announced limits on U.S. dollar cash at its banks. Four thousand dollars a month for an account holder. Three hundred a day for anyone else. Most businesses, none at all, outside the border and tourist zones.",
       SPLIT("df_hsbc_reformasky", "Mexico caps U.S. dollar cash · June 15, 2010", [dict(l="Individual account holder", v=4000, fmt={"pre": "$", "post": " / month"}), dict(l="Individual, no account", v=300, fmt={"pre": "$", "post": " / day"}),
                                                                                  dict(l="Businesses (border & tourist zones only)", v=7000, fmt={"pre": "$", "post": " / month"})], src2="FinCEN advisory FIN-2010-A007"),
       D("df_hsbc_fin2010", 1, "June 15, 2010")),
    vo("c511", "The flow north collapsed. In twenty oh nine, Mexican banks exported an average of two point seven billion dollars in cash every quarter. By twenty twelve, nine hundred and ninety million. A drop of sixty-three percent.",
       CMP("U.S. cash exported by Mexican banks · quarterly average", dict(l="2009", v=2.7e9, c="amber"), dict(l="2012", v=0.99e9, c="grey", vt="$990 million"), "FinCEN FIN-2013-A007 (citing Mexico's CNBV)", fmt=B, verdict="−63%"),
       D("df_hsbc_fin2013", 2, "This represents a 63 percent reduction")),
    vo("c512", "HSBC's American bank had already walked away from the business. In June twenty ten it closed its global Banknotes offices in New York, London, Hong Kong and Singapore.",
       M([[10, 30, 6], [20, 30, 6.5]], pins=[dict(ll=NYC, name="New York", at=0.1, red=True), dict(ll=LON, name="London", at=0.25, red=True), dict(ll=HKG, name="Hong Kong", at=0.4, red=True), dict(ll=[103.85, 1.29], name="Singapore", at=0.55, red=True)]),
       D("df_hsbc_hear", 205, "In June 2010, however, HBUS exited the wholesale U.S. banknotes line of business")),
    vo("c513", "The deferred prosecution agreement ran its five years. In December twenty seventeen, the Justice Department agreed to let it end. HSBC said it had met its commitments.",
       T(["DECEMBER 2012 → DECEMBER 2017", "AGREEMENT ENDS · CHARGES DROPPED"]),
       P("df_hsbc_canarynight", [[1.15, 0.5, 0.5], [1.3, 0.5, 0.45]], grade="night")),
    vo("c514", "In twenty twenty, reporters published the FinCEN Files: leaked suspicious activity reports that banks had filed with the U.S. Treasury.",
       T(["SEPTEMBER 2020", "THE FINCEN FILES · ICIJ / BUZZFEED NEWS"])),
    vo("c515", "Their reporting found that from twenty thirteen to twenty seventeen, while HSBC was still under the agreement, sixteen shell companies moved nearly one and a half billion dollars through HSBC in Hong Kong. A suspicious activity report is not proof of a crime. HSBC said it was a much safer institution than in twenty twelve.",
       M([[110, 25, 30], [114.16, 22.3, 120]], pins=[dict(ll=HKG, name="Hong Kong", sub="16 shell companies · ≈ $1.5B · 2013–17", at=0.4, red=True)], sfx="whoosh"),
       S("moved through HSBC Hong Kong by 16 shell companies, 2013–2017, per ICIJ reporting on leaked SARs", n=1.5, pre="$", post=" billion", srcl="ICIJ / BuzzFeed News, FinCEN Files, Sept. 2020")),
    vo("c516", "As for the people. The Senate laid out the decisions in detail. The bank clawed back some bonuses. But no individual at HSBC was charged in the case.",
       T(["BONUSES CLAWED BACK OR DEFERRED", "INDIVIDUALS CHARGED: 0"], left=True)),
    vo("c517", "Seven billion dollars in cash in two years. Eight hundred and eighty-one million in drug money admitted. One point nine two billion paid, out of twenty point six billion in profit. And the bank, judged too important to put on trial.",
       SQ("The case in three squares", [dict(l="Drug proceeds admitted", v=0.881e9, c="red"), dict(l="Settlement paid", v=1.921e9, c="amber"), dict(l="HSBC profit before tax, 2012", v=20.649e9, c="grey")],
          "DOJ · HSBC Annual Report 2012", fmt=B), w=1.2),
    vo("c518", "Somewhere in Mexico, someone once stood at a bank counter, measured a teller's window, and built a box to fit it. The box worked. The bank's systems were never built to see it.",
       D("df_hsbc_sof", 17, "specially shaped boxes that fit the precise dimensions of the", z=(1.6, 1.9)),
       P("df_hsbc_cash1", [[1.0, 0.5, 0.5], [1.25, 0.5, 0.5]], label=REP, grade="cool"), tail=2.5),
] + end_cards(TITLE, ["Documents quoted: DOJ Deferred Prosecution Agreement and Statement of Facts (Dec. 2012) · U.S. Senate PSI report and hearing record (July 2012) · House Financial Services Committee staff report (July 2016) · FinCEN advisories",
                      "Photographs: Wikimedia Commons contributors (CC BY / CC BY-SA) and U.S. Customs and Border Protection (public domain)",
                      "Music: Kevin MacLeod (incompetech.com), CC BY 3.0 · Sources for every figure are listed in the description"])

MUSIC = [
    dict(at="open", until="o03", src="mu_drone_d", vol=0.48, fin=30),
    dict(at="o03", until="dfopen", src="mu_dark_fog", vol=0.26, fin=20),
    dict(at="dfopen", until="title", src="mu_long_note_two", vol=0.3, fin=10),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="c101", until="c109", src="mu_echoes_of_time", vol=0.24),
    dict(at="c109", until="ch2", src="mu_interloper", vol=0.24),
    dict(at="c201", until="c208", src="mu_ossuary_air", vol=0.24),
    dict(at="c208", until="ch3", src="mu_dark_walk", vol=0.24),
    dict(at="c301", until="c309", src="mu_gathering_darkness", vol=0.25),
    dict(at="c309", until="ch4", src="mu_phantom_from_space", vol=0.24),
    dict(at="c401", until="c410", src="mu_long_note_three", vol=0.25),
    dict(at="c410", until="ch5", src="mu_darkest_child", vol=0.24),
    dict(at="c501", until="c510", src="mu_ossuary_turn", vol=0.24),
    dict(at="c510", until="c517", src="mu_drone_d", vol=0.3),
    dict(at="c517", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="o06", src="subhum", vol=0.22), dict(at="c315", src="subhum", vol=0.24), dict(at="c421", src="subhum", vol=0.22)]

if __name__ == "__main__":
    write(FID, TITLE, FILE_NO, SEQ, MUSIC, SFX, here=__file__)
    vos = [b for b in SEQ if b["t"] == "vo"]
    kinds = [s["k"] for b in SEQ for s in b.get("shots", [])]
    df = [k for k in kinds if k in ("bars", "cols", "line", "counter", "flow", "compare", "squares", "tx", "dots", "split")]
    from collections import Counter
    print("charts", len(df), dict(Counter(df)), "maps", kinds.count("map"))
