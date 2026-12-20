"""THE ROSTOV RIPPER — the twelve-year Soviet manhunt for Andrei Chikatilo (Cold Case Board, Case Unsealed).
  python src/coldcase/films/cb-chikatilo.py && python scripts/coldcase_make.py cb-chikatilo --check
Facts and their sources: src/coldcase/films/cb-chikatilo.facts.md · media licences: cb-chikatilo.sources.md
Dignity rules: no victim photos, no description of the violence, victims as numbers/dates on cards; the wrongly accused
living private people are not named (only Aleksandr Kravchenko, executed 1983, who is named in the record).
"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cb_lib import *

# ---------------- helpers / places (lon, lat) ----------------
ROS, NCH, SHA, NSH = [39.7015, 47.2357], [40.1085, 47.4148], [40.2160, 47.7086], [39.9358, 47.7569]
DLH, KUN, LES, SUL = [40.2174, 47.8548], [40.186, 47.8668], [40.2166, 47.8408], [40.061, 47.894]
BAT, GUK = [39.7378, 47.1358], [39.9377, 48.0513]
MOS = [37.62, 55.75]
def RM(cam, w=1, **k):
    """regional map: Rostov oblast, railways highlighted amber, the Don in blue"""
    return M(cam, w=w, geo="rostov", water="rostov_water", hlw=["rail"], kx=0.68, **k)
NONEX = "Nonexyst, CC BY-SA 4.0"
ARG = "Vyacheslav Argenberg, CC BY 4.0"
BELT = "Pretenderrs, CC BY-SA 4.0 · shelterbelts from the air, Rostov oblast"
VERD = "Verdict of the Rostov Regional Court, Oct. 1992 (public domain)"
def VD(page, kb, hl=None, w=1, **k): return PDF(f"chik_verdict@{page}", kb, hl=hl, w=w, credit=VERD, **k)
GRAY = "#9aa3ab"

# ---------------- the wall ----------------
B = Board(of=8)

SEQ = []
def add(*blocks): SEQ.extend(blocks)

# ================= COLD OPEN =================
add(hold(3.6, T(["TUESDAY, NOVEMBER 6, 1990", "DONLESKHOZ STATION · ROSTOV REGION, USSR"]), id="open", chapter="Cold open"))
add(vo("c01", "A small railway halt in the south of Russia, in the first week of November. Forest on both sides of the track. At this time of year, the only people who walk out of those woods are mushroom pickers.",
       P("chik_lesostep2", [[1.05, 0.5, 0.5], [1.2, 0.46, 0.5]], grade="cool", credit=NONEX + " · Lesostep, the next halt down the line", loc="Rostov region · the line north of Shakhty"),
       P("chik_dlh_lane", [[1.05, 0.5, 0.55], [1.2, 0.5, 0.6]], grade="cool", credit=NONEX + " · Donleskhoz today")))
add(vo("c02", "An undercover police officer is watching the platform. A man comes out of the trees. He's in his fifties, in a suit and tie, carrying a nylon sports bag. He stops at a well, and washes his hands and face.",
       P("chik_dlh_street", [[1.1, 0.5, 0.5], [1.3, 0.55, 0.45]], grade="night", credit=NONEX + " · Donleskhoz"),
       P("chik_lesostep3", [[1.05, 0.5, 0.5], [1.25, 0.5, 0.5]], grade="night", credit=NONEX + " · Lesostep station")))
add(vo("c03", "The officer notices grass and soil on the elbows of his coat. A small red smear on his cheek. An injured finger. He asks for the man's papers. He has no grounds to hold him. He writes the name down, and lets him go.",
       EV("chik_passport", "The papers", dict(item="internal passport", case="—", date="11/06/1990", desc="name noted, man released"), sub="A Soviet internal passport, like the one the officer checked", label=REP, credit="Soviet internal passports · Greite, public domain"),
       tail=0.8))
add(vo("c04", "That routine report would end the largest manhunt in Soviet history. Because the name on it was already in the case files. Six years earlier, police had held this same man, with a knife and rope in his bag. And they had let him go.",
       RM([[40.0, 47.55, 1800], [40.2, 47.82, 5200]], pins=[dict(ll=DLH, name="Donleskhoz", sub="November 6, 1990", at=0.45, red=True), dict(ll=SHA, name="Shakhty", at=0.2), dict(ll=ROS, name="Rostov-on-Don", at=0.1)], sfx="whoosh"),
       BLACK(w=0.5, sfx={"src": "boom1_far", "vol": 0.45}), tail=1.0))
add(vo("c05", "For twelve years, someone had been killing women and children along the railways of the Rostov region. For most of that time the Soviet press said almost nothing. Officially, according to many later accounts, a killer like this was something that happened in the capitalist West. Not here.",
       P("chik_r87bridge", [[1.05, 0.5, 0.5], [1.18, 0.55, 0.5]], grade="archive", credit=ARG + " · Rostov-on-Don, 1987", loc="Rostov-on-Don · 1980s"),
       T(["NO PUBLIC WARNING", "\"SERIAL KILLER\": A WESTERN PROBLEM"], left=True)))
add(vo("c06", "How did a man who was already in the files stay free for six more years? The answer starts with a different man. And a bridge in a coal town, in 1978.",
       P("chik_bridge2", [[1.05, 0.5, 0.5], [1.25, 0.5, 0.5]], grade="cool", credit=NONEX + " · the Grushevka bridge, Shakhty"), tail=1.2))
add(opener("CASE FILE 05 · ROSTOV REGION, USSR · 1978–1990", "The hunt for a killer the state said could not exist"))
add(title("THE ROSTOV RIPPER", "Twelve years hunting Andrei Chikatilo"))

# ================= CHAPTER 1 · THE WRONG MAN =================
add(card("Chapter One", "The Wrong Man", id="ch1"))
B.photo("p_bridge", "chik_bridge", 1000, 290, 400, cap="Grushevka bridge", grade="archive")
B.card("v1978", 1550, 270, 480, title="DEC 22, 1978", lines=["Yelena Zakotnova, 9", "Shakhty · found Dec 24"])
B.note("n_who", 1000, 690, 240, lines=["WHO", "OWNED", "THE HUT?"])
s_ch1a = B.shot([[1300, 420, 1.05], [1350, 440, 1.15]], note="Shakhty · December 1978")
add(vo("c07", "Shakhty. A coal-mining town about seventy-five kilometres north of Rostov-on-Don. On December 22nd, 1978, a nine-year-old girl, Yelena Zakotnova, did not come home. Two days later she was found in the Grushevka river, under a bridge in the town.",
       P("chik_shakhty_view", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.55]], grade="archive", credit="AllenHansen, public domain · Shakhty", loc="Shakhty · Rostov region"),
       s_ch1a))
add(vo("c08", "The police had leads. Spots of blood in the snow, by a fence on a quiet lane. Her schoolbag, on the river bank at the end of that lane. Neighbours who said the owner of a run-down hut there had been in it that evening. And a witness who had seen a man talking to the girl at a bus stop, and described him in detail.",
       P("chik_hut", [[1.05, 0.5, 0.5], [1.25, 0.45, 0.45]], grade="archive", credit=NONEX + " · the ruins of the hut, Mezhevoy Lane, Shakhty"),
       P("chik_bridge", [[1.05, 0.5, 0.5], [1.2, 0.55, 0.55]], grade="cool", credit=NONEX)))
add(vo("c09", "The hut had been bought that year by a teacher at Technical School Number Thirty-Three, who had just moved to Shakhty. Police questioned him. Then they stopped. Because they had found someone better.",
       P("chik_school33", [[1.05, 0.5, 0.5], [1.18, 0.55, 0.5]], grade="archive", credit=NONEX + " · Technical School No. 33, Shakhty"), tail=0.6))
B.card("s_krav", 420, 360, 560, title="SUSPECT · 1978", lines=["Aleksandr Kravchenko, 25", "labourer · prior conviction", "alibi: home with wife"])
B.string("s_krav", "v1978")
s_ch1b = B.shot([[700, 420, 1.0], [600, 400, 1.3]])
add(vo("c10", "Aleksandr Kravchenko was twenty-five, a labourer, with a record. Years earlier he had served a prison sentence for the rape and murder of a girl. To the police, he was the obvious man.",
       s_ch1b,
       SUS("ALEKSANDR KRAVCHENKO", [("AGE", "25"), ("RECORD", "1970 murder, served sentence"), ("ALIBI", "at home, Dec 22"), ("STATUS", "arrested")], kicker="FIRST SUSPECT · SHAKHTY 1978", file="CASE 1978")))
add(vo("c11", "He had an alibi. His wife and a friend of hers said he had been at home with them all afternoon. Then the police threatened the wife with a charge as an accomplice, and the friend with perjury. Both changed their statements. On February 16th, 1979, Kravchenko confessed.",
       DOC(["STATEMENTS · KRAVCHENKO CASE", "as described in later accounts"], ["Wife: he was at home with us all afternoon.", "Friend: confirms.", "— after threats of charges —", "Both: he came home late that evening.", "Feb 16, 1979: the suspect confesses."],
           hl=[dict(line=0, at=0.1, d=0.25), dict(line=3, at=0.55, d=0.25)], kb=[[1.0, 0.5, 0.35], [1.2, 0.5, 0.4]], label=RECON),
       T(["FEBRUARY 16, 1979", "CONFESSION"], left=True)))
add(vo("c12", "At his trial he took the confession back. He said it had been forced out of him. He was convicted anyway. The case went back and forth through the courts. In the end, under pressure from the girl's relatives, he was sentenced to death.",
       P("chik_court", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="archive", credit="Alexander Roumega, CC BY-SA 3.0 · Rostov Regional Court")))
B.stamp("s_krav", "CONVICTED")
s_ch1c = B.shot([[420, 400, 1.5], [460, 420, 1.6]])
add(vo("c13", "Aleksandr Kravchenko was executed by firing squad in July 1983. He had not killed Yelena Zakotnova. In 1990, his sentence was overturned. He had been dead for seven years.",
       s_ch1c, BLACK(w=0.5, sfx={"src": "boom1_far", "vol": 0.4}), tail=1.4))
add(vo("c14", "And the teacher who owned the hut? In 1981 he left teaching, after complaints from pupils, and became a supply clerk for a factory in Rostov. The job meant travel. Trains, buses, stations, all over the Soviet Union. Remember him.",
       P("chik_rostov_old", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="archive", credit="Rostov-Glavny station, early 20th c. · public domain"),
       P("chik_hut", [[1.3, 0.5, 0.45], [1.45, 0.5, 0.42]], grade="bw", credit=NONEX), tail=1.2))

# ================= CHAPTER 2 · THE FOREST STRIP =================
add(card("Chapter Two", "The Forest Strip", id="ch2"))
add(vo("c15", "In the summer of 1982, bodies began to turn up across the Rostov region. Most were found in the lesopolosa, the forest strips. Long lines of trees planted across the open steppe in Soviet times, to break the wind. They run beside the fields, the roads, and the railways.",
       P("chik_belt1", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="archive", credit=BELT),
       P("chik_lesostep4", [[1.05, 0.5, 0.5], [1.2, 0.35, 0.55]], grade="cool", credit=NONEX + " · trees beside the line, Lesostep")))
B.card("v1982", 2120, 270, 440, title="1982", lines=["7 victims", "ages 9 to 18", "boys and girls"])
B.photo("p_belt", "chik_belt2", 2650, 290, 400, cap="the forest belts", grade="archive")
s_ch2a = B.shot([[2000, 420, 0.95], [2200, 330, 1.1]])
add(vo("c16", "In 1982 alone, the record now shows, seven children and teenagers were killed, between the ages of nine and eighteen. Boys and girls. Many of them had last been seen at a bus stop, or a railway station.",
       s_ch2a))
add(vo("c17", "At first, nobody linked them. A girl here, a boy there, in different districts, months apart. And in the Soviet system, as many accounts of the case point out, a single murder was a case to close. A series of murders was a political problem.",
       P("chik_belt2", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="bw", credit=BELT),
       P("chik_dlh_lane", [[1.1, 0.5, 0.5], [1.25, 0.5, 0.45]], grade="bw", credit=NONEX + " · Donleskhoz")))
add(vo("c18", "By January 1983, four of the killings had been tentatively linked. A team from Moscow, led by Major Mikhail Fetisov, came to Rostov. In March, Fetisov put a forensic specialist named Viktor Burakov in charge of the hunt.",
       T(["MARCH 1983", "VIKTOR BURAKOV · FORENSIC SPECIALIST", "IN CHARGE OF THE HUNT"], left=True),
       P("chik_rostov_junction", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="cool", credit="Alexandr (alvox-in), CC BY 2.0 · Rostov-on-Don railway junction")))
B.tag("t_burakov", 2120, 790, "V. BURAKOV · LEAD", w=440)
B.card("v1983", 2120, 580, 440, title="1983", lines=["8 victims", "6 linked by Sept."])
B.string("v1982", "v1983")
s_ch2b = B.shot([[2120, 560, 1.2], [2120, 680, 1.3]])
add(vo("c19", "In April, Burakov was called to a field outside Novoshakhtinsk, where a ten-year-old girl had been found. He recognised the pattern from the other files. He said later that, standing there, any doubt about a single killer disappeared.",
       s_ch2b,
       RM([[39.95, 47.6, 3200], [39.94, 47.74, 5200]], pins=[dict(ll=NSH, name="Novoshakhtinsk", sub="April 1983", at=0.3, red=True), dict(ll=SHA, name="Shakhty", at=0.15)], sfx="whoosh")))
add(vo("c20", "On September 6th, 1983, the prosecutor's office formally linked six murders to one unknown killer. Inside the police, the case came to be known by the place the bodies were found. Lesopolosa. Forest Strip.",
       VD(1, [[1.6, 0.5, 0.82], [1.85, 0.5, 0.82]], hl=[HL([0.36, 0.795, 0.66, 0.83], 0.35, 0.3)]),
       T(["«ЛЕСОПОЛОСА»", "LESOPOLOSA · \"FOREST STRIP\""])))
add(vo("c21", "But who were they looking for? The theories, according to later accounts, ran from a gang harvesting organs, to a satanic cult, to a man who was mentally ill. Most of the effort went into the last one.",
       P("chik_shakhty_street", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="bw", credit="Elena Vainer, public domain · Sovetskaya Street, Shakhty")))
B.note("n_index", 1000, 1150, 240, lines=["CARD", "INDEX:", "every man", "checked"])
B.card("s_fools", 420, 880, 560, title="\"THE FOOLS' CASE\"", lines=["young men, intellectually", "disabled · confessed after", "long interrogations"])
s_ch2c = B.shot([[700, 1000, 0.85], [500, 900, 1.2]])
add(vo("c22", "Police went through psychiatric hospitals. Convicted sex offenders. Men who had been prosecuted for homosexuality, still a crime in the Soviet Union. Each name was checked, and logged on an index card.",
       s_ch2c))
add(vo("c23", "And then the confessions started.", BLACK(sfx={"src": "typewriter", "vol": 0.3, "at": 0.2}), tail=0.8))
add(vo("c24", "From September 1983, several young men confessed to the murders. Most of them were intellectually disabled. They confessed after long and often brutal interrogations. Inside the investigation, the file on them later got a blunt nickname. The fools' case.",
       SUS("\"THE FOOLS' CASE\"", [("WHO", "several young men"), ("NOTE", "intellectually disabled"), ("HOW", "long, brutal interrogations"), ("FROM", "September 1983")], kicker="CONFESSED · NOT NAMED HERE", file="CASE 1983")))
add(vo("c25", "It fell apart for the simplest of reasons. While the suspects sat in their cells, the killings went on. A young woman in Shakhty in October. A fourteen-year-old boy, lured off a train near Novocherkassk, on December 27th.",
       P("chik_nvch_pano", [[1.05, 0.5, 0.5], [1.2, 0.6, 0.5]], grade="cool", credit="Pavljenko, CC BY-SA 4.0 · Novocherkassk station"),
       RM([[40.1, 47.45, 3000], [40.12, 47.5, 4200]], pins=[dict(ll=NCH, name="Novocherkassk", sub="December 27, 1983", at=0.4, red=True), dict(ll=SHA, name="Shakhty", sub="October 1983", at=0.2, red=True)])))
add(vo("c26", "Three gay men and a convicted sex offender, caught up in the investigation, took their own lives.",
       T(["4 SUICIDES", "AMONG MEN CAUGHT UP IN THE INVESTIGATION"]), tail=1.2))
add(vo("c27", "And one thing, at least, the investigators had seen. Again and again, the victims had been last seen near a station. The killer, it seemed, travelled by train.",
       None, tail=0.4))
B.doc("map", "chik_boardmap", 1600, 960, 860)
B.string("map", "v1982"); B.string("map", "v1983")
B.clue("Bodies near the railway")
SEQ[-1]["shots"] = [B.shot([[1600, 960, 1.1], [1600, 900, 0.75]]), P("chik_rostov_tovar", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="cool", credit="GennadyL, CC0 · Rostov-Tovarny station")]
add(vo("c28", "In 1984, the man they were hunting would kill fifteen people. More than in any year before or after. And in September, the police would have him in a cell.",
       S("victims in 1984 · the worst year", n=15, srcl="Rostov Regional Court verdict, 1992 · Conradi (1992)", red=True), tail=1.5))

# ================= CHAPTER 3 · TYPE AB =================
add(card("Chapter Three", "Type AB", id="ch3"))
add(vo("c29", "Two women in Rostov's Park of Aviators, in January and February. A young woman and her ten-year-old daughter, in a wood outside Shakhty, in May. The pattern was plain now. Bus stops. Railway stations. A man who talked to people, and walked with them.",
       P("chik_aviators", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="cool", credit="Nonexyst, CC BY 4.0 · Park of Aviators, Rostov-on-Don", loc="Park of Aviators · Rostov-on-Don")))
add(vo("c30", "In March 1984 he made a mistake. A ten-year-old boy, Dmitry Ptashnikov, was led away from a stamp kiosk in Novoshakhtinsk. Several people saw the man walking with him, and gave the police detailed descriptions.",
       RM([[39.95, 47.6, 3000], [39.94, 47.76, 5600]], pins=[dict(ll=NSH, name="Novoshakhtinsk", sub="March 24, 1984", at=0.35, red=True)], sfx="whoosh"),
       T(["MARCH 24, 1984", "WITNESSES SAW THE MAN WITH THE BOY"], left=True)))
add(vo("c31", "And this time, the killer had left traces. A footprint. And semen, on the boy's clothing. The laboratory typed it. Group AB. That, the investigators concluded, was the killer's blood group.",
       EV("chik_labslip", "Group AB", dict(item="serology", case="Lesopolosa", date="03/1984", desc="group AB (IV)"), sub="The one hard clue the hunt would trust for six years", label=RECON)))
B.card("c_ab", 2950, 880, 500, title="LAB · 1984", lines=["semen type: AB", "= killer's blood group?"])
B.card("c_wit", 2950, 1260, 500, title="WITNESSES · 1984", lines=["man with boy, Novoshakhtinsk", "description, composite"])
B.string("c_ab", "map"); B.string("c_wit", "map")
B.clue("Killer's group: AB")
s_ch3a = B.shot([[2700, 1050, 0.9], [2950, 1000, 1.15]])
add(vo("c32", "In the Soviet numbering, AB was group four, the rarest of the blood groups. From now on, every suspect would be checked against it.",
       s_ch3a))
B.clue("Witness description")
s_ch3b = B.shot([[2950, 1260, 1.3], [2900, 1200, 1.2]])
add(vo("c33", "In mid-September 1984, two plainclothes officers at a Rostov bus station noticed a middle-aged man. He was going from one young woman to the next, trying to start conversations.",
       P("chik_rostov_st", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="archive", credit="G. A. Lipunov, CC0 · Rostov-on-Don station area", loc="Rostov-on-Don · September 1984"),
       s_ch3b))
add(vo("c34", "They followed him through the city, as he moved from one crowd to the next. At the central market, they stopped him. In his briefcase was a knife with a twenty-centimetre blade, and lengths of rope.",
       P("chik_rostov_junction", [[1.1, 0.5, 0.5], [1.3, 0.45, 0.5]], grade="bw", credit="Alexandr (alvox-in), CC BY 2.0 · Rostov-on-Don"),
       T(["BRIEFCASE:", "KNIFE · 20 CM BLADE", "ROPE"], left=True, sfx="tick")))
add(vo("c35", "His name was Andrei Romanovich Chikatilo. Forty-seven. Married, a father of two, a member of the Communist Party, a supply clerk. Before that, a teacher. In Shakhty, years before, he had owned a hut on a quiet lane.",
       SUS("ANDREI R. CHIKATILO", [("AGE", "47"), ("JOB", "supply clerk · ex-teacher"), ("PARTY", "Communist Party member"), ("SHAKHTY", "owned a hut, 1978")], img="chik_mug", kicker="DETAINED · SEPTEMBER 1984", file="LESOPOLOSA")))
B.polaroid("s_chik", 2400, 1060, 300, img="chik_mug", cap="A. CHIKATILO · 1984", grade="bw")
B.string("s_chik", "c_wit")
s_ch3c = B.shot([[2650, 1100, 1.0], [2400, 1060, 1.35]])
add(vo("c36", "He matched the description from March. He had no good account of what he was doing. And he was under investigation for petty theft at a former job, which gave the police the right to hold him.",
       s_ch3c))
add(vo("c37", "They took a blood sample. The result came back. Group A. Not AB.",
       BLACK(sfx={"src": "tick", "vol": 0.4, "at": 0.3}), tail=1.0))
B.stamp("s_chik", "RULED OUT")
s_ch3d = B.shot([[2600, 1000, 1.1], [2450, 1060, 1.45]], focus=["s_chik", "c_ab"])
add(vo("c38", "To the investigators, that seemed to settle it. The killer was AB. This man was A. His name went into the card index, which would grow to more than twenty-five thousand names.",
       s_ch3d,
       S("names in the investigators' card index by 1990", big="25,000+", srcl="Krivich & Olgin (1993), via Wikipedia")))
add(vo("c39", "He was convicted of the theft, expelled from the Party, and sentenced to a year. He was released on December 12th, 1984, after three months.",
       T(["DECEMBER 12, 1984", "RELEASED"], left=True), tail=0.8))
add(vo("c40", "What nobody in Rostov understood yet was that the test had misled them. Years later, Chikatilo's semen would test as AB, while his blood and saliva were group A. A forensic expert at his trial called it a rare paradox. Other experts have argued it was far more likely a flaw in Soviet laboratory work.",
       DOC(["BLOOD GROUP · A. R. CHIKATILO"], ["Blood, 1984: group A", "Blood, 1990: group A", "Semen, 1990: group AB", "Trial expert: a rare \"paradoxical secretion\"", "Critics: likely a laboratory reagent error"],
           hl=[dict(line=0, at=0.08, d=0.2), dict(line=2, at=0.4, d=0.2), dict(line=4, at=0.75, d=0.2)], kb=[[1.0, 0.5, 0.35], [1.2, 0.5, 0.4]], label=RECON, credit="As described in Cullen (1994), via Wikipedia")))
add(vo("c41", "Either way, the one clue the hunt trusted most had just cleared its killer. In October 1984, prosecutors linked twenty-three murders into one case, and dropped the charges against the young men who had confessed.",
       None))
B.stamp("s_fools", "RULED OUT")
SEQ[-1]["shots"] = [B.shot([[420, 880, 1.45], [500, 900, 1.3]])]
add(vo("c42", "In the years after his release, according to later reporting, he killed twenty-one more people.",
       S("victims after his release in December 1984", n=21, srcl="The Moscow Times, 1992", red=True), tail=0.6))
add(vo("c43", "They had had him. And they had let him go.",
       CLUES(["Bodies near the railway", "Killer's group: AB", "Witness description"], 8, sub="and the man they released"), tail=1.6))

# ================= CHAPTER 4 · THE PROFILE =================
add(card("Chapter Four", "The Profile", id="ch4"))
add(vo("c44", "In January 1985 Chikatilo moved with his family to Novocherkassk, and took a job in the supply department of the electric locomotive works. He was careful now. That year, the killings in the Rostov region almost stopped.",
       P("chik_nevz", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="archive", credit="Artemka, public domain · Novocherkassk Electric Locomotive Works", loc="Novocherkassk"),
       P("chik_nvchflat", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="archive", credit=NONEX + " · Gvardeyskaya Street 36, Novocherkassk")))
add(vo("c45", "One of the two murders that year happened near Moscow, in August, during an international youth festival. Investigators guessed the killer had flown there. They went through every Aeroflot passenger list between Rostov and Moscow for those weeks. He had taken the train.",
       M([[39, 51, 60], [38.5, 53.5, 95]], geo="world", pins=[dict(ll=MOS, name="Moscow", sub="August 1, 1985", at=0.4, red=True), dict(ll=ROS, name="Rostov-on-Don", at=0.15)], routes=[dict(pts=[ROS, [39.5, 50.5], MOS], at=0.25, d=0.5)], sfx="whoosh"),
       T(["AEROFLOT · ROSTOV–MOSCOW", "PASSENGER LISTS CHECKED", "HE HAD TAKEN THE TRAIN"], left=True, sfx="tick")))
add(vo("c46", "In November 1985, the Russian prosecutor's office put a senior investigator, Issa Kostoyev, in charge of the whole case. By then, fifteen prosecutors and twenty-nine detectives were working on nothing else.",
       P("chik_kostoyev", [[1.0, 0.5, 0.4], [1.08, 0.5, 0.38]], fit="print", grade="bw", credit="Press service of the Federation Council, CC BY 4.0 · Issa Kostoyev (later photo)", lt=["Issa Kostoyev", "senior investigator, prosecutor's office · from Nov. 1985"]),
       T(["15 PROSECUTORS", "29 DETECTIVES", "ONE CASE"], left=True)))
B.polaroid("s_kost", 560, 1230, 240, img="chik_kostoyev", cap="I. KOSTOYEV", grade="bw")
B.chart("ch_ops", 1650, 1520, 640, title="OTHER CRIMES SOLVED ON THE WAY", bars=[["murders", 95], ["assaults", 140], ["rapes", 245], ["other", 582, True]])
s_ch4a = B.shot([[1100, 1300, 0.62], [1650, 1500, 0.95]])
add(vo("c47", "In December 1985, the hunt became a full operation, under the control of the Communist Party's Central Committee. Its scale is hard to take in.",
       P("chik_r87bridge", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.45]], grade="archive", credit=ARG + " · Rostov-on-Don, 1987")))
add(vo("c48", "Over the life of the investigation, about half a million people were checked. Five thousand eight hundred and forty-five were put on a special register. A hundred and sixty-three thousand drivers were checked. And along the way, police solved more than a thousand other crimes. Ninety-five of them murders.",
       S("people checked over the life of the investigation", big="≈ 500,000", size=150, srcl="Russian-language Wikipedia; The Moscow Times, 1992"),
       s_ch4a, w=1))
add(vo("c48b", "And yet the man they wanted was not hiding from any of it. He was already in their card index. Filed, with a note that his blood was the wrong type.",
       None, tail=0.6))
SEQ[-1]["shots"].append(B.shot([[2400, 1060, 1.1], [2420, 1060, 1.4]], focus=["s_chik", "c_ab"]))
add(vo("c49", "Burakov did something no Soviet investigator had done in a case like this. He asked a psychiatrist for help. Doctor Aleksandr Bukhanovsky was given every crime-scene and medical report, and asked to describe the man who could have done this.",
       DOC(["REQUEST TO A PSYCHIATRIST · 1985", "as described in later accounts"], ["To: Dr. A. O. Bukhanovsky, psychiatrist, Rostov-on-Don", "Materials: all crime-scene and medical examiners' reports", "Task: a psychological portrait of the unknown killer"],
           hl=[dict(line=2, at=0.4, d=0.3)], kb=[[1.0, 0.5, 0.3], [1.2, 0.5, 0.32]], label=RECON)))
add(vo("c50", "His profile ran to sixty-five pages, by one account. It said the killer was probably a man between forty-five and fifty. Educated. Very likely married, possibly with children. Sexually inadequate, and violent because of it. A man with a painful, isolated childhood.",
       T(["MALE · 45 TO 50", "EDUCATED · LIKELY MARRIED", "SEXUALLY INADEQUATE", "PAINFUL, ISOLATED CHILDHOOD"], left=True, sfx="tick", w=1.2),
       P("chik_mug", [[1.0, 0.5, 0.4], [1.08, 0.5, 0.38]], fit="print", grade="bw", credit="USSR government mugshot, 1990 · public domain")))
B.card("c_prof", 3250, 480, 480, title="PROFILE · 1985", lines=["male, 45-50, educated", "married · lonely childhood", "job makes him TRAVEL"])
B.string("c_prof", "map")
B.clue("Profile: he travels")
s_ch4b = B.shot([[3000, 500, 1.0], [3250, 480, 1.3]])
add(vo("c51", "And because so many killings happened on weekdays, near stations, across the whole region, Bukhanovsky argued that the man's work made him travel. Someone tied to a production schedule.",
       s_ch4b))
add(vo("c51b", "The real man fit it closely. Andrei Chikatilo was born in 1936 in a village in Soviet Ukraine, into famine, and then war. At school he was mocked and bullied. He was also a model student, and an ardent young Communist. His marriage, in 1963, was arranged by his sister. He had two children, and a degree in Russian literature.",
       P("chik_mug", [[1.0, 0.5, 0.4], [1.1, 0.5, 0.36]], fit="print", grade="bw", credit="USSR government mugshot, 1990 · public domain"),
       T(["BORN 1936 · YABLUCHNE, SOVIET UKRAINE", "MARRIED 1963 · TWO CHILDREN", "DEGREE: RUSSIAN LITERATURE, 1970"], left=True)))
add(vo("c52", "But a profile doesn't give you a name. In 1986, the killer almost seemed to vanish. Investigators argued over the few cases that might be his. That year, Burakov spent three weeks in hospital, with nervous exhaustion.",
       P("chik_belt1", [[1.2, 0.4, 0.5], [1.4, 0.4, 0.55]], grade="bw", credit=BELT), tail=0.8))
add(vo("c52b", "Burakov said later that for years his head constantly ached. On any train or bus, he caught himself wondering whether the man beside him was the one.",
       P("chik_rostov_eve", [[1.2, 0.4, 0.5], [1.4, 0.35, 0.5]], grade="bw", credit="Vadim Anokhin, CC BY-SA 3.0 · Rostov-Glavny"), tail=0.8))
add(vo("c53", "Chikatilo hadn't stopped. In 1987 he killed three boys, in the Urals, in Ukraine, and near Leningrad. Each time he was away on business. None of those murders was linked to Rostov.",
       M([[42, 52, 26], [42, 54, 30]], geo="world", pins=[dict(ll=[59.9, 56.8], name="Revda, Urals", sub="May 1987", at=0.2, red=True), dict(ll=[35.14, 47.84], name="Zaporizhzhia", sub="July 1987", at=0.4, red=True, side="l"), dict(ll=[30.3, 59.94], name="Leningrad", sub="September 1987", at=0.6, red=True, side="l"), dict(ll=ROS, name="Rostov", at=0.1)])))
add(vo("c53b", "Somewhere in the card index, among more than twenty-five thousand names, his was still there. Filed under the wrong blood group.",
       None, tail=1.0))
SEQ[-1]["shots"].append(B.shot([[2400, 1060, 1.25], [2420, 1060, 1.5]]))
add(vo("c54", "In 1988 the killings came back to the region, near the stations again. A circular reached the investigators that year, warning that in very rare cases a man's blood group can differ from the group found in his other body fluids. Nobody went back to the name from 1984.",
       DOC(["CIRCULAR · 1988", "as described in Cullen (1994)"], ["In extremely rare cases, a person's blood group", "may differ from the group of his semen and saliva."], hl=[dict(line=1, at=0.3, d=0.35)], kb=[[1.0, 0.5, 0.3], [1.25, 0.5, 0.3]], label=RECON),
       None))
B.set("s_chik", dim=True)
SEQ[-1]["shots"].append(B.shot([[2400, 1060, 1.2], [2450, 1060, 1.45]], focus=["s_chik"]))
add(vo("c55", "By 1989, under Gorbachev's glasnost, newspapers were writing about the case openly. Fetisov warned his officers that people would be fired if the killer wasn't caught. And in 1990, he killed eight more.",
       T(["1989 · GLASNOST", "THE PAPERS WRITE ABOUT THE CASE"], left=True),
       None))
B.set("s_chik", dim=False)
B.chart("ch_vy", 640, 1680, 820, title="VICTIMS PER YEAR (TRIED)", bars=[["78", 1], ["81", 1], ["82", 7], ["83", 8], ["84", 15, True], ["85", 2], ["86", 0], ["87", 3], ["88", 3], ["89", 5], ["90", 8, True]])
SEQ[-1]["shots"].append(B.shot([[1000, 1600, 1.0], [900, 1650, 1.1]]))
add(vo("c56", "Burakov came up with a new plan. It was built around the one thing they had known for years. The railway.",
       P("chik_lesostep1", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="cool", credit=NONEX + " · Lesostep station"), tail=1.4))

# ================= CHAPTER 5 · DONLESKHOZ =================
add(card("Chapter Five", "Donleskhoz", id="ch5"))
add(vo("c57", "Many of the bodies had been found near stations on one line through the region. Burakov's idea was to flood the big stations with uniformed police. So many that the killer couldn't miss them. And to make three small halts look empty.",
       RM([[39.95, 47.5, 1700], [40.05, 47.6, 1900]], pins=[dict(ll=ROS, name="Rostov-on-Don", sub="uniformed police", at=0.1), dict(ll=NCH, name="Novocherkassk", sub="uniformed police", at=0.2), dict(ll=SHA, name="Shakhty", sub="uniformed police", at=0.3)], sfx="whoosh")))
add(vo("c58", "The three were Kundryuchy, Donleskhoz and Lesostep, quiet stops on the line north of Shakhty. Undercover officers would watch them. Anyone who saw a man with a woman or a child was to stop him, and write down his name and passport number.",
       RM([[40.2, 47.8, 9000], [40.205, 47.852, 16000]], pins=[dict(ll=KUN, name="Kundryuchy", at=0.2, red=True, side="l", size=26), dict(ll=DLH, name="Donleskhoz", at=0.35, red=True, size=26), dict(ll=LES, name="Lesostep", at=0.5, red=True, size=26)]),
       P("chik_dlh_street", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="cool", credit=NONEX + " · Donleskhoz")))
B.card("c_trap", 2950, 1600, 480, title="OCT 27, 1990", lines=["360 officers, big stations", "plainclothes: Kundryuchy,", "Donleskhoz, Lesostep"])
B.string("c_trap", "map")
B.clue("Trap: three small halts")
s_ch5a = B.shot([[2400, 1300, 0.85], [2950, 1600, 1.2]])
add(vo("c59", "Three hundred and sixty officers were spread across the stations of the region. The operation began on October 27th, 1990.",
       s_ch5a))
add(vo("c59b", "For the first time, the trap was built around how the killer moved, not around what kind of man he was supposed to be.",
       P("chik_shakhtnaya", [[1.0, 0.5, 0.45], [1.12, 0.5, 0.45]], fit="contain", grade="cool", credit="HELLCAT46, CC BY-SA 4.0 · Shakhtnaya station, Shakhty")))
add(vo("c60", "Three days later, a sixteen-year-old boy was found at Donleskhoz. He had been killed ten days before the trap was set. That same day, another sixteen-year-old was lured off a train at a different station, and killed.",
       T(["OCTOBER 30, 1990", "DONLESKHOZ · A BOY, 16 · KILLED OCT. 17", "KIRPICHNAYA · A BOY, 16 · KILLED OCT. 30"], left=True),
       P("chik_dlh_forest", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="cool", credit=NONEX + " · forestry office, Donleskhoz")))
add(vo("c61", "On November 6th, he came back to Donleskhoz. He killed a twenty-two-year-old woman, Svetlana Korostik, in the woods near the station. Then he walked back to the platform.",
       P("chik_dlh_street2", [[1.05, 0.5, 0.5], [1.25, 0.5, 0.45]], grade="night", credit=NONEX + " · Donleskhoz"), tail=1.0))
add(vo("c62", "This is where the officer comes in. Sergeant Igor Rybakov. He saw a man in a suit and tie, not dressed for mushrooms, washing his hands at a well. Soil on his elbows. A red smear on his cheek. An injured finger.",
       T(["NOVEMBER 6, 1990", "SGT. IGOR RYBAKOV · PLAINCLOTHES", "DONLESKHOZ PLATFORM"], left=True),
       P("chik_lesostep3", [[1.2, 0.5, 0.5], [1.4, 0.45, 0.5]], grade="night", credit=NONEX + " · Lesostep station")))
add(vo("c63", "Rybakov checked his passport. The man was Andrei Chikatilo. With no grounds to arrest him, Rybakov let him go, and filed a routine report.",
       EV("chik_passport", "The report", dict(item="duty report", case="Lesopolosa", date="11/06/1990", desc="A. R. Chikatilo, stopped"), sub="Name, passport, a possible blood smear", label=REP, credit="Soviet internal passports · Greite, public domain", rot=2)))
add(vo("c64", "A week later, on November 13th, the woman's body was found. Investigators pulled every report on every man stopped near Donleskhoz in the days before. And there it was. A name some of them knew. Questioned in 1984. On a suspect list again in 1987.",
       None))
B.card("c_ryb", 2350, 1520, 500, title="REPORT · NOV 6, 1990", lines=["Sgt. Rybakov, Donleskhoz", "man in suit, from the woods", "name: CHIKATILO"])
B.string("c_ryb", "map"); B.string("c_ryb", "s_chik")
B.unstamp("s_chik"); B.stamp("s_chik", "PRIME SUSPECT")
B.clue("Rybakov's report")
SEQ[-1]["shots"] = [B.shot([[2000, 1300, 0.8], [2350, 1400, 1.2]], gap=0.6)]
add(vo("c65", "From November 14th, he was watched. On trains and buses, officers saw him strike up conversations with women and children travelling alone. When one of them moved away, he waited a few minutes, and tried someone else.",
       P("chik_nvch_pano", [[1.05, 0.3, 0.5], [1.2, 0.2, 0.5]], grade="night", credit="Pavljenko, CC BY-SA 4.0 · Novocherkassk station"),
       P("chik_rostov_eve", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], grade="night", credit="Vadim Anokhin, CC BY-SA 3.0 · Rostov-Glavny")))
add(vo("c66", "On November 20th, 1990, after six days, four plainclothes officers arrested him outside a café in Novocherkassk. He didn't resist.",
       P("chik_nvch_station", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="archive", credit="Artemka, public domain · Novocherkassk", loc="Novocherkassk · November 20, 1990"),
       None, tail=0.8))
SEQ[-1]["shots"].append(BLACK(w=0.5, sfx={"src": "boom_hit", "vol": 0.4}))
add(vo("c66b", "After his arrest, he insisted that the police had made a mistake. He complained that they had already arrested him once, back in 1984, for the same murders.",
       T(["\"YOU ARRESTED ME IN 1984", "FOR THE SAME MURDERS\""], left=True), tail=0.8))
add(vo("c67", "The middle finger of his right hand had a deep wound. Doctors concluded it was a human bite. The sixteen-year-old killed in late October had been a strong boy, and had fought back.",
       None))
B.note("n_bite", 3380, 1080, 220, lines=["BITE", "WOUND", "R. hand"])
B.string("n_bite", "s_chik")
B.clue("Bite wound")
SEQ[-1]["shots"] = [B.shot([[3000, 1050, 1.2], [3200, 1080, 1.4]])]
add(vo("c68", "But the case was still circumstantial. Under Soviet law, they had ten days to charge him or let him go. Issa Kostoyev questioned him every day. Chikatilo denied everything.",
       SUS("ANDREI R. CHIKATILO", [("AGE", "54"), ("JOB", "engineer, Rostov"), ("ARRESTED", "Nov 20, 1990"), ("STATUS", "denies everything")], img="chik_mug", kicker="IN CUSTODY · ROSTOV", file="LESOPOLOSA"),
       T(["10 DAYS", "TO CHARGE OR RELEASE"], left=True)))
add(vo("c69", "His blood was tested again. Group A, again. This time, the investigators also took a sample of his semen. It came back AB.",
       None, tail=0.6))
B.stamp("c_ab", "MATCH")
B.clue("Semen AB · blood A")
B.string("c_ab", "s_chik", col="#c0141e")
SEQ[-1]["shots"] = [B.shot([[2650, 1000, 1.3], [2700, 1000, 1.45]], focus=["c_ab", "s_chik"])]
add(hold(5.5, CLUES(["Bodies near the railway", "Killer's group: AB", "Witness description", "Profile: he travels", "Trap: three small halts", "Rybakov's report", "Bite wound", "Semen AB · blood A"], 8, sub="one man"), id="clues8"))
add(vo("c70", "With the deadline close, Burakov and Fetisov brought in the psychiatrist. Bukhanovsky sat down with Chikatilo and read him passages from the profile he had written five years earlier. A portrait of a man he had never met.",
       DOC(["PSYCHOLOGICAL PORTRAIT · 1985 · EXTRACTS", "as summarised in later accounts"], ["A man of 45 to 50", "A painful, isolated childhood", "Incapable of normal relations with women", "His work makes him travel"], hl=[dict(line=1, at=0.3, d=0.3)], kb=[[1.0, 0.5, 0.35], [1.2, 0.5, 0.38]], label=RECON)))
add(vo("c71", "Within a couple of hours, by the psychiatrist's account, Chikatilo broke down in tears, and began to talk. Years later, Kostoyev would dispute how much of the credit Bukhanovsky deserved.",
       P("chik_mug", [[1.0, 0.5, 0.35], [1.15, 0.5, 0.32]], fit="print", grade="bw", credit="USSR government mugshot, 1990 · public domain"), tail=1.0))
add(vo("c72", "He confessed to the thirty-six murders on the charge sheet. Then to more, that no one had connected to him. In all, he confessed to fifty-six. He led police to bodies that had never been found.",
       S("murders he confessed to", n=56, srcl="Cullen (1994), via Wikipedia"),
       RM([[40.0, 47.5, 1500], [40.0, 47.5, 1700]], pins=[dict(ll=ROS, name="Rostov-on-Don", at=0.1, red=True), dict(ll=NCH, name="Novocherkassk", at=0.2, red=True), dict(ll=SHA, name="Shakhty", at=0.3, red=True), dict(ll=NSH, name="Novoshakhtinsk", at=0.4, red=True, side="l"), dict(ll=DLH, name="Donleskhoz", at=0.5, red=True), dict(ll=BAT, name="Bataysk", at=0.6, red=True, side="l")])))
add(vo("c73", "One of them was the first. Yelena Zakotnova. Shakhty, December 1978. The murder an innocent man had already been shot for.",
       None, tail=1.6))
B.unstamp("s_krav"); B.stamp("s_krav", "INNOCENT")
B.unstamp("s_chik"); B.stamp("s_chik", "CHARGED")
B.string("s_chik", "v1978")
SEQ[-1]["shots"] = [B.shot([[1500, 650, 0.62], [800, 380, 1.25]], gap=0.5, hud=False)]
add(vo("c72b", "His wife visited him only once. She and their children were later given new names, and a new home, far from Rostov.",
       P("chik_nvchflat", [[1.2, 0.5, 0.5], [1.35, 0.5, 0.45]], grade="bw", credit=NONEX + " · Gvardeyskaya Street 36, Novocherkassk")))

# trial
add(vo("c74", "He was sent to the Serbsky Institute in Moscow, examined for sixty days, and found fit to stand trial. On April 14th, 1992, his trial opened in Rostov. It was the first major trial of the new, post-Soviet Russia.",
       P("chik_court", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.42]], grade="archive", credit="Alexander Roumega, CC BY-SA 3.0 · Rostov Regional Court", loc="Rostov-on-Don · April 14, 1992")))
add(vo("c75", "He sat in a large iron cage, built in a corner of Courtroom Number Five, to protect him from the victims' relatives. His head had been shaved, as a routine prison precaution.",
       T(["COURTROOM No. 5", "AN IRON CAGE"], left=True),
       Q("...a giant metal cage.", "The Moscow Times, 1992", size=60)))
add(vo("c76", "At times he shouted, sang, or refused to answer. Psychiatrists who testified said his behaviour in court was a calculated attempt to look insane.",
       P("chik_mug", [[1.3, 0.5, 0.35], [1.45, 0.5, 0.33]], fit="contain", grade="bw", credit="USSR government mugshot, 1990 · public domain")))
add(vo("c77", "The judge, Leonid Akubzhanov, said at the start that he wanted an open trial. Let this trial at least teach us something, he said, so that this will never happen anytime or anywhere again.",
       Q("Let this trial at least teach us something, so that this will never happen anytime or anywhere again.", "Judge Leonid Akubzhanov, 1992 · as quoted by Krivich & Olgin", size=54)))
add(vo("c78", "In October 1992, he was sentenced to death for fifty-two murders. The verdict lists them. Twenty-one boys. Fourteen girls. Seventeen young women.",
       VD(1, [[1.0, 0.5, 0.4], [1.25, 0.5, 0.22]], hl=[HL([0.13, 0.155, 0.43, 0.185], 0.4, 0.3)]),
       VD(2, [[1.5, 0.45, 0.3], [1.75, 0.45, 0.3]], hl=[HL([0.29, 0.255, 0.42, 0.28], 0.1, 0.2), HL([0.29, 0.285, 0.42, 0.31], 0.4, 0.2), HL([0.29, 0.315, 0.45, 0.34], 0.7, 0.2)]), tail=1.2))
add(vo("c79", "The judge also attacked the investigation, and the prosecutor's office above all, for the mistakes that had let Chikatilo stay free until 1990.",
       VD(3, [[1.2, 0.5, 0.45], [1.4, 0.5, 0.5]])))
B.strip("tl", 2350, 1870, 2300, marks=[["1978", "Shakhty"], ["1983", "Kravchenko shot"], ["1984", "held, released"], ["1985", "profile"], ["1990", "Donleskhoz"], ["1992", "trial"], ["1994", "executed"]], focus=4)
s_tl = B.shot([[2350, 1700, 0.8], [2350, 1830, 0.95]])
add(vo("c80", "The Supreme Court later found nine of the murders, the first among them, not sufficiently proven, but upheld the sentence. President Yeltsin refused clemency. On February 14th, 1994, Andrei Chikatilo was executed in Novocherkassk prison, with a single shot.",
       s_tl,
       T(["FEBRUARY 14, 1994", "NOVOCHERKASSK"], left=True), tail=1.4))

# ending
add(vo("c81", "Lesopolosa checked half a million people. It solved a thousand other crimes. Before it even began, the case had sent an innocent man to his death. In the end, it came down to a sergeant on a small platform, who thought a man in a suit had no business coming out of the woods.",
       B.shot([[BW / 2, BH / 2, 0.55], [BW / 2, BH / 2, 0.6]], hud=False),
       P("chik_lesostep2", [[1.2, 0.46, 0.5], [1.35, 0.44, 0.5]], grade="cool", credit=NONEX + " · the line north of Shakhty")))
add(vo("c82", "The forest strips still run beside the railway north of Shakhty. They were planted to shelter the fields from the wind. For twelve years, they hid a killer a whole country had been told could not exist.",
       P("chik_lesostep4", [[1.1, 0.5, 0.5], [1.3, 0.3, 0.55]], grade="bw", credit=NONEX + " · the line north of Shakhty"), tail=2.8))
add(end(["THE ROSTOV RIPPER",
         "Sources: verdict of the Rostov Regional Court (1992) · Cullen, The Killer Department (1994) · Conradi, The Red Ripper (1992) · Krivich & Olgin (1993) · The Moscow Times",
         "Photographs: Wikimedia Commons contributors (Nonexyst, Vyacheslav Argenberg, Pretenderrs and others) · USSR government mugshot (public domain) · Map data © OpenStreetMap contributors",
         "Music: Kevin MacLeod (incompetech.com), CC BY 3.0 · Sources for every fact are listed in the description"]))
add(brand())

MUSIC = [
    dict(at="open", until="c05", src="mu_drone_d", vol=0.5, fin=30),
    dict(at="c05", until="ccb", src="mu_gathering_darkness", vol=0.28, fin=20),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="c07", until="c13", src="mu_interloper", vol=0.25),
    dict(at="c13", until="ch2", src="mu_long_note_two", vol=0.28),
    dict(at="c15", until="c23", src="mu_dark_walk", vol=0.24),
    dict(at="c24", until="ch3", src="mu_ossuary_air", vol=0.24),
    dict(at="c29", until="c37", src="mu_static_motion", vol=0.22),
    dict(at="c38", until="ch4", src="mu_darkest_child", vol=0.24),
    dict(at="c44", until="c52", src="mu_echoes_of_time", vol=0.24),
    dict(at="c52", until="ch5", src="mu_long_note_three", vol=0.26),
    dict(at="c57", until="c61", src="mu_phantom_from_space", vol=0.24),
    dict(at="c62", until="c69", src="mu_dark_fog", vol=0.22),
    dict(at="clues8", until="c74", src="mu_ossuary_turn", vol=0.24),
    dict(at="c74", until="c81", src="mu_satiate_strings", vol=0.22),
    dict(at="c81", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="c02", src="wind", vol=0.18), dict(at="c37", src="subhum", vol=0.22), dict(at="c61", src="wind", vol=0.2), dict(at="c66", src="subhum", vol=0.22)]

save(dict(id="cb-chikatilo", title="THE ROSTOV RIPPER", seq=SEQ, music=MUSIC, sfx=SFX))
