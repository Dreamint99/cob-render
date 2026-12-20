"""BTK — the 31-year hunt that ended with one floppy disk. Cold Case Board film for Case Unsealed.
  python src/coldcase/films/cb-btk.py && python scripts/coldcase_make.py cb-btk --check
Facts and sources: cb-btk.facts.md · media licences: cb-btk.sources.md
"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cb_lib import *

FB = "FBI files on Dennis Rader · FBI (public domain)"
def FP(page, kb, hl=None, w=1, **k): return PDF(f"btk_fbipdf@{page}", kb, hl=hl, w=w, credit=FB, **k)

WICH, PARK, ELD = [-97.336, 37.687], [-97.329, 37.801], [-96.856, 37.817]
KS = [[-98.6, 38.6, 150], [-97.6, 37.9, 260]]
GR = "#9aa3ab"

# ---------------- the wall (3600 x 2000) ----------------
# victims along the top · 1970s letters left · task force + chart left-centre · the question centre
# the disk + its clues right-centre · 2004-05 messages right · timeline strip along the bottom
B = Board(of=8)
def _clamp(c):
    x, y, z = c; hx, hy = 960 / z, 540 / z
    return [round(min(max(x, hx), BW - hx)) if hx < BW / 2 else BW / 2, round(min(max(y, hy), BH - hy)) if hy < BH / 2 else BH / 2, z]
_shot = B.shot
B.shot = lambda cam=None, **k: _shot([_clamp(c) for c in cam] if cam else None, **k)
VX = [340, 830, 1320, 1810, 2300, 2790, 3280]; VY = 300
def victim(id, i, date, lines): return B.card(id, VX[i], VY, 460, title=date, lines=lines, size=0.05)

MARKS = [["1974", "Otero family"], ["1974", "Library letter"], ["1977", "The call"], ["1978", "KAKE letter"], ["1979", "Last letter"],
         ["1985", "Park City"], ["1986", "Wegerle"], ["1991", "Last murder"], ["2004", "He writes again"], ["2005", "The disk"], ["2005", "Arrest"]]

# ---- shots are built in story order; each B.shot() animates what was queued since the last one ----
# cold open
B.note("q", 1800, 660, 340, lines=["WHO IS", "B.T.K.?"])
victim("v1", 0, "JAN 15, 1974", ["THE OTERO FAMILY", "Joseph, 38 · Julie, 33", "Josephine, 11 · Joey, 9"])
bo1 = B.shot([[1300, 600, 0.7], [1500, 620, 0.78]], note="Wichita, Kansas · 1974–2005")
B.strip("tl", 1800, 1830, 3300, marks=MARKS, focus=10)
bo2 = B.shot([[1800, 1100, 0.55], [1800, 1250, 0.62]])

# chapter 1
B.photo("lib", "btk_library", 380, 1240, 420, cap="MAIN LIBRARY")
b1a = B.shot([[700, 600, 0.9], [520, 1000, 0.85]], note="January 15, 1974")
victim("v2", 1, "APR 4, 1974", ["KATHRYN BRIGHT, 21", "her brother survived"])
b1b = B.shot([[600, 330, 1.2], [830, 330, 1.3]])
B.card("l74", 380, 690, 480, title="OCT 1974 · LETTER", lines=["hidden in a library book", "\"BIND THEM, TORTURE", "THEM, KILL THEM\""], size=0.05)
B.string("v1", "l74"); B.string("l74", "lib")
B.clue("Code name: B.T.K.")
b1c = B.shot([[380, 900, 0.95], [380, 760, 1.15]])
B.string("l74", "q")
b1d = B.shot([[1100, 700, 0.75], [1150, 720, 0.8]], focus=["l74", "q", "v1"])

# chapter 2
victim("v3", 2, "MAR 17, 1977", ["SHIRLEY VIAN RELFORD, 24"])
b2a = B.shot([[1320, 330, 1.25], [1250, 360, 1.15]])
victim("v4", 3, "DEC 8, 1977", ["NANCY FOX, 25"])
B.remove("lib")
B.note("call", 380, 1380, 300, lines=["DEC 9 1977", "HE CALLED", "THE POLICE"], rot=2)
B.string("v4", "call")
B.clue("His voice on tape")
b2b = B.shot([[1800, 330, 1.2], [900, 900, 0.75]])
B.card("l78", 380, 1010, 480, title="FEB 1978 · KAKE-TV", lines=["\"How many do I have", "to kill before I get", "my name in the paper\""], size=0.05)
B.string("l74", "l78"); B.string("l78", "q")
b2c = B.shot([[420, 1100, 0.95], [400, 1000, 1.15]])
b2d = B.shot([[1000, 900, 0.62], [1300, 950, 0.7]], focus=["l74", "l78", "call", "q"])

# chapter 3
B.card("task", 1030, 700, 500, title="1984 · \"GHOSTBUSTERS\"", lines=["secret task force", "Wichita Police Dept.", "Det. Ken Landwehr"], size=0.05)
b3a = B.shot([[1030, 760, 1.25], [1080, 720, 1.1]])
victim("v5", 4, "APR 27, 1985", ["MARINE HEDGE, 53", "Park City"])
b3b = B.shot([[2300, 330, 1.25], [2200, 360, 1.15]])
victim("v6", 5, "SEPT 16, 1986", ["VICKI WEGERLE, 28", "not linked to BTK"])
b3c = B.shot([[2790, 330, 1.25], [2700, 360, 1.15]])
victim("v7", 6, "JAN 19, 1991", ["DOLORES DAVIS, 62"])
b3d = B.shot([[3280, 330, 1.25], [1800, 500, 0.62]])
B.chart("gap", 1030, 1250, 700, title="YEARS BETWEEN HIS MESSAGES", bars=[["1974–78", 3], ["1978–79", 1], ["1979–2004", 25, True]], unit=" yr")
b3e = B.shot([[1030, 1250, 1.05], [1030, 1230, 1.2]])
b3f = B.shot([[1800, 1000, 0.53], [1800, 1000, 0.57]], focus=["gap", "q"])

# chapter 4
B.set("v6", lines=["VICKI WEGERLE, 28", "linked to BTK in 2004"])
B.card("e04", 3230, 700, 480, title="MAR 19, 2004", lines=["letter to the Eagle", "\"Bill Thomas Killman\"", "her driver's license"], size=0.05)
B.stamp("v6", "LINKED"); B.string("v6", "e04")
B.clue("Wegerle: a BTK case")
b4a = B.shot([[2790, 400, 1.1], [3100, 650, 1.05]])
B.card("stop", 3230, 1000, 480, title="JUNE 9, 2004", lines=["package on a stop sign", "\"THE BTK STORY\""], size=0.05)
B.string("e04", "stop")
b4b = B.shot([[3230, 850, 1.2], [3150, 950, 1.1]])
B.photo("comp", "btk_composite", 2150, 760, 280, cap="FBI COMPOSITE · 2004", grade="none")
b4c = B.shot([[2150, 760, 1.3], [2300, 850, 1.05]])
b4d = B.shot([[2600, 900, 0.62], [2700, 950, 0.66]], focus=["e04", "stop", "comp", "q"])

# chapter 5
B.card("box", 3230, 1300, 480, title="JAN 2005 · CEREAL BOX", lines=["\"Can I communicate", "with Floppy and not", "be traced...?\""], size=0.05)
B.string("stop", "box")
B.clue("The floppy question")
b5a = B.shot([[3230, 1150, 1.15], [3230, 1300, 1.3]])
B.note("jeep", 2150, 1250, 240, lines=["BLACK", "JEEP"], rot=-3)
B.clue("A black Jeep on video")
b5b = B.shot([[2500, 1200, 1.0], [2200, 1250, 1.3]])
B.tag("ad", 3230, 1580, "REX, IT WILL BE OK", w=480)
B.string("box", "ad")
b5c = B.shot([[3230, 1450, 1.35], [3200, 1500, 1.2]])
B.photo("disk", "btk_floppy2", 2620, 760, 400, cap="FEB 16, 2005", grade="none")
B.string("ad", "disk")
b5d = B.shot([[2900, 1100, 0.85], [2620, 780, 1.2]])
B.card("meta", 2620, 1190, 520, title="FILE PROPERTIES", lines=["Christ Lutheran Church", "Last modified by: Dennis"], size=0.052)
B.string("disk", "meta")
B.clue("\"Christ Lutheran Church\"")
b5e = B.shot([[2620, 1100, 1.2], [2620, 1190, 1.45]])
B.clue("\"Dennis\"")
b5f = B.shot([[2620, 1190, 1.5], [2620, 1200, 1.6]], focus=["meta"])
B.photo("rader", "btk_airman", 1800, 1180, 330, cap="DENNIS RADER")
B.string("meta", "rader"); B.string("q", "rader"); B.string("jeep", "rader")
B.stamp("rader", "IDENTIFIED")
b5g = B.shot([[2300, 1100, 0.8], [1800, 1100, 1.05]])
B.card("dna", 2620, 1520, 460, title="DNA · FEB 2005", lines=["his daughter's sample", "familial match"], size=0.052)
B.string("dna", "rader"); B.stamp("dna", "MATCH")
B.clue("DNA: familial match")
b5h = B.shot([[2620, 1500, 1.25], [2250, 1300, 0.9]])
B.unstamp("rader"); B.stamp("rader", "ARRESTED")
B.set("tl", focus=10)
b5i = B.shot([[1800, 1180, 1.3], [1800, 1050, 1.0]])
b5k = None
b5j = B.shot([[1800, 1000, 0.53], [1800, 1000, 0.58]], focus=["rader", "disk", "meta", "dna"], hud=True)

b5k = B.shot([[400, 330, 1.05], [3200, 330, 1.05]], focus=["v1", "v2", "v3", "v4", "v5", "v6", "v7"], hud=False)
CL = ["Code name: B.T.K.", "His voice on tape", "Wegerle: a BTK case", "The floppy question", "A black Jeep on video", "\"Christ Lutheran Church\"", "\"Dennis\"", "DNA: familial match"]

SEQ = [
    # ================= COLD OPEN =================
    hold(3.4, T(["WEDNESDAY, FEBRUARY 16, 2005", "WICHITA, KANSAS"]), id="open", chapter="Cold open"),
    vo("c01", "A Wednesday in February, in Wichita, Kansas. A padded envelope arrives at a local television station. Inside is a purple floppy disk.",
       P("btk_night", [[1.05, 0.5, 0.5], [1.18, 0.55, 0.45]], grade="night", credit="StarksWinter, CC BY-SA 4.0", loc="Wichita, Kansas"),
       EV("btk_floppy2", "A floppy disk", dict(item="1.44 MB disk", case="BTK", date="02/16/2005", desc="mailed to KSAS-TV"), sub="The disk in the film is a stand-in of the same type.", label=REP)),
    vo("c02", "The man who mailed it has been killing, and writing about it, for thirty years. He calls himself B.T.K. And before he sent the disk, he asked the police a question.",
       bo1,
       DOC(["MESSAGE FOUND IN A CEREAL BOX · JANUARY 2005"], ["Can I communicate with Floppy and not be traced to a computer.", "Be honest."], hl=[dict(line=0, at=0.25, d=0.4)],
           kb=[[1.5, 0.5, 0.14], [1.8, 0.5, 0.14]], credit="Text as quoted in later reporting (Oxygen, ABA Journal)")),
    vo("c03", "The police gave him an answer, in the classified ads of the city's newspaper. Rex, it will be OK.",
       T(["\"REX, IT WILL BE OK\""], sfx="typewriter"), tail=1.0),
    vo("c04", "It wasn't. Nine days later, after thirty-one years, B.T.K. was in handcuffs.",
       BLACK(sfx={"src": "boom1_far", "vol": 0.5}), tail=1.2),
    vo("c05", "This is the story of how that hunt was won. Not by a lucky break, but by a killer who could not stop writing to the police. And by a detective who decided to write back.",
       bo2, tail=0.8),
    opener("CASE FILE 02 · WICHITA, KANSAS · 1974–2005", "Ten murders. Thirty-one years. One floppy disk."),
    title("BTK", "The 31-year hunt that ended with one floppy disk"),

    # ================= CHAPTER 1 · THE LETTER IN THE LIBRARY =================
    card("Chapter One", "The Letter in the Library", id="ch1"),
    vo("b01", "January fifteenth, 1974. A Tuesday morning on the east side of Wichita. Joseph and Julie Otero are at home with their two youngest children.",
       M(KS, geo="usa", hl=["Kansas"], pins=[dict(ll=WICH, name="Wichita", sub="January 15, 1974", at=0.35, red=True)], sfx="whoosh"),
       P("btk_winter", [[1.04, 0.5, 0.5], [1.14, 0.5, 0.45]], grade="cool", credit="eric wittman, CC BY 2.0", loc="Wichita in winter")),
    vo("b01a", "Wichita was an aircraft town. Cessna, Beech and Boeing all built planes there. About two hundred and seventy thousand people lived in the city in 1974.",
       P("btk_aerial", [[1.04, 0.5, 0.5], [1.14, 0.45, 0.5]], grade="archive", credit="Quintin Soloviev, CC BY 4.0", label="Wichita today")),
    vo("b02", "That afternoon, three of the older children come home from school and find what has happened. Joseph was thirty-eight. Julie was thirty-three. Josephine was eleven, and her brother Joey was nine.",
       b1a, tail=0.8),
    vo("b03", "The killer had cut the telephone line. There was no witness, and no obvious motive. The police had a crime scene, and nothing else.",
       T(["NO WITNESS", "NO MOTIVE", "PHONE LINE CUT"], left=True, sfx="tick"),
       P("btk_lincoln", [[1.05, 0.5, 0.5], [1.16, 0.45, 0.5]], grade="cool", credit="StarksWinter, CC BY-SA 4.0")),
    vo("b04", "Less than three months later, on April fourth, a twenty-one-year-old woman named Kathryn Bright was killed in her home. Her younger brother was shot. He survived. Nobody yet knew the two crimes were connected.",
       b1b),
    vo("b05", "Then, that autumn, the killer decided Wichita should know who he was.",
       P("btk_typewriter2", [[1.1, 0.5, 0.5], [1.3, 0.5, 0.42]], grade="bw", credit="Bhullargraphic, CC BY-SA 4.0", label=REP), tail=1.0),
    vo("b06", "According to later accounts, on October twenty-second, a man phoned an editor at the Wichita Eagle. He said that inside a mechanical engineering textbook, at the main public library downtown, there was a letter.",
       P("btk_library", [[1.04, 0.5, 0.55], [1.16, 0.5, 0.5]], credit="Jon Roanhaus, CC BY-SA 4.0", loc="Wichita Public Library, main branch"),
       P("btk_library2", [[1.2, 0.4, 0.55], [1.35, 0.42, 0.55]], credit="Jon Roanhaus, CC BY-SA 4.0")),
    vo("b07", "It was there. The letter described the Otero murders in detail that had never been made public. He wrote that he had done it by himself, with no one's help.",
       EV("btk_typewriter2", "The library letter", dict(item="typed letter", case="Otero homicides", date="10/1974", desc="inside a library book"), sub="Its text was kept from the public at police request.", label=REP),
       Q("I did it by myself and no ones help.", "Letter in the library book, October 1974 · spelling as written")),
    vo("b08", "And at the end, he gave himself a name. Three words, and three letters. Bind them. Torture them. Kill them. B.T.K.",
       b1c, T(["BIND THEM", "TORTURE THEM", "KILL THEM", "B.T.K."], sfx="typewriter"), tail=1.0),
    vo("b09", "The police asked the newspaper not to print it, and the Eagle agreed. To the public, there was still no B.T.K.",
       P("btk_downtown", [[1.04, 0.5, 0.5], [1.15, 0.55, 0.45]], grade="cool", credit="Popcorn700, CC BY-SA 4.0")),
    vo("b09a", "The month before, three men in custody had claimed responsibility for the Otero murders. The letter dismissed them. They had nothing to do with it, he wrote. He had done it alone.",
       T(["SEPTEMBER 1974", "THREE FALSE CONFESSIONS"], left=True, sfx="tick")),
    vo("b09b", "And the city's evening paper, the Wichita Beacon, ran a short classified ad of its own. B.T.K. Help is available. It was the first time anyone tried to reach him through the classifieds. It would not be the last.",
       T(["\"B.T.K. HELP IS AVAILABLE\""], sfx="typewriter"),
       P("btk_lincoln", [[1.25, 0.3, 0.55], [1.4, 0.3, 0.55]], grade="bw", credit="StarksWinter, CC BY-SA 4.0"), tail=0.8),
    vo("b10", "But a handful of detectives now had something nobody else did. His words. His spelling. His need to be noticed. It would take them thirty years to understand how much that was worth.",
       b1d, tail=1.2),

    # ================= CHAPTER 2 · A NAME IN THE PAPER =================
    card("Chapter Two", "A Name in the Paper", id="ch2"),
    vo("b11", "For more than two years, nothing. Then, on March seventeenth, 1977, Shirley Vian Relford, a young mother, was killed in her home. Her children were shut in a bathroom while it happened.",
       b2a,
       TL([["1974", "Otero family · Kathryn Bright"], ["1974", "The library letter"], ["1977", "Shirley Vian Relford"]], focus=2)),
    vo("b12", "On December eighth, 1977, Nancy Fox, twenty-five, was killed in her apartment. And the next morning, the killer did something almost no murderer does. He called the police himself.",
       P("btk_night", [[1.25, 0.4, 0.5], [1.4, 0.38, 0.5]], grade="night", credit="StarksWinter, CC BY-SA 4.0"),
       b2b),
    vo("b12a", "By his own later account, he chose his victims long in advance. He watched them for days or weeks. He called them his projects.",
       T(["HIS \"PROJECTS\""], sfx="tick"),
       P("btk_night", [[1.5, 0.75, 0.5], [1.7, 0.78, 0.5]], grade="night", credit="StarksWinter, CC BY-SA 4.0")),
    vo("b13", "He gave a dispatcher an address, and hung up. The call was recorded. In the summer of 1979, police played the tape to the public, hoping someone would know the voice. Nobody came forward. The police had his voice, but not his name.",
       T(["DECEMBER 9, 1977", "A CALL TO THE POLICE"], left=True, sfx="static"),
       S("months before the police released the recording", big="20", srcl="Call Dec 9, 1977 · released Aug 1979 (Biography)")),
    vo("b14", "In January 1978 he mailed the city's newspaper a poem about Shirley Vian. For weeks, nobody noticed. According to later accounts, it was taken for a valentine and sent to the wrong department.",
       P("btk_typewriter2", [[1.3, 0.35, 0.6], [1.5, 0.35, 0.62]], grade="bw", credit="Bhullargraphic, CC BY-SA 4.0", label=REP)),
    vo("b15", "So in February he wrote to a television station, KAKE. He was angry. How many do I have to kill, he asked, before I get my name in the paper, or some national attention?",
       FP(36, [[1.3, 0.62, 0.2], [1.55, 0.65, 0.16]], hl=[HL([0.49, 0.1, 0.86, 0.165], 0.25, 0.35)]),
       Q("How many do I have to kill before I get my name in the paper or some national attention?", "Letter to KAKE-TV, February 1978", size=56)),
    vo("b16", "With it came a poem about Nancy Fox, written as a parody of an old folk song, and a drawing. And he offered names for himself. Among them, the one from the library letter. B.T.K.",
       b2c, tail=0.6),
    vo("b17", "Within days, Police Chief Richard LaMunyon called a news conference and told Wichita what it had not wanted to hear. A serial killer was living among them. He had claimed seven lives.",
       P("btk_downtown", [[1.2, 0.4, 0.5], [1.35, 0.38, 0.5]], grade="cool", credit="Popcorn700, CC BY-SA 4.0", lt=["Richard LaMunyon", "Wichita Police Chief"]),
       S("people killed by the man who called himself BTK, as of February 1978", big="7", srcl="Otero family · Bright · Vian Relford · Fox", red=True)),
    vo("b17a", "The police tried to reach him the only way they could. During a KAKE broadcast, they flashed a message on the screen, too quick for most viewers to notice. Now call the chief. He never called.",
       T(["NOW CALL THE CHIEF"], sfx="static"),
       P("btk_skyline", [[1.3, 0.6, 0.45], [1.45, 0.62, 0.45]], grade="night", credit="Quintin Soloviev, CC BY 4.0")),
    vo("b18", "In April 1979 he waited inside the home of a sixty-three-year-old woman. She came home hours late, and he had already gone. In June he mailed a poem to her, and to KAKE, so she would know how close she had come.",
       FP(36, [[1.3, 0.62, 0.55], [1.55, 0.65, 0.56]], hl=[HL([0.49, 0.52, 0.86, 0.6], 0.25, 0.35)]),
       P("btk_winter", [[1.3, 0.6, 0.5], [1.45, 0.62, 0.5]], grade="night", credit="eric wittman, CC BY 2.0")),
    vo("b19", "That was June 1979. And then the letters stopped. The next time anyone heard from B.T.K., it would be twenty-five years later.",
       b2d, T(["JUNE 1979", "THE LAST LETTER"]), tail=1.2),

    # ================= CHAPTER 3 · THE GHOSTBUSTERS =================
    card("Chapter Three", "The Ghostbusters", id="ch3"),
    vo("b20", "By the early 1980s, the case had gone cold. In 1984, Chief LaMunyon set up a small task force to work on nothing but B.T.K. Its members were nicknamed the Ghostbusters, after the movie that came out that summer.",
       b3a,
       P("btk_aerial", [[1.04, 0.5, 0.5], [1.14, 0.5, 0.48]], grade="cool", credit="Quintin Soloviev, CC BY 4.0")),
    vo("b21", "One of them was a young officer named Ken Landwehr. Twenty years later he would be the head of homicide, and the man the killer wrote to.",
       P("btk_skyline", [[1.1, 0.5, 0.5], [1.22, 0.55, 0.5]], grade="cool", credit="Quintin Soloviev, CC BY 4.0", lt=["Ken Landwehr", "Wichita Police · BTK task force, 1984 and 2004"])),
    vo("b22", "They went back through every file. According to later accounts, they compared samples from as many as two hundred and twenty-five men over three years. They never found him.",
       S("men compared against the evidence, mid-1980s", n=225, srcl="as later reported"),
       T(["SUSPECTS TESTED · ≈ 225", "MATCHES · 0"], left=True, sfx="tick")),
    vo("b22a", "In the mid-1980s, forensic DNA testing barely existed. What the crime scenes had left behind was labelled, boxed and stored, waiting for the science to catch up.",
       P("btk_court", [[1.2, 0.5, 0.3], [1.35, 0.5, 0.28]], grade="bw", credit="FUBAR007, CC0")),
    vo("b23", "He was closer than anyone imagined. On April twenty-seventh, 1985, Marine Hedge, fifty-three, was killed in Park City, a small town just north of Wichita. She was his neighbor.",
       M([[-97.5, 37.75, 700], [-97.33, 37.75, 1700]], geo="usa", pins=[dict(ll=WICH, name="Wichita", at=0.15), dict(ll=PARK, name="Park City", sub="April 27, 1985", at=0.45, red=True)],
         dist=dict(a=WICH, b=PARK, text="≈ 7 MILES", at=0.6, dx=170), sfx="whoosh"),
       b3b),
    vo("b24", "On September sixteenth, 1986, Vicki Wegerle, twenty-eight, was killed in her home in west Wichita. The police did not link her death to B.T.K. For years, suspicion fell on an innocent man close to her.",
       b3c, tail=0.6),
    vo("b24a", "By his own later account, he had talked his way into her house by posing as a telephone repairman.",
       P("btk_typewriter2", [[1.5, 0.7, 0.4], [1.7, 0.72, 0.4]], grade="bw", credit="Bhullargraphic, CC BY-SA 4.0", label=REP)),
    vo("b25", "And on January nineteenth, 1991, Dolores Davis, sixty-two, was taken from her home north of Wichita. She was the last. Ten people were dead. Whoever he was, he had been killing for seventeen years.",
       b3d,
       S("people killed between 1974 and 1991", big="10", srcl="Sedgwick County guilty plea, June 2005", red=True)),
    vo("b26", "The Ghostbusters had been disbanded by then. The file sat in boxes. And the man who had filled it went to church, raised his family, and went to work.",
       P("btk_lincoln", [[1.2, 0.6, 0.5], [1.32, 0.62, 0.52]], grade="bw", credit="StarksWinter, CC BY-SA 4.0"), tail=0.8),
    vo("b26a", "For the families, there was nothing to hold on to. No name. No trial. No answer.",
       P("btk_winter", [[1.2, 0.3, 0.5], [1.3, 0.3, 0.5]], grade="bw", credit="eric wittman, CC BY 2.0"), tail=1.0),
    vo("b27", "The F.B.I.'s own file later summed up the years that followed. The last time B.T.K. contacted the public was in 1979. For the next twenty-five years, B.T.K. remained silent.",
       FP(2, [[1.3, 0.5, 0.6], [1.6, 0.45, 0.72]], hl=[HL([0.23, 0.708, 0.88, 0.728], 0.3, 0.3), HL([0.11, 0.728, 0.56, 0.748], 0.6, 0.25)]),
       b3e),
    vo("b28", "Some investigators wondered whether he had died, or was in prison somewhere for something else. Over the decades, B.T.K. faded into a Wichita ghost story.",
       P("btk_winter", [[1.04, 0.5, 0.5], [1.16, 0.5, 0.5]], grade="bw", credit="eric wittman, CC BY 2.0"), tail=0.6),
    vo("b28b", "But in an evidence box from 1986, labelled with the name Vicki Wegerle, sat the sample that would one day prove who he was.",
       EV("btk_court", "Evidence, 1986", dict(item="fingernail scrapings", case="Wegerle homicide", date="09/16/1986", desc="stored, untested for a name"), sub="Kept for eighteen years.", label=REP)),
    vo("b29", "But he wasn't dead. He was reading the newspaper.",
       b3f, tail=1.5),

    # ================= CHAPTER 4 · THE RETURN =================
    card("Chapter Four", "The Return", id="ch4"),
    vo("b30", "In January 2004, the Wichita Eagle ran a story marking thirty years since the Otero murders. B.T.K. later said that story was what brought him back.",
       T(["JANUARY 2004", "30 YEARS SINCE THE OTERO MURDERS"], left=True),
       P("btk_skyline", [[1.04, 0.5, 0.5], [1.14, 0.45, 0.5]], credit="Quintin Soloviev, CC BY 4.0", loc="Wichita · 2004")),
    vo("b31", "On March nineteenth, 2004, a letter arrived at the Eagle. The return address read Bill Thomas Killman. Inside were copies of three photographs, and a copy of a woman's driver's license.",
       FP(37, [[1.3, 0.62, 0.2], [1.55, 0.66, 0.14]], hl=[HL([0.49, 0.085, 0.85, 0.17], 0.3, 0.4)]),
       EV("btk_typewriter2", "The March 2004 letter", dict(item="letter + photocopies", case="Wegerle homicide", date="03/19/2004", desc="return address: Bill Thomas Killman"), sub="Mailed March 17, 2004, according to the FBI file.", label=REP)),
    vo("b31a", "B.T.K. was national news again. Reporters came back to Wichita from across the country. Twenty-six years after he had asked how many he had to kill to get his name in the paper, he had it.",
       P("btk_downtown", [[1.1, 0.4, 0.5], [1.25, 0.38, 0.5]], grade="cool", credit="Popcorn700, CC BY-SA 4.0")),
    vo("b32", "The license belonged to Vicki Wegerle. For eighteen years, nobody had tied her murder to B.T.K. Now he had done it himself. And in doing it, he had cleared an innocent man.",
       b4a, tail=0.8),
    vo("b33", "Wichita police formed a new task force, with the F.B.I. taking part. Ken Landwehr, now a lieutenant, was put in charge.",
       FP(2, [[1.3, 0.45, 0.78], [1.55, 0.45, 0.8]], hl=[HL([0.11, 0.773, 0.88, 0.81], 0.3, 0.4)]),
       P("btk_court2", [[1.04, 0.5, 0.5], [1.14, 0.5, 0.45]], grade="cool", credit="Xnatedawgx, CC BY-SA 4.0", lt=["Lt. Ken Landwehr", "Head of the BTK task force, 2004–2005"])),
    vo("b34", "With two agents from the F.B.I.'s Behavioral Analysis Unit, Landwehr settled on a strategy. They would not try to scare B.T.K. into silence. They would keep him talking. Every message was another chance for him to make a mistake.",
       T(["STRATEGY", "KEEP HIM TALKING"], sfx="tick"),
       Q("Him sending that disk is what cracked the case.", "Lt. Ken Landwehr · ABA Journal, 2006")),
    vo("b34a", "So Landwehr talked back, in public. In news conferences, with remarks the F.B.I. agents helped him write, he spoke carefully, choosing every word for one reader.",
       P("btk_court2", [[1.25, 0.3, 0.5], [1.4, 0.3, 0.5]], grade="cool", credit="Xnatedawgx, CC BY-SA 4.0"),
       T(["EVERY WORD", "FOR ONE READER"])),
    vo("b35", "He obliged. In May, a letter to KAKE. On June ninth, a package taped to a stop sign at First Street and Kansas, with a list of chapters for a book he called The B.T.K. Story.",
       b4b,
       FP(85, [[1.4, 0.4, 0.33], [1.6, 0.4, 0.3]], hl=[HL([0.11, 0.31, 0.6, 0.335], 0.35, 0.3)])),
    vo("b36", "In July, a package in the night book drop of the downtown library. The same library where he had hidden his first letter, thirty years before.",
       P("btk_library2", [[1.04, 0.5, 0.5], [1.16, 0.6, 0.55]], credit="Jon Roanhaus, CC BY-SA 4.0", loc="Main library · July 17, 2004"),
       FP(37, [[1.3, 0.65, 0.62], [1.55, 0.68, 0.62]], hl=[HL([0.49, 0.585, 0.88, 0.665], 0.3, 0.4)])),
    vo("b36a", "One of those letters claimed a death in a nearby county. The police checked. It had nothing to do with him. He was now willing to claim things he had not done.",
       FP(37, [[1.4, 0.68, 0.64], [1.6, 0.7, 0.66]])),
    vo("b37", "In October, a manila envelope in a U.P.S. drop box. In December, a package left in a city park, with the stolen driver's license of Nancy Fox, and a doll. Every item went to the F.B.I. Laboratory in Quantico, Virginia.",
       M([[-90, 38.5, 55], [-85, 38.3, 80]], geo="usa", pins=[dict(ll=WICH, name="Wichita", at=0.2, red=True), dict(ll=[-77.44, 38.52], name="FBI Laboratory", sub="Quantico, Virginia", at=0.4)],
         routes=[dict(pts=[WICH, [-90, 39.4], [-77.44, 38.52]], at=0.3, d=0.5, red=True)], sfx="whoosh"),
       FP(80, [[1.1, 0.5, 0.35], [1.35, 0.4, 0.42]], hl=[HL([0.195, 0.45, 0.43, 0.505], 0.35, 0.35)])),
    vo("b38", "Envelopes, index cards, plastic bags, tape. The lab examined them all for fingerprints. The reports came back without a name.",
       FP(85, [[1.4, 0.45, 0.6], [1.6, 0.45, 0.62]]),
       T(["ENVELOPES · INDEX CARDS", "PLASTIC BAGS · TAPE", "NAME · NONE"], left=True, sfx="tick")),
    vo("b38a", "Some of it was strange. Index cards he called B.T.K. Field Grams. A poem that threatened Landwehr by name. In the eleven months before his arrest he sent ten messages. Over thirty-one years, nineteen in all.",
       FP(80, [[1.3, 0.5, 0.62], [1.5, 0.5, 0.64]], hl=[HL([0.2, 0.633, 0.85, 0.665], 0.3, 0.35)]),
       S("messages from BTK, 1974–2005 · ten of them in his last eleven months", big="19", srcl="ABA Journal")),
    vo("b39", "In 2004, the case file also held a composite sketch of an unknown man, drawn from a witness's memory. It shows how little they had. A face that could have been anybody.",
       b4c, P("btk_composite", [[1.0, 0.5, 0.42], [1.12, 0.5, 0.4]], fit="print", grade="none", credit="FBI composite, 2004 (public domain)")),
    vo("b40", "And they missed one thing, hidden in plain sight. A word puzzle he mailed to KAKE in May held the letters of his own last name, next to the number of his house.",
       T(["R · A · D · E · R", "6220"], sfx="typewriter"),
       Q("...the letters R-A-D-E-R near 6220.", "Puzzle letter, May 2004 · as described by Biography.com")),
    vo("b41", "Nobody saw it in time. But with every package, he was taking a little more risk. In January 2005, he took one too many.",
       b4d, tail=1.5),

    # ================= CHAPTER 5 · THE FLOPPY DISK =================
    card("Chapter Five", "The Floppy Disk", id="ch5"),
    vo("b42", "January 2005. A postcard arrives at KAKE. It sends police to a cereal box left beside a country road. Inside are papers, jewelry, and a doll. And the postcard asks a question of its own. Had they got the box he left at Home Depot?",
       T(["JANUARY 2005", "A POSTCARD TO KAKE-TV"], left=True),
       P("btk_aerial", [[1.2, 0.3, 0.6], [1.35, 0.28, 0.62]], grade="bw", credit="Quintin Soloviev, CC BY 4.0")),
    vo("b43", "They hadn't. About two weeks earlier, a Home Depot employee had found a cereal box with writing on it in the bed of his pickup truck, and thrown it away. Police went and dug it out.",
       EV("btk_typewriter2", "The cereal box", dict(item="cereal box + notes", case="BTK", date="01/2005", desc="left in a pickup truck"), sub="Recovered from the trash at a Wichita Home Depot.", label=REP)),
    vo("b44", "Inside was the question. Can I communicate with Floppy and not be traced to a computer. Be honest. If it was safe, he told them, run a classified ad in the Eagle. Rex, it will be OK.",
       DOC(["MESSAGE FOUND IN THE CEREAL BOX"], ["Can I communicate with Floppy and not be traced to a computer.", "Be honest.", "[Answer by ad in the Wichita Eagle:]", "Rex, it will be OK."], hl=[dict(line=0, at=0.15, d=0.35), dict(line=3, at=0.7, d=0.2)],
           kb=[[1.0, 0.5, 0.4], [1.2, 0.5, 0.42]], credit="Text as quoted in later reporting (Oxygen, ABA Journal)"),
       b5a),
    vo("b45", "The store had security cameras. On the tape, a man in a black Jeep Grand Cherokee walked around the pickup. It wasn't a name. But now they knew what he drove. The Jeep went up on the board.",
       b5b,
       P("btk_postoffice", [[1.04, 0.5, 0.6], [1.12, 0.5, 0.65]], grade="bw", credit="Staryu, CC0", label=REP)),
    vo("b46", "On January twenty-eighth, the ad ran in the Eagle. Rex, it will be OK. It was a lie, and Landwehr knew it.",
       b5c, T(["THE WICHITA EAGLE · CLASSIFIEDS", "\"REX, IT WILL BE OK\""], sfx="typewriter"), tail=1.0),
    vo("b47", "On February sixteenth, a padded envelope arrived at KSAS, the Fox station in Wichita. Inside was a purple, one point four four megabyte Memorex floppy disk.",
       P("btk_floppy", [[1.0, 0.5, 0.5], [1.15, 0.5, 0.42]], fit="evidence", credit="DiscoA340, CC0", label=REP,
         ev=dict(id="BTK · DISK", date="02/16/2005", place="KSAS-TV, Wichita", status="TO FORENSICS")),
       b5d),
    vo("b47a", "A word-processing file carries more than its words. It quietly records where it was made, and who saved it last. Most people never look. Randy Stone did.",
       T(["FILE → PROPERTIES"], sfx="tick"),
       P("btk_floppy", [[1.4, 0.5, 0.2], [1.6, 0.5, 0.18]], grade="cool", credit="DiscoA340, CC0", label=REP)),
    vo("b48", "It went to the department's computer forensics examiner, Detective Randy Stone. On the disk was one file. It said: This is a test. But the disk had been used before. Something on it had been deleted.",
       DOC(["FLOPPY DISK · CONTENTS"], ["Test.A.rtf", "\"This is a test.\"", "[deleted file recovered]"], hl=[dict(line=1, at=0.3, d=0.3), dict(line=2, at=0.7, d=0.2)],
           kb=[[1.0, 0.5, 0.4], [1.2, 0.5, 0.42]], credit="RECONSTRUCTION · from later reporting"),
       P("btk_floppy2", [[1.2, 0.5, 0.35], [1.45, 0.5, 0.3]], credit="Peter Astbury, CC0", label=REP)),
    vo("b49", "Stone opened the properties of the deleted document. Two details. It had come from Christ Lutheran Church. And the last person to edit it was named Dennis.",
       b5e, b5f, tail=0.8),
    vo("b49a", "He had tried to clean the disk. But according to the investigators, his printer at home wasn't working, so he had taken the disk to his church, and used it on the computer there.",
       P("btk_church", [[1.3, 0.62, 0.45], [1.5, 0.62, 0.42]], grade="cool", credit="Staryu, CC0", label="Christ Lutheran Church")),
    vo("b49b", "Seven clues on the board. One question left. Who was Dennis?",
       CLUES(CL[:7], 8, sub="\"Dennis\""), tail=0.8),
    vo("b50", "It took minutes on the internet. Christ Lutheran Church had a website. The president of its congregation council was a man named Dennis Rader.",
       P("btk_church", [[1.04, 0.5, 0.55], [1.18, 0.45, 0.5]], credit="Staryu, CC0", loc="Christ Lutheran Church · Sedgwick County, Kansas"),
       SUS("DENNIS L. RADER", [("FROM", "deleted file on the disk"), ("CHURCH", "council president"), ("LIVES", "Park City, Kansas")], kicker="NAME FROM THE DISK")),
    vo("b51", "Rader was fifty-nine. He was married, with two grown children, and had been a Cub Scout leader. He had served four years in the Air Force, and spent fourteen years installing alarm systems for A.D.T.",
       P("btk_1963", [[1.0, 0.5, 0.4], [1.1, 0.5, 0.35]], fit="print", grade="bw", credit="Wichita Heights High School yearbook, 1963 (public domain)", loc="Dennis Rader · 1963"),
       P("btk_airman", [[1.0, 0.5, 0.4], [1.1, 0.5, 0.35]], fit="print", grade="bw", credit="U.S. Air Force (public domain)", lt=["Dennis Lynn Rader", "U.S. Air Force, 1966–1970"])),
    vo("b52", "Since 1991 he had worked for Park City as a compliance officer. He handled stray dogs and code complaints. Marine Hedge had been his neighbor.",
       P("btk_parkcity", [[1.04, 0.5, 0.5], [1.16, 0.4, 0.45]], credit="Staryu, CC0", loc="Park City, Kansas"),
       M([[-97.33, 37.76, 1600], [-97.33, 37.79, 2600]], geo="usa", pins=[dict(ll=PARK, name="Park City", sub="Rader's home town", at=0.3, red=True), dict(ll=WICH, name="Wichita", at=0.15)])),
    vo("b53", "Detectives drove past his house. In the driveway sat a black Jeep Grand Cherokee, registered to his son.",
       b5g, tail=1.2),
    vo("b54", "It still wasn't proof. A first name in a deleted file could be explained away. They needed his DNA, and they could not ask for it without warning him.",
       SUS("DENNIS L. RADER", [("AGE", "59"), ("JOB", "Park City compliance officer"), ("CAR", "black Jeep Grand Cherokee"), ("DNA", "none on file")], img="btk_airman", kicker="PERSON OF INTEREST", grade="bw")),
    vo("b55", "So they found it another way. Years earlier, his daughter had given a medical sample at a university clinic. It was still on file. With a court order, investigators obtained it.",
       P("btk_court", [[1.04, 0.5, 0.45], [1.14, 0.5, 0.4]], grade="cool", credit="FUBAR007, CC0", loc="Sedgwick County Courthouse, Wichita")),
    vo("b56", "Her DNA was compared with DNA found under Vicki Wegerle's fingernails in 1986. It was a familial match. A child shares half her DNA with each parent. The DNA pointed to her father.",
       b5h,
       CLUES(CL, 8, sub="DNA: familial match")),
    hold(2.0, BLACK(sfx={"src": "boom_hit", "vol": 0.45})),
    vo("b57", "On Friday, February twenty-fifth, 2005, shortly after noon, Dennis Rader was driving near his home in Park City when police cars boxed him in.",
       P("btk_parkcity", [[1.3, 0.3, 0.5], [1.5, 0.28, 0.5]], grade="cool", credit="Staryu, CC0"),
       SUS("DENNIS L. RADER", [("ARRESTED", "Feb. 25, 2005 · Park City"), ("CHARGES", "10 counts, first-degree murder")], img="btk_airman", stamp="ARRESTED", at=0.45, kicker="BTK", grade="bw")),
    vo("b58", "The next day, at City Hall, Chief Norman Williams faced the cameras and the families of the victims. The bottom line, he said. B.T.K. is arrested.",
       Q("The bottom line: BTK is arrested.", "Wichita Police Chief Norman Williams · February 26, 2005"),
       b5i),
    vo("b58a", "On February twenty-eighth, he was formally charged with ten counts of first-degree murder. His bail was set at ten million dollars.",
       T(["FEBRUARY 28, 2005", "10 COUNTS · FIRST-DEGREE MURDER", "BAIL · $10 MILLION"], left=True, sfx="tick")),
    vo("b59", "In the interview room, Rader talked, for hours. He confessed to all ten murders. The interview was recorded on seventeen DVDs. Landwehr would later say: We couldn't shut him up.",
       P("btk_interrog", [[1.0, 0.5, 0.5], [1.15, 0.6, 0.35]], fit="print", credit="U.S. Department of Justice / FBI (public domain)", lt=["Dennis Rader under interrogation", "Wichita, February 2005"]),
       Q("We couldn't shut him up.", "Lt. Ken Landwehr · ABA Journal, 2006")),
    vo("b60", "At one point, he asked Landwehr how he could have lied to him about the disk. He seemed offended that the police had not played fair. Landwehr's answer: Because I was trying to catch you.",
       P("btk_interrog", [[1.3, 0.62, 0.3], [1.5, 0.62, 0.28]], fit="print", grade="bw", credit="U.S. Department of Justice / FBI (public domain)"),
       Q("Because I was trying to catch you.", "Lt. Ken Landwehr to Rader · as reported"), tail=1.0),
    vo("b61", "Rader put it more simply. The floppy did me in.",
       Q("The floppy did me in.", "Dennis Rader · as quoted by the ABA Journal"), tail=1.2),
    vo("b62", "On June twenty-seventh, 2005, the day his trial was due to begin, Rader pleaded guilty to ten counts of first-degree murder. Then he described each killing to the court, calmly, in his own words.",
       P("btk_court2", [[1.04, 0.5, 0.5], [1.16, 0.45, 0.45]], credit="Xnatedawgx, CC BY-SA 4.0", loc="Sedgwick County Courthouse"),
       T(["JUNE 27, 2005", "GUILTY · 10 COUNTS"], left=True)),
    vo("b62a", "Relatives of his victims sat in the courtroom and listened. Some of them had waited more than thirty years to hear what had happened.",
       P("btk_court", [[1.04, 0.5, 0.5], [1.15, 0.5, 0.45]], grade="bw", credit="FUBAR007, CC0"), tail=0.8),
    vo("b63", "Kansas had no death penalty when the murders were committed. On August eighteenth, 2005, he was sentenced to ten consecutive life terms, with no chance of parole for at least one hundred and seventy-five years.",
       S("consecutive life sentences · August 18, 2005", big="10", srcl="Sedgwick County District Court", red=True),
       M(KS, geo="usa", hl=["Kansas"], pins=[dict(ll=WICH, name="Wichita", at=0.1), dict(ll=ELD, name="El Dorado Correctional Facility", sub="August 19, 2005", at=0.4, red=True)])),
    vo("b64", "Rader had spent thirty-one years believing the letters made him untouchable. Every message was a game he was sure he was winning. In the end, the police beat him at it. They wrote back. He had wanted, more than anything, to be famous. In the end, he got his wish, as a name on a charge sheet.",
       b5j),
    vo("b64a", "Ten people. Joseph Otero. Julie Otero. Josephine Otero. Joseph Otero the second. Kathryn Bright. Shirley Vian Relford. Nancy Fox. Marine Hedge. Vicki Wegerle. Dolores Davis.",
       b5k, tail=1.5),
    vo("b65", "What's left is a purple disk that holds one point four four megabytes. And a question that the man who called himself B.T.K. should never have asked.",
       P("btk_floppy", [[1.0, 0.5, 0.5], [1.3, 0.5, 0.45]], fit="evidence", credit="DiscoA340, CC0", label=REP,
         ev=dict(id="BTK · DISK", date="02/16/2005", place="KSAS-TV, Wichita", status="CASE CLOSED")),
       T(["\"CAN I COMMUNICATE WITH FLOPPY", "AND NOT BE TRACED?\""]), tail=2.5),
    end(["BTK", "Sources: FBI files on Dennis Rader (FBI Vault) · ABA Journal · Biography.com · AP and Lawrence Journal-World reporting, 2005",
         "Photographs: FBI, U.S. Air Force, Wichita Heights High School (public domain) · Wikimedia Commons contributors",
         "Music: Kevin MacLeod (incompetech.com), CC BY 3.0 · Narration: synthetic voice · Every fact is sourced in the description"]),
    brand(),
]

MUSIC = [
    dict(at="open", until="c05", src="mu_drone_d", vol=0.45, fin=30),
    dict(at="c05", until="ch1", src="mu_gathering_darkness", vol=0.3, fin=20),
    dict(at="b01", until="b05", src="mu_interloper", vol=0.24),
    dict(at="b05", until="ch2", src="mu_long_note_two", vol=0.26),
    dict(at="b11", until="b17", src="mu_dark_walk", vol=0.24),
    dict(at="b17", until="ch3", src="mu_echoes_of_time", vol=0.24),
    dict(at="b20", until="b26", src="mu_ossuary_air", vol=0.24),
    dict(at="b26", until="ch4", src="mu_long_note_three", vol=0.26),
    dict(at="b30", until="b37", src="mu_phantom_from_space", vol=0.24),
    dict(at="b37", until="ch5", src="mu_ossuary_turn", vol=0.24),
    dict(at="b42", until="b49", src="mu_static_motion", vol=0.24),
    dict(at="b50", until="b56", src="mu_unseen_horrors", vol=0.22),
    dict(at="b58", until="b62", src="mu_dark_fog", vol=0.22),
    dict(at="b62", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="c04", src="subhum", vol=0.22), dict(at="b29", src="subhum", vol=0.22), dict(at="b49", src="riser", vol=0.25), dict(at="b57", src="subhum", vol=0.25)]

save(dict(id="cb-btk", title="BTK", seq=SEQ, music=MUSIC, sfx=SFX, credits={}))
