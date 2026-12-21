"""THE DATA FILES · FILE 07 — THE WEEK THE BANKS WENT DARK. Bangladesh, December 2026: state systems breached, at least 17
banks dim their digital services, money leaves accounts without a code. Ten years after the 2016 Bangladesh Bank heist,
and in the same weeks banks from Paris to Pune to Seoul are probed by machines.
  python src/usdoc/films/df-bankdark.py && python scripts/df_make.py df-bankdark --check
Facts and sources: df-bankdark.facts.md · media licences: work/datafiles/meta/df-bankdark.json (df_laz_* reused from df-lazarus)
DEVELOPING STORY, pinned to Dec. 21, 2026. No attacker identified for the 2026 Bangladesh events: nothing is attributed to
any state or group. Victims are not named. No bank logos as the main image, no news-agency photos or footage.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from df_common import *

FID, TITLE, FILE_NO = "df-bankdark", "BANKS WENT DARK", "07"
RAW = ROOT / "work/usdoc/raw"

DS = "The Daily Star, Dec. 20–21, 2026"
BDN = "bdnews24.com, Dec. 20, 2026"
BIBM = "BIBM survey of 34 banks (Nov. 2026), via The Daily Star"
RTR = "Reuters, 2016"
CPLs = "FBI affidavit, U.S. v. Park Jin Hyok (2018)"
RFB = "Reuters factbox, Dec. 14, 2026"
ARK = "Reuters / franceinfo, Dec. 19–20, 2026"
BOM = "Pune Police via PTI, Dec. 20, 2026"
SCB = "Bloomberg via Insurance Journal, Dec. 7, 2026"
WSJ = "Wall Street Journal report, Dec. 2026"
GIB = "Group-IB, \"Heist on Autopilot\", Dec. 10, 2026"
TK = {"pre": "Tk "}
Mn = {"pre": "$", "unit": "M"}
Mn1 = {"pre": "$", "unit": "M", "dec": 1}
CR = {"df_laz_complaint": "U.S. Department of Justice · FBI affidavit, U.S. v. Park Jin Hyok (2018)"}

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
    """REVEAL on a typed transcription page: bar over one line peels, highlighter, stamp"""
    hl = [dict(line=i, at=round(peel + 0.1 + j * 0.1, 3), d=0.15) for j, i in enumerate([red_line] + (hl_lines or []))]
    if ink: k["ink"] = ink
    return REVEAL(w=w, head=head, lines=lines, red=[dict(line=red_line, peel=peel)], hl=hl,
                  kb=k.pop("kb", [[1.0, 0.5, 0.45], [1.14, 0.5, 0.5]]), **k)

# places [lon, lat]
DHAKA, NYC, MNL, CMB = [90.41, 23.81], [-74.01, 40.71], [121.02, 14.55], [79.86, 6.93]
BREST, PARIS, PUNE, MUM = [-4.40, 48.40], [2.35, 48.86], [73.86, 18.52], [72.88, 19.08]
SEOUL, MELB, HK, SGP = [126.98, 37.57], [144.95, -37.82], [114.16, 22.28], [103.82, 1.35]
KHI, NBO, LOS, MUC, TYO = [67.01, 24.86], [36.82, -1.29], [3.38, 6.52], [11.58, 48.14], [139.69, 35.69]
BUSAN = [129.07, 35.18]

SEQ = [
    # ================= COLD OPEN =================
    hold(3.0, S("left one bank account in Dhaka in about five minutes · Dec. 19, 2026 (reported)", n=1000000, pre="Tk ", srcl="bdnews24.com · The Daily Star reports Tk 9 lakh", red=True), id="open", chapter="Cold open: Dhaka, 9:25 p.m."),
    vo("o01", "Five minutes. About ten lakh taka. And no code ever arrived.",
       P("df_bdk_phone3", [[1.1, 0.55, 0.5], [1.3, 0.6, 0.45]], label=REP, grade="night")),
    vo("o02", "Saturday night, December nineteenth, twenty twenty-six. Dhaka. At nine twenty-five, a phone lights up with a bank alert. Money has left an account. Then a second alert. A third. By nine thirty, there are five.",
       T(["SATURDAY, DECEMBER 19, 2026", "DHAKA · 9:25 P.M."], sfx="tick"),
       DOTS("Bank alerts received · 9:25 to 9:30 p.m.", 5, 5, "alert messages in five minutes, the account holder says. No one-time password reached his phone.", BDN, big="5", cols=5, cell=130, c="red")),
    vo("o03", "The account belongs to a newspaper editor, at the state-owned Bangladesh Development Bank. He says he never approved those transfers, and the one-time password that should have protected them never reached his phone.",
       P("df_laz_dhaka_night", [[1.05, 0.5, 0.5], [1.2, 0.55, 0.5]], grade="night", loc="Dhaka · Bangladesh")),
    vo("o04", "He was not the only one. That same week, at least seventeen banks in Bangladesh switched off, restricted, or warned about their online services. The country's biggest state bank cut its link to SWIFT, the network banks use to send money across borders.",
       COUNT(17, "banks in Bangladesh suspended, restricted or warned of disruption to digital services, Dec. 2026", DS, kicker="At least", c="red"),
       P("df_bdk_motijheel1", [[1.04, 0.5, 0.5], [1.18, 0.55, 0.45]], grade="cool", loc="Motijheel · Dhaka's banking district")),
    vo("o05", "Ten years ago, in the same city, the same network was used to steal eighty-one million dollars from the central bank. So who is inside the banks this time? And why, in the very same weeks, were banks from Paris to Pune to Seoul going dark too?",
       P("df_laz_bb1", [[1.04, 0.5, 0.45], [1.2, 0.5, 0.4]], grade="night", loc="Bangladesh Bank · Motijheel, Dhaka"), tail=0.8),
    hold(5.5, OPEN("Bangladesh Banks Went Dark: The Numbers"), id="dfopen"),
    vo("o06", "This is a story that is still unfolding. Everything here is as of December twenty-first, twenty twenty-six. Every number on screen has a source, and anything that is not confirmed is marked as such.",
       T(["DEVELOPING STORY", "AS OF DECEMBER 21, 2026"]),
       P("df_bdk_motijheel3", [[1.04, 0.5, 0.5], [1.16, 0.45, 0.5]], grade="cool")),
    title_card(TITLE, "Bangladesh, December 2026, and a world of banks under attack"),

    # ================= CHAPTER 1 · TEN YEARS AGO =================
    card("Chapter One", "Ten Years Ago", id="ch1"),
    vo("c101", "To understand why Bangladesh's banks reach for the off switch so fast, go back to February twenty sixteen.",
       T(["THURSDAY, FEBRUARY 4, 2016", "BANGLADESH BANK · DHAKA"])),
    vo("c102", "Over one night, thirty-five payment orders left Bangladesh Bank over SWIFT, addressed to its dollar account at the Federal Reserve Bank of New York. Together they asked for nine hundred and fifty-one million dollars.",
       M([[40, 30, 6.5], [10, 33, 5.8]], routes=[dict(pts=[DHAKA, [45, 42], NYC], at=0.15, d=0.6, red=True)],
         pins=[dict(ll=DHAKA, name="Dhaka", sub="Bangladesh Bank", at=0.05, red=True), dict(ll=NYC, name="New York", sub="Federal Reserve Bank", at=0.6, side="l")], sfx="whoosh"),
       COUNT(951e6, "requested in 35 SWIFT payment orders · Feb. 4, 2016", RTR, fmt=Mn, kicker="Bangladesh Bank · one night", c="red")),
    vo("c103", "The intruders had been inside for a year. The F.B.I. later wrote that they could craft, authenticate and send SWIFT messages that looked as if they came from the bank itself.",
       D("df_laz_complaint", 61, "craft, authenticate, and send SWIFT messages", z=(1.5, 1.75)),
       P("df_laz_server1", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], label=REP, grade="cool")),
    vo("c104", "Five orders went through. A hundred and one million dollars. Thirty were held, after staff in New York noticed something odd. One payment was going to a bank branch on Jupiter Street in Manila, and Jupiter was also the name of a tanker under U.S. sanctions.",
       DOTS("Orders paid out of 35 · Feb. 2016", 35, 5, "orders paid by the New York Fed · $101 million", RTR, cols=7, cell=58, big="5", c="red")),
    vo("c104b", "The timing was chosen with care. Thursday night in Dhaka was Thursday morning in New York. Friday and Saturday are the weekend in Bangladesh. Monday was a holiday in Manila. And inside the bank, the printer that should have spat out confirmations stayed empty. The intruders had planted their own program to stop it.",
       SPLIT("df_laz_bb_gate", "Why that weekend · 2016", [dict(l="Thursday, Feb. 4", vt="orders sent, Dhaka night"), dict(l="Friday–Saturday", vt="weekend in Bangladesh"), dict(l="Saturday–Sunday", vt="weekend in New York"),
             dict(l="Monday, Feb. 8", vt="Lunar New Year, Manila"), dict(l="SWIFT printer", vt="silenced by malware", c="red")], src2=RTR + " · " + CPLs)),
    vo("c105", "Twenty million to Sri Lanka was stopped because the hackers misspelled the word foundation. That left eighty-one million dollars, in four accounts opened in Manila under fake names.",
       CMP("What the orders asked for, and what got away", dict(l="Requested", v=951e6, sub="35 orders", c="grey"), dict(l="Lost via Manila", v=81e6, sub="4 fake-name accounts", c="red"), RTR + " · " + CPLs, fmt=Mn, note="≈ 1 DOLLAR IN 12 GOT AWAY"),
       P("df_laz_makati", [[1.04, 0.5, 0.5], [1.16, 0.55, 0.5]], loc="Makati City · Manila")),
    vo("c106", "From there, the money moved through a remittance business and into casinos, where cash becomes chips, and chips leave little paper trail.",
       FLOW("Where the $81 million went · 2016", [dict(id="fed", l="NY Fed", sub="Bangladesh account", x=0.0, y=0.5), dict(id="rcbc", l="Manila bank", sub="4 fake-name accounts", x=0.3, y=0.5, c="red", at=0.12),
             dict(id="fx", l="Remittance firm", sub="dollars → pesos", x=0.58, y=0.5, at=0.3), dict(id="cas", l="Manila casinos", sub="≈ $63M (testimony)", x=0.92, y=0.2, c="red", at=0.48),
             dict(id="un", l="Unaccounted", sub="≈ $17M (disputed)", x=0.92, y=0.82, c="grey", at=0.56)],
            [dict(a="fed", b="rcbc", v=81, l="$81M", at=0.05, d=0.12, c="red"), dict(a="rcbc", b="fx", v=81, at=0.25, d=0.12), dict(a="fx", b="cas", v=63, l="$63M", at=0.42, d=0.14, c="red"), dict(a="fx", b="un", v=17, at=0.52, d=0.12)],
            CPLs + " · Philippine Senate testimony, as reported", w=1.5)),
    vo("c107", "About fifteen million dollars came back. Most of it never did. The F.B.I. called it the largest successful cyber-theft from a financial institution to date.",
       RV("df_laz_complaint", 7, "the largest successful cyber-theft from a financial institution to", ink={"text": "$81 MILLION", "at": 0.66, "x": 0.62, "y": 0.62}, peel=0.25),
       SPLIT("df_laz_bb2", "The 2016 Bangladesh Bank heist", [dict(l="Requested", v=951e6, fmt=Mn, count=False), dict(l="Paid out by the Fed", v=101e6, fmt=Mn, count=False),
             dict(l="Lost via Manila", v=81e6, fmt=Mn, c="red"), dict(l="Recovered (reported, 2025)", v=15e6, fmt=Mn)], src2=CPLs + " · Reuters · Financial Express")),
    vo("c108", "U.S. prosecutors later charged a North Korean programmer over that heist. He has never been tried. North Korea denies it. That attribution belongs to twenty sixteen only. For what happened in Dhaka this December, no one has named an attacker.",
       T(["2016: CHARGED BY U.S. PROSECUTORS · NOT TRIED", "2026: NO ATTACKER IDENTIFIED"], left=True), tail=0.6),
    vo("c109", "The lesson Dhaka took from twenty sixteen was simple. When something feels wrong, pull the plug first and count later. In twenty twenty-six, that is exactly what the banks did.",
       P("df_laz_bb_gate", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], loc="Bangladesh Bank · Dhaka")),
    vo("c110", "But this time, the first warning did not come from a bank, and it did not come from a printer. It came from the government's own cyber emergency team. And it was about the state itself.",
       P("df_bdk_agargaon", [[1.04, 0.5, 0.5], [1.18, 0.55, 0.45]], grade="cool", loc="Agargaon · Dhaka's government district"), tail=1.2),

    # ================= CHAPTER 2 · THE WARNING =================
    card("Chapter Two", "The Warning", id="ch2"),
    vo("c201", "In early December, the systems of the National Savings Directorate, which runs the country's savings certificates, went quiet. Operations were suspended from December sixth until two in the afternoon of December thirteenth.",
       TL([["Dec. 6", "National Savings Directorate suspended"], ["Dec. 13, 2 p.m.", "operations resume"]]),
       P("df_bdk_motijheel2", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], grade="cool")),
    vo("c202", "On December ninth, Bangladesh's government computer emergency response team issued an alert. After a joint forensic investigation with the Bangladesh Computer Council, it confirmed multi-stage intrusions into several state institutions.",
       RT(["BGD e-GOV CIRT · ALERT · DECEMBER 9, 2026", "as reported by The Daily Star · not the original document"],
          ["Joint forensic investigation with the Bangladesh Computer Council.", "Confirmed: multi-stage intrusions into several state institutions.", "Entry: internet-facing websites.", "Method: unpatched software flaws; weak or compromised passwords."],
          1, ink={"text": "CONFIRMED", "at": 0.66, "x": 0.6, "y": 0.78}, hl_lines=[3], tag="CIRT ALERT · AS REPORTED", w=1.4)),
    vo("c203", "How did they get in? Not through some exotic weapon. Through websites facing the internet. Through software that had not been patched. And through passwords that were weak, or already stolen.",
       TX("How the state systems were entered, per the alerts", ["Door", "What was wrong", "Status"],
          [["Public websites", "facing the internet", "BREACHED"], ["Software", "known flaws, unpatched", "BREACHED"], ["Passwords", "weak or compromised", "BREACHED"], ["Old systems", "outdated legacy technology", "FLAGGED DEC. 15"]],
          "BGD e-GOV CIRT alerts, Dec. 9 and 15, via The Daily Star", widths=[1.1, 1.7, 1.1], at=0.6),
       P("df_bdk_keys", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.55]], label=REP, grade="cool")),
    vo("c204", "A follow-up advisory on December fifteenth said the intrusions mostly used known flaws in outdated, legacy technology. Old doors, left unlocked.",
       T(["DECEMBER 15, 2026", "KNOWN FLAWS · LEGACY TECHNOLOGY"], sfx="tick")),
    vo("c205", "Officials went further. The head of the response team told bdnews twenty-four that A.I. agents had been used in attacks on the National Data Centre and other systems. That is their claim. It has not been independently verified.",
       Q("AI agents were used in attacks on the National Data Centre and other systems.", "Nazmul Khandaker, director, BGD e-GOV CIRT · as paraphrased by bdnews24.com, Dec. 20, 2026")),
    vo("c206", "This was not the first scare of the autumn. In October, after a global alert about critical flaws in a common web language, Bangladesh Bank took its own website offline for three days, as a precaution.",
       P("df_laz_bb1", [[1.05, 0.5, 0.45], [1.2, 0.45, 0.4]], grade="cool", loc="Bangladesh Bank · website offline ≈ 3 days, Oct. 2026"),
       T(["OCTOBER 2026", "BANGLADESH BANK WEBSITE OFFLINE · 3 DAYS", "\"A PRECAUTION\""], left=True)),
    vo("c207", "On December sixteenth, Sonali Bank received its own cybersecurity alert. Sonali is the country's largest state-owned bank. It has more than twelve hundred branches, and more than twenty million customers.",
       SPLIT("df_bdk_sonali", "Sonali Bank · December 2026", [dict(l="Branches", vt="1,235+"), dict(l="Customers", vt="20 million+ (2 crore)"), dict(l="Cyber alert", vt="December 16"), dict(l="Core banking, ATMs", vt="kept running"),
             dict(l="SWIFT, internet banking", vt="switched off", c="red")], src2=DS)),
    vo("c208", "It switched off SWIFT messaging, the bank's line to the rest of the world. It switched off internet banking. Its I.T. chief put it plainly.",
       M([[85, 24, 30], [90.3, 23.8, 120]], pins=[dict(ll=DHAKA, name="Dhaka", sub="Sonali Bank head office", at=0.3, red=True)], sfx="whoosh"),
       Q("For security reasons, we have shut down internet-based services.", "Mohammad Iqbal Kabir, IT chief, Sonali Bank · bdnews24.com")),
    vo("c208b", "That matters for a country like Bangladesh. SWIFT is how a bank sends and receives money across borders. Import payments. Export earnings. Money sent home by workers abroad. Sonali has not said how many international payments were held up while the link was down, so we can't put a number on it.",
       P("df_bdk_motijheel2", [[1.1, 0.45, 0.5], [1.25, 0.5, 0.5]], grade="cool", loc="Motijheel · Dhaka"),
       T(["INTERNATIONAL PAYMENTS HELD UP", "NUMBER NOT DISCLOSED"], sfx="tick")),
    vo("c209", "The next day, a bank letter suspended five domestic payment channels, until further notice. The real-time system for large transfers. The electronic funds network. The automated cheque clearing house. And two more.",
       TX("Sonali Bank · payment channels, from Dec. 17", ["Channel", "What it does", "Status"],
          [["RTGS", "real-time large transfers", "STOPPED"], ["BEFTN", "electronic funds transfer", "STOPPED"], ["BACH", "automated cheque clearing", "STOPPED"], ["RPS", "retail payments", "STOPPED"], ["SPG", "Sonali Payment Gateway", "STOPPED"]],
          DS + " · bank letter dated Dec. 17", widths=[0.8, 1.8, 0.9], at=0.6, w=1.3)),
    vo("c210", "The letter itself spoke of maintenance and modernisation of I.T. systems. The bank's managing director said customers' money was safe, and that Sonali had not been attacked. Other banks had been, he said. A source quoted by the Dhaka Tribune said some internal systems had been compromised. The two accounts do not match.",
       T(["SONALI'S MD: \"NOT ATTACKED\"", "SOURCE, PER DHAKA TRIBUNE: SOME INTERNAL SYSTEMS COMPROMISED"], left=True),
       P("df_bdk_sonali_hq", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="Sonali Bank head office · Motijheel (archive)")),
    vo("c211", "On the seventeenth and eighteenth, the response team warned of yet another campaign, hunting for working Microsoft three-sixty-five accounts at Bangladeshi organisations. The warnings were stacking up.",
       TL([["Dec. 9", "intrusions confirmed"], ["Dec. 15", "legacy flaws"], ["Dec. 16", "Sonali alert"], ["Dec. 17–18", "new campaign warning"]])),
    vo("c212", "Then, on Saturday night, the money started to move.",
       BLACK(sfx={"src": "boom1_far", "vol": 0.5}), tail=1.4),

    # ================= CHAPTER 3 · FIVE MINUTES =================
    card("Chapter Three", "Five Minutes", id="ch3"),
    vo("c301", "Back to that phone. Between nine twenty-five and nine thirty on Saturday night, five alerts. The editor told bdnews twenty-four he lost one million taka. The Daily Star reported nine lakh. Either way, roughly eight thousand dollars, gone in about five minutes.",
       SPLIT("df_bdk_phone", "One BDBL account", [dict(l="When", vt="Sat. 9:25–9:30 p.m."), dict(l="Alerts", v=5), dict(l="Amount (reports differ)", vt="Tk 9–10 lakh", c="red"), dict(l="One-time password", vt="never came, he says")], src2=BDN + " · " + DS, credit="Representative photo")),
    vo("c302", "Five transfers, in five minutes. That is the speed of an automated machine, not of a person at a counter. And the one thing that should have slowed it, a one-time password sent to the owner's phone, he says never came.",
       COLS("Five alerts, 9:25 to 9:30 p.m. (as the account holder reports)", [["Alert 1", 1, "red", "9:25"], ["Alert 2", 1, "red", "·"], ["Alert 3", 1, "red", "·"], ["Alert 4", 1, "red", "·"], ["Alert 5", 1, "red", "by 9:30"]],
            BDN, sub="exact time of alerts 2–4 not published")),
    vo("c302b", "How can a payment skip that code? In general, there are only a few ways. The code is intercepted on the customer's side, through a cloned SIM card, malware on the phone, or a trick that gets the owner to read it out. Or the check is skipped on the bank's side. In this case, nobody has said which. The bank is still investigating.",
       TX("How a one-time password can be bypassed · in general", ["Where", "How", "In this case"], [["Customer side", "SIM swap · phone malware · trickery", "NOT ESTABLISHED"], ["Bank side", "check skipped or tampered", "NOT ESTABLISHED"]],
          "General explanation · not a finding about BDBL", widths=[1.0, 1.8, 1.2], at=0.6)),
    vo("c303", "He complained in writing the next morning. He was not alone. The bank says money left three customers' accounts. Its deputy general manager put the total at nearly one point three million taka.",
       COLS("Money taken from BDBL accounts (reported)", [["Editor's account", 1000000, "red"], ["Two other accounts", 300000, "grey"], ["Total, per BDBL", 1300000, "amber"]],
            BDN, fmt=TK, sub="\"nearly Tk 1.3 million\" · another official: Tk 12–13 lakh")),
    vo("c304", "The bank froze the account that received the money, and blocked withdrawals. And it said something important. It was still investigating whether the breach began with the customers, or inside its own network.",
       FLOW("BDBL · what the bank has said (as of Dec. 21)", [dict(id="a", l="3 customer accounts", sub="≈ Tk 1.3M out", x=0.0, y=0.5, c="red"),
             dict(id="r", l="Receiving account", sub="FROZEN by BDBL", x=0.5, y=0.5, c="amber", at=0.2),
             dict(id="q1", l="Customer side?", sub="phones, links, apps", x=1.0, y=0.15, c="grey", at=0.45), dict(id="q2", l="Bank side?", sub="its own network", x=1.0, y=0.85, c="grey", at=0.55)],
            [dict(a="a", b="r", v=4, l="transfers", c="red", at=0.1), dict(a="r", b="q1", v=1, l="under investigation", c="grey", at=0.45, dots=False), dict(a="r", b="q2", v=1, l="under investigation", c="grey", at=0.55, dots=False)], BDN, w=1.3)),
    vo("c305", "An official there summed it up this way.",
       Q("There was a bit of a problem. Our IT team says it has largely been resolved.", "Mohammad Mannan Hossain, deputy general manager, BDBL · bdnews24.com"), tail=0.6),
    vo("c306", "At Islami Bank, the country's largest private bank, online banking was closed for several days. Local reports said some customers complained of money moving without their say. The bank says no. Its acting managing director said staff had beaten back an attempt to hack its website.",
       Q("We have not been affected. Our IT team has strengthened protection and remains on alert round the clock.", "Md Altaf Hossain, acting managing director, Islami Bank · bdnews24.com"),
       T(["ISLAMI BANK CUSTOMER COMPLAINTS", "REPORTED · NUMBER UNCONFIRMED"], sfx="tick")),
    vo("c307", "Then, on Sunday night, the announcements came, most of them on Facebook. One bank after another. By the Daily Star's count, at least seventeen banks suspended, restricted, or warned about digital services.",
       P("df_bdk_phone2", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], label=REP, grade="night"),
       BARS("What some banks switched off · Dec. 20, 2026", [dict(l="BRAC Bank", v=3, vt="ALL DIGITAL", c="red"), dict(l="UCB", v=3, vt="ALL DIGITAL", c="red"), dict(l="City Bank", v=2.4, vt="APPS, WEB", c="red"),
            dict(l="Prime Bank", v=2, vt="APPS"), dict(l="Bank Asia", v=2, vt="APP"), dict(l="Rupali Bank", v=1, vt="LIMITED", c="grey")], DS, note="ATMs AND CARD PAYMENTS MOSTLY KEPT RUNNING")),
    vo("c307b", "Some banks pulled everything. BRAC Bank stopped all digital and agent banking. Others cut only the riskiest parts. Uttara Bank even halted card and A.T.M. transactions. Most kept A.T.M.s and card payments running, so for many customers, the money was there, but the phone could not reach it.",
       P("df_bdk_atm", [[1.3, 0.5, 0.75], [1.45, 0.5, 0.8]], label=REP, grade="cool")),
    vo("c308", "Twelve of them said they were acting on a cyber threat, or a precaution after an alert. Five spoke only of system upgrades or service quality. The banks citing cyber risks gave no date for coming back.",
       DOTS("The 17 banks, by the reason they gave", 17, 12, "cited cyber threats or a precaution after an alert · 5 cited upgrades or service quality", DS, big="12", cols=17, cell=48, c="red")),
    vo("c309", "Bangladesh Bank, the central bank, called the shutdowns precautionary. It said it had been hearing about attack risks for several days, and pointed to recent attacks on banks abroad. Some lenders, it said, had taken their websites offline simply to stay out of reach. In other words, a whole banking system chose to go partly dark, rather than find out the hard way what was waiting at the door.",
       P("df_laz_bb2", [[1.05, 0.5, 0.45], [1.2, 0.5, 0.4]], grade="cool", loc="Bangladesh Bank · Motijheel")),
    vo("c310", "So here is what is known, and what is not. State systems were breached. Banks shut services. Money left a handful of accounts. But no official has shown that these events are connected. No one has been named. And no one has said who did it.",
       TX("What is proven, as of Dec. 21, 2026", ["Claim", "Status"],
          [["State systems breached", "CONFIRMED BY CIRT"], ["Banks restricted services", "CONFIRMED"], ["Money left BDBL accounts", "CONFIRMED BY BANK"], ["Link between the two", "NOT PROVEN"], ["Who did it", "NOT IDENTIFIED"]],
          DS + " · " + BDN, widths=[1.6, 1.1], at=0.6, w=1.4)),
    vo("c311", "How ready were the banks? Last month, the Bangladesh Institute of Bank Management published a survey of thirty-four banks. Only thirty-one percent said they regularly test their plans for responding to an attack on their banking apps.",
       DOTS("Banks that regularly test incident-response plans for banking apps", 100, 31, "percent of 34 surveyed banks (self-reported)", BIBM, big="31%", cols=20, cell=36, c="amber"),
       P("df_bdk_shapla", [[1.04, 0.5, 0.6], [1.18, 0.5, 0.55]], loc="Shapla Chattar · Motijheel")),
    vo("c312", "Forty-four percent watch their app connections in real time. Thirty-four percent keep a constant eye on the risks that come from outside partners. And these are the banks' own answers, not an audit.",
       BARS("BIBM survey · 34 banks (self-reported)", [dict(l="Test response plans", v=31, c="red"), dict(l="Watch partner API risk", v=34, c="amber"), dict(l="Watch API traffic live", v=44, c="grey")], BIBM, fmt=PCT)),
    vo("c313", "One bank chief, at Mutual Trust Bank, which kept its services running, said out loud what others would not.",
       Q("If a major cyberattack occurs, our country's banks are at risk.", "Syed Mahbubur Rahman, managing director, Mutual Trust Bank · The Daily Star, Dec. 2026")),
    vo("c314", "It would be easy to tell this as a Bangladeshi story. It is not. In the same weeks, the screens were going dark in Paris, in Pune, in Hong Kong, and in Melbourne.",
       M([[70, 22, 4.0], [70, 20, 4.6]], pins=[dict(ll=DHAKA, name="Dhaka", at=0.05, red=True, side="l"), dict(ll=PARIS, name="Paris", at=0.3, side="l"), dict(ll=PUNE, name="Pune", at=0.45, side="l"), dict(ll=HK, name="Hong Kong", at=0.6), dict(ll=MELB, name="Melbourne", at=0.75)], sfx="whoosh"), tail=1.2),

    # ================= CHAPTER 4 · DARK SCREENS =================
    card("Chapter Four", "Dark Screens", id="ch4"),
    vo("c401", "Start in France. Crédit Mutuel Arkéa, a cooperative banking group based in Brittany. In November, it said hackers had stolen about one hundred million euros.",
       P("df_bdk_arkea", [[1.04, 0.5, 0.5], [1.18, 0.5, 0.45]], loc="Crédit Mutuel Arkéa headquarters · Le Relecq-Kerhuon, Brittany"),
       M([[0, 47, 45], [-3, 48.2, 120]], pins=[dict(ll=BREST, name="Le Relecq-Kerhuon", sub="Arkéa HQ", at=0.3, red=True), dict(ll=PARIS, name="Paris", sub="prosecutors", at=0.5)], sfx="whoosh")),
    vo("c402", "According to Reuters, the attackers came in through a flaw at an outside I.T. services provider. Over three days, from November first to third, funds were diverted through accounts at other European banks, and turned into cryptocurrency.",
       FLOW("Arkéa · the route, as reported", [dict(id="v", l="IT services provider", sub="the flaw", x=0.0, y=0.5, c="red"), dict(id="a", l="Arkéa systems", sub="Nov. 1–3", x=0.3, y=0.5, at=0.12),
             dict(id="e", l="Other European banks", sub="accounts", x=0.62, y=0.5, at=0.3), dict(id="c", l="Cryptocurrency", sub="converted", x=0.95, y=0.5, c="red", at=0.48)],
            [dict(a="v", b="a", v=3, c="red", at=0.05), dict(a="a", b="e", v=4, at=0.22), dict(a="e", b="c", v=4, c="red", at=0.4)], ARK, w=1.3)),
    vo("c403", "On December nineteenth, Paris prosecutors said nine people had been placed under formal investigation, for criminal conspiracy and money laundering. Five were held in custody. None has been tried.",
       P("df_bdk_paris", [[1.1, 0.5, 0.5], [1.3, 0.55, 0.5]], grade="night", loc="Paris"),
       DOTS("People placed under formal investigation · Arkéa case", 9, 5, "of 9 held in pre-trial detention · none tried", ARK, big="9", cols=9, cell=110, c="amber")),
    vo("c404", "Then the number moved. A French newspaper reported, with the prosecutors' confirmation, that the loss was about two hundred and twenty million euros. More than double. Within a day, prosecutors said that figure could in no way be treated as final.",
       CMP("Arkéa · how much was stolen?", dict(l="Bank, Nov. 2026", v=100e6, sub="\"more than\"", c="grey"), dict(l="Prosecutors, Dec. 19", v=220e6, sub="later: \"not definitive\"", c="red"), ARK, fmt={"pre": "€", "unit": "M"}, note="× 2.2 · FIGURE DISPUTED BY PROSECUTORS THEMSELVES"),
       Q("It can in no way be given as the definitive damage.", "Paris prosecutor's office on the €220 million figure · via Reuters, Dec. 20, 2026")),
    vo("c405", "Now India. December fourteenth to seventeenth. Bank of Maharashtra, a state-owned lender based in Pune.",
       M([[78, 21, 22], [74, 18.8, 90]], pins=[dict(ll=PUNE, name="Pune", sub="Bank of Maharashtra", at=0.3, red=True), dict(ll=MUM, name="Mumbai", at=0.45, side="l")], sfx="whoosh"),
       P("df_bdk_bom", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="Bank of Maharashtra building · Pune")),
    vo("c406", "Police say attackers tampered with the bank's maker and checker controls, the two-person approval every large transfer needs, and with its one-time password system. Then they went for corporate accounts.",
       TX("Bank of Maharashtra · what was tampered with (police)", ["Control", "Purpose", "Status"],
          [["Maker role", "one person enters a payment", "TAMPERED"], ["Checker role", "a second person approves it", "TAMPERED"], ["OTP facility", "code to the account owner", "TAMPERED"], ["Online portal", "corporate banking", "FLAWS EXPLOITED"]],
          BOM, widths=[1.0, 1.8, 1.2], at=0.6)),
    vo("c407", "In four days, ninety-two and a half crore rupees left. Roughly ten million dollars. Eighty-eight crore of it came from one account, a state fund for rural roads. About three and a half crore came from the account of India's cricket board, which says the bank reversed its money.",
       SPLIT("df_bdk_pune", "Bank of Maharashtra · Dec. 14–17", [dict(l="Taken (≈ $10M)", vt="₹92.5 crore", c="red"), dict(l="Rural roads fund", vt="≈ ₹88 crore"), dict(l="Cricket board (reversed, it says)", vt="≈ ₹3.5 crore"), dict(l="Bank's view", vt="no material impact")], src2=BOM + " · Moneylife")),
    vo("c408", "And the money did not go in one piece. It went out in one thousand one hundred and thirteen transactions, to accounts at fifty-seven different banks. Splitting money that wide is how you make it hard to claw back.",
       FLOW("₹92.5 crore, split", [dict(id="g", l="Rural roads fund", sub="≈ ₹88 crore", x=0.0, y=0.25, c="red"), dict(id="b", l="Cricket board", sub="≈ ₹3.5 crore", x=0.0, y=0.8, c="red", at=0.05),
             dict(id="t", l="1,113 transactions", sub="Dec. 14–17", x=0.48, y=0.5, at=0.2), dict(id="k", l="57 banks", sub="beneficiary accounts", x=0.95, y=0.5, c="amber", at=0.45)],
            [dict(a="g", b="t", v=6, c="red", at=0.1), dict(a="b", b="t", v=1, c="red", at=0.15), dict(a="t", b="k", v=6, at=0.38)], BOM, w=1.4),
       P("df_bdk_mumbai", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="night", loc="Mumbai")),
    vo("c409", "Two weeks earlier, on the weekend of December fifth, Standard Chartered paused retail internet and mobile banking across markets in Asia and Africa. It said it had detected unusual but limited activity.",
       P("df_bdk_scb_hk", [[1.04, 0.5, 0.35], [1.16, 0.5, 0.3]], loc="Standard Chartered Bank Building · Hong Kong"),
       M([[70, 15, 4.2], [80, 12, 4.6]], pins=[dict(ll=HK, name="Hong Kong", at=0.1, red=True), dict(ll=SGP, name="Singapore", at=0.2, red=True), dict(ll=[80.27, 13.08], name="India", at=0.3, red=True), dict(ll=KHI, name="Pakistan", at=0.4, red=True, side="l"),
             dict(ll=NBO, name="Kenya", at=0.5, red=True), dict(ll=LOS, name="Nigeria", at=0.6, red=True, side="l")], sfx="whoosh")),
    vo("c410", "Outage trackers recorded about forty-five hours of problems. The bank's shares fell more than three percent in London. Whether the attempted attacks got through, it has not said.",
       COUNT(45, "hours of reported problems with Standard Chartered online banking (Downdetector data)", SCB, kicker="Dec. 5–7, 2026", per="markets: Hong Kong, India, Kenya, Nigeria, Pakistan, Singapore"),
       T(["\"UNUSUAL BUT LIMITED ACTIVITY\"", "STANDARD CHARTERED · DEC. 2026"])),
    vo("c411", "In Australia, on December ninth, a denial-of-service attack flooded National Australia Bank's internet banking and app. Two days before that, the German reinsurer Munich Re took its internet-facing systems offline.",
       P("df_bdk_nab", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="National Australia Bank building · Docklands, Melbourne")),
    vo("c412", "Reuters put the incidents in a list. It is long. Some were thefts. Some were data breaches, where the money was safe but the data was not. Some were outages. And several came in through someone else's door.",
       TX("Reuters factbox, Dec. 14, 2026 · selected", ["Date", "Firm", "What happened", "Status"],
          [["Nov. 17", "Rakuten Securities", "2.7M asset records exposed", "BREACH"], ["Nov. 19", "JPMorgan, Visa, Mastercard", "data claimed via vendors", "UNVERIFIED"], ["Dec. 5", "Standard Chartered", "online banking paused", "STOPPED"],
           ["Dec. 7", "Munich Re", "systems taken offline", "STOPPED"], ["Dec. 9", "National Australia Bank", "denial-of-service", "OUTAGE"], ["Dec. 9", "Hargreaves Lansdown", "client data exposed", "BREACH"]],
          RFB, widths=[0.7, 1.6, 1.9, 1.0], at=0.6, w=1.6)),
    vo("c413", "That vendor door matters. In November, an extortion group claimed it had taken data belonging to customers of JPMorgan, Visa and Mastercard, through their service providers. Reuters could not verify the claim. In Japan, Rakuten Securities said an outsider got into one of its test systems. It is now compensating about two point seven million customers whose asset or income details were exposed.",
       COUNT(2.7e6, "Rakuten Securities customers whose asset or income data was exposed (¥2,000 paid to each)", RFB, fmt={"unit": "M"}, kicker="Japan · Nov. 2026")),
    vo("c413b", "And at the far end of the scale, on October twenty-ninth, the crypto exchange Binance lost about six point three billion dollars, the largest theft of its kind ever recorded. The F.B.I. blamed North Korean hackers. That case has nothing to do with Bangladesh. It shows how big a single break-in can now be.",
       T(["OCT. 29, 2026 · BINANCE · $6.3 BILLION", "FBI: NORTH KOREAN HACKERS · UNRELATED TO BANGLADESH"], left=True)),
    vo("c414", "Put the money side by side, and Dhaka's losses are tiny. Ten lakh taka is a rounding error next to a hundred million euros. But scale isn't the point. The pattern is.",
       SQ("Reported losses, in U.S. dollars (approximate)", [dict(l="BDBL", v=0.011e6, c="red", vt="≈ $0.01M"), dict(l="Maharashtra", v=10e6, c="grey", vt="≈ $10M"),
           dict(l="Bangladesh Bank, 2016", v=81e6, c="grey", vt="$81M"), dict(l="Arkéa (bank's estimate)", v=107e6, c="amber", vt="≈ $107M")], "Conversions approximate · " + BDN + " · " + BOM + " · " + ARK)),
    vo("c415", "Different countries. Different banks. Different criminals, almost certainly. No one has shown that any of these cases are connected to each other, or to Dhaka. But the doors they used were the same few doors. And the people trying them were increasingly not people at all.",
       P("df_bdk_rack", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], label=REP, grade="cool"), tail=1.2),

    # ================= CHAPTER 5 · MACHINES AT THE DOOR =================
    card("Chapter Five", "Machines at the Door", id="ch5"),
    vo("c501", "Count the doors. A website nobody patched. A password someone guessed, or bought. A one-time code that didn't go where it should. A contractor with the keys. A flood of traffic, to knock the front door off its hinges.",
       FLOW("How the doors were opened · Nov.–Dec. 2026, as reported", [
           dict(id="p", l="Passwords & old software", sub="Bangladesh state systems", x=0.08, y=0.0, c="red", at=0.0),
           dict(id="o", l="One-time passwords", sub="Bank of Maharashtra · BDBL (alleged)", x=0.08, y=0.35, c="red", at=0.1),
           dict(id="v", l="Vendors & contractors", sub="Arkéa · Rakuten · card firms (claimed)", x=0.08, y=0.7, c="red", at=0.2),
           dict(id="d", l="Traffic floods", sub="National Australia Bank", x=0.08, y=1.0, c="grey", at=0.3),
           dict(id="b", l="The bank", sub="money · data · uptime", x=0.95, y=0.5, c="amber", at=0.45)],
           [dict(a="p", b="b", v=3, at=0.5), dict(a="o", b="b", v=3, at=0.55), dict(a="v", b="b", v=3, at=0.6), dict(a="d", b="b", v=2, c="grey", at=0.65)], "Sources in the description", w=1.5)),
    vo("c502", "None of these are new. What is new is how fast, and how cheaply, someone can try all of them, everywhere, at once.",
       P("df_laz_server2", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], label=REP, grade="cool")),
    vo("c503", "In July twenty twenty-six, a researcher at a Chinese security company released an open-source tool called Artex, according to the Wall Street Journal. It was built for penetration testing. Using A.I. agents to probe a network for weak spots, the way a hired tester would, but without getting tired.",
       T(["JULY 2026", "ARTEX · OPEN-SOURCE AI PENTEST TOOL"], sfx="tick"),
       P("df_bdk_switch", [[1.05, 0.5, 0.5], [1.2, 0.45, 0.5]], label=REP, grade="cool")),
    vo("c504", "In late September and early October, financial firms in South Korea were hit. South Korean reports count seven institutions, some count nine. Investigators linked the intrusions to Artex, and to the theft of personal data on about sixty-eight thousand people.",
       M([[127.5, 36.5, 90], [127.3, 36.2, 140]], pins=[dict(ll=SEOUL, name="Seoul", sub="major banks hit", at=0.2, red=True), dict(ll=BUSAN, name="Busan", sub="regional bank hit", at=0.4, red=True)], sfx="whoosh"),
       SPLIT("df_bdk_seoul", "South Korea · Sept.–Oct. 2026", [dict(l="Firms breached (some reports: 9)", vt="7", c="red"), dict(l="People's data taken", vt="≈ 68,000"), dict(l="Tool linked (being verified)", vt="Artex"), dict(l="Regulator meeting", vt="Oct. 2")], src2=WSJ + " · Korean press · BleepingComputer")),
    vo("c505", "The developer took the tool off GitHub in October. It didn't matter. Copies were already everywhere.",
       P("df_bdk_seoul2", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="night", loc="Seoul"), tail=0.6),
    vo("c506", "The security firm CrowdStrike counts the intrusions it is called in to handle. In July, five involved A.I. assistance. In November, four hundred and fifty-seven. Nearly half of everything it handled that month.",
       COUNT(457, "AI-assisted intrusions handled by CrowdStrike in November 2026 · up from 5 in July", WSJ, kicker="CrowdStrike · one month", c="red"),
       LINE("AI-assisted intrusions handled by CrowdStrike", [dict(name="AI-assisted", pts=[[7, 5], [11, 457]], c="red", area=True)], WSJ,
            marks=[dict(x=7, text="July: 5", c="grey"), dict(x=11, text="Nov.: 457 · ≈48% of all", c="red", left=True)], xticks=[], sub="only the July and November counts were published; the line between them is not data")),
    vo("c507", "That's a jump of about ninety times, in four months, at one company. The base was small. But the direction is not in doubt.",
       COLS("CrowdStrike · AI-assisted intrusions", [["July 2026", 5, "grey"], ["November 2026", 457, "red"]], WSJ + " · Dataconomy", note="≈ 91 TIMES IN FOUR MONTHS")),
    vo("c507b", "CrowdStrike also said one China-based hacking group had used the tool against more than two hundred and ninety organisations, in around sixty countries and territories, since October. One group. One free tool. Sixty countries.",
       M([[60, 25, 3.2], [100, 28, 4.2]], pins=[dict(ll=SEOUL, name="South Korea", sub="Artex-linked bank intrusions", at=0.3, red=True)], sfx="whoosh"),
       COUNT(290, "organisations targeted by one China-based group using Artex, in ≈ 60 countries and territories (CrowdStrike)", WSJ, kicker="Since October 2026", per="more than 290 · ≈ 60 countries")),
    vo("c508", "On December tenth, the security firm Group I B published a report with a blunt title. Heist on Autopilot. It found A.I.-driven intrusions had reached fifty-four financial organisations between August and early December. In the whole first half of the year, it had seen one.",
       SQ("Financial organisations reached by AI-driven intrusions (Group-IB cases)", [dict(l="Jan.–June 2026", v=1, c="grey"), dict(l="Aug.–early Dec. 2026", v=54, c="red")], GIB, sub="Group-IB's own investigations · not a global count")),
    vo("c509", "Since September alone, ten banks and sixteen payment companies. Group I B confirmed that six of those banks, and nine of those payment firms, were actually compromised.",
       BARS("Reached vs. confirmed compromised, since Sept. 2026", [dict(l="Banks reached", v=10, c="grey"), dict(l="Banks compromised", v=6, c="red"), dict(l="Payment firms reached", v=16, c="grey"), dict(l="Payment firms compromised", v=9, c="red")], GIB)),
    vo("c510", "Its lead case reads like a diary. Investigators recovered the logs of one A.I. agent from the attacker's own server. It spent fifty-four hours inside a financial company. It wrote more than two thousand attack templates, and about four hundred scripts. It reached fifteen point six million records.",
       RT(["GROUP-IB · \"HEIST ON AUTOPILOT\" · DEC. 10, 2026", "lead case, as described in the press release · transcribed"],
          ["One AI agent. One financial company.", "Time inside: 54 hours.", "Attack templates written: more than 2,000. Scripts: about 400.", "Records reached: 15.6 million."],
          3, ink={"text": "15.6 MILLION", "at": 0.66, "x": 0.6, "y": 0.62, "size": 56}, hl_lines=[1], tag="VENDOR REPORT · TRANSCRIBED", w=1.4)),
    vo("c511", "The firm also counted the servers it believes attackers were using. Six thousand seven hundred and twenty-eight on November fifth. Twelve thousand four hundred and ninety-one a month later. Up eighty-six percent.",
       LINE("Attack servers tracked by Group-IB", [dict(name="Servers", pts=[[5, 6728], [36, 12491]], c="amber", area=True)], GIB,
            marks=[dict(x=5, text="Nov. 5: 6,728", c="grey"), dict(x=36, text="Dec. 6: 12,491 · +86%", c="red", left=True)], xticks=[], sub="two counts published, 31 days apart")),
    vo("c512", "And the price of an attack has collapsed. In one case, Group I B says, a single operator went after ten companies in two weeks, for seven hundred to fifteen hundred dollars in computing costs.",
       CMP("What it cost one operator to attack 10 companies (Group-IB)", dict(l="Compute bill, low", v=700, sub="two weeks", c="grey"), dict(l="Compute bill, high", v=1500, sub="two weeks", c="amber"), GIB, fmt={"pre": "$"}, note="10 COMPANIES · 2 WEEKS"),
       Q("AI has given criminals a worker that never tires and never skips a step.", "Dmitry Volkov, CEO, Group-IB · Dec. 10, 2026")),
    vo("c512b", "Group I B's advice to banks is telling. Let fraud teams and security teams share alerts. Let responders block an account, or pause payouts, without waiting for someone else's approval. Set loss limits that stop payments automatically. In other words, assume the machine is already inside, and make it slow.",
       TX("Group-IB's recommendations to financial firms (summary)", ["Recommendation", "Status"], [["Fraud + security teams share alerts", "ADVISED"], ["Responders can block accounts at once", "ADVISED"], ["Automatic loss limits stop payouts", "ADVISED"], ["Assume payment keys are already stolen", "ADVISED"]],
          GIB, widths=[2.2, 0.9], at=0.6)),
    vo("c513", "Machines don't invent new weaknesses. A security expert quoted by the Daily Star made that point. A.I. makes scanning, phishing and voice cloning faster. The holes were already there. Weak passwords. Old software. Partners nobody checked.",
       P("df_laz_laptop2", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], label=REP, grade="cool")),
    vo("c514", "Ten years ago, it took a team a year of patient work to get inside one central bank. Now one person, with a rented server and a free tool, can knock on thousands of doors in a weekend. Most will hold. It only takes one that doesn't.",
       SQ("The scale of one 2026 theft, for comparison", [dict(l="BB 2016", v=81e6, c="grey", vt="$81M"), dict(l="Arkéa", v=107e6, c="grey", vt="≈ $107M"),
           dict(l="Binance, Oct. 2026 (FBI: North Korea)", v=6.3e9, c="red", vt="$6.3B")], RFB + " · " + CPLs, sub="Binance is a separate case, unrelated to the Bangladesh events", note="CONVERSIONS APPROXIMATE")),
    vo("c515", "So what is still unknown in Bangladesh? Almost everything that matters. Who broke into the state systems. How money left the development bank without a code. Whether the two are linked at all. How much was lost in total. And when every service will come back.",
       TX("Bangladesh · open questions, as of Dec. 21, 2026", ["Question", "Answer"],
          [["Who broke into state systems?", "NOT IDENTIFIED"], ["How did BDBL money move without OTP?", "UNDER INVESTIGATION"], ["Linked to the state intrusions?", "NOT PROVEN"], ["Total lost across banks?", "NOT DISCLOSED"], ["When will all services return?", "NO DATE GIVEN"]],
          DS + " · " + BDN, widths=[2.0, 1.2], at=0.6, w=1.4)),
    vo("c516", "What can a customer actually do? The banks' own notices say the same few things. Never share a one-time password, a PIN or a password, with anyone, even someone claiming to be from your bank. Don't click links in messages you didn't expect.",
       T(["NEVER SHARE AN OTP, PIN OR PASSWORD", "DON'T CLICK UNEXPECTED LINKS"], left=True),
       P("df_bdk_phone", [[1.1, 0.5, 0.5], [1.25, 0.5, 0.45]], label=REP)),
    vo("c517", "Keep transaction alerts switched on. They are how the editor knew in five minutes, not five days. Check your statement. And if money moves that you didn't move, complain in writing straight away, and keep the reference number. The receiving account can be frozen, but only if the bank knows fast.",
       TX("What a customer can check · today", ["Step", "Why"], [["Alerts on for every transaction", "you see it in minutes"], ["Statement checked weekly", "small test debits show up"], ["Written complaint at once", "the receiving account can be FROZEN"],
          ["Keep the reference number", "proof for the bank and regulator"]], "Bank notices (Prime, UCB) · BDBL case, as reported", widths=[1.6, 1.6], at=0.6)),
    vo("c518", "Experts are asking banks for more. Waiting periods before money can go to a new phone or a new payee. Real-time monitoring. Faster sharing between banks, to freeze mule accounts. And protection for customers who lose money because a bank's own security failed.",
       P("df_bdk_meherpur", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.45]], loc="Sonali Bank branch · Meherpur, Bangladesh")),
    vo("c519", "In twenty sixteen, a bank in Dhaka found out on a Saturday that money had gone on a Thursday. In twenty twenty-six, a customer in Dhaka found out in five minutes. That is progress, of a kind. Knowing fast is not the same as stopping it. The question now, in Dhaka and everywhere else, is whether the banks can stop the money in less than five minutes, before the next alert lights up a phone in the dark.",
       P("df_bdk_phone3", [[1.15, 0.55, 0.5], [1.35, 0.6, 0.45]], label=REP, grade="night"),
       P("df_laz_dhaka_gold", [[1.04, 0.5, 0.5], [1.2, 0.5, 0.45]], loc="Dhaka"), tail=2.5),
] + end_cards(TITLE, ["Sources: The Daily Star · bdnews24.com · Dhaka Tribune · Reuters · franceinfo · PTI · Bloomberg · WSJ · Group-IB",
                      "FBI affidavit, U.S. v. Park Jin Hyok (2018) · Developing story: figures as of Dec. 21, 2026",
                      "Photos: Wikimedia Commons (CC BY / BY-SA / CC0 / PD) · Representative photos are labelled",
                      "No attacker has been identified for the 2026 Bangladesh events · Music: Kevin MacLeod (incompetech.com), CC BY 3.0",
                      "Sources for every figure are listed in the description"])

MUSIC = [
    dict(at="open", until="o05", src="mu_dark_fog", vol=0.4, fin=20),
    dict(at="o05", until="dfopen", src="mu_long_note_two", vol=0.3, fin=10),
    dict(at="dfopen", until="title", src="mu_interloper", vol=0.3, fin=10),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="c101", until="c107", src="mu_echoes_of_time", vol=0.24),
    dict(at="c107", until="ch2", src="mu_ossuary_air", vol=0.24),
    dict(at="c201", until="c207", src="mu_drone_d", vol=0.28),
    dict(at="c207", until="ch3", src="mu_gathering_darkness", vol=0.25),
    dict(at="c301", until="c307", src="mu_phantom_from_space", vol=0.24),
    dict(at="c307", until="ch4", src="mu_dark_walk", vol=0.24),
    dict(at="c401", until="c409", src="mu_darkest_child", vol=0.24),
    dict(at="c409", until="ch5", src="mu_long_note_three", vol=0.25),
    dict(at="c501", until="c510", src="mu_ossuary_turn", vol=0.24),
    dict(at="c510", until="c515", src="mu_dark_fog", vol=0.25),
    dict(at="c515", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="o02", src="subhum", vol=0.2), dict(at="c212", src="subhum", vol=0.24), dict(at="c310", src="subhum", vol=0.2), dict(at="c506", src="subhum", vol=0.22)]

if __name__ == "__main__":
    write(FID, TITLE, FILE_NO, SEQ, MUSIC, SFX, here=__file__)
    kinds = [s["k"] for b in SEQ for s in b.get("shots", [])]
    df = [k for k in kinds if k in ("bars", "cols", "line", "counter", "flow", "compare", "squares", "tx", "dots", "split")]
    from collections import Counter
    print("charts", len(df), dict(Counter(df)), "maps", kinds.count("map"), "reveals", kinds.count("reveal"))
    # back-to-back identical chart types
    prev = None
    for k in kinds:
        if k == prev and k in df: print("  BACK-TO-BACK:", k)
        prev = k
