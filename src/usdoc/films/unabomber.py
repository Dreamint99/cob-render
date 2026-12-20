"""FC — the 17-year FBI hunt for the Unabomber. Source of truth for the edit; writes unabomber.json.
  python src/usdoc/films/unabomber.py && python scripts/usdoc_make.py unabomber
Facts and their sources: src/usdoc/films/unabomber.facts.md · media licences: unabomber.sources.md
Raw media live in work/usdoc/raw/unabomber_* (fetched by work/usdoc/unabomber/fetch.py).
Archive voices: FBI "Inside the FBI" podcast, April 2021 (public domain) — timings are seconds into that mp3.
"""
import json
from pathlib import Path

REP, RECON = "Representative footage", "RECONSTRUCTION"
FBI, USMS = "FBI", "U.S. Marshals Service"
EV = "FBI evidence photo · 1996"
def n(x): return "unabomber_" + x
def P(img, kb=None, w=1, **k): return dict(k="photo", img=n(img), kb=kb or [[1.04, 0.5, 0.5], [1.14, 0.5, 0.5]], w=w, **k)
def C(v, ss, w=1, **k): return dict(k="clip", v=n(v), ss=ss, w=w, **k)
def M(cam, w=1, **k): return dict(k="map", cam=cam, w=w, geo="usa", relief=False, kx=0.80, **k)
def T(lines, w=1, **k): return dict(k="type", lines=lines, w=w, **k)
def Q(text, who, w=1, **k): return dict(k="quote", text=text, who=who, w=w, **k)
def S(sub, w=1, **k): return dict(k="stat", sub=sub, w=w, **k)
def DOC(head, lines, w=1, **k): return dict(k="doc", head=head, lines=lines, w=w, **k)
def PDF(img, kb, hl=None, w=1, **k): return dict(k="doc", img=n(img), kb=kb, hl=hl or [], w=w, sfx=k.pop("sfx", "page"), **k)
def TAPE(head, sub, who, caps, w=1, **k): return dict(k="tape", head=head, sub=sub, who=who, caps=caps, w=w, sfx=[{"src": "tapehiss", "vol": 0.14}], **k)
def vo(id, text, *shots, **k): return dict(t="vo", id=id, text=text, shots=[x for x in shots if x], **k)
def hold(dur, *shots, **k): return dict(t="hold", dur=dur, shots=list(shots), **k)
def sync(id, a, b, *shots, **k): return dict(t="sync", id=id, v=n("a_podcast"), a=a, b=b, shots=list(shots), **k)
def card(num, title, id=None): return dict(t="hold", id=id, dur=5.5, chapter=title, shots=[dict(k="card", kicker=num, title=title, sfx=[{"src": "boom_hit", "vol": 0.5, "at": 0.2}])])

POD = "AUDIO · INSIDE THE FBI PODCAST"
PODSUB = "FBI Office of Public Affairs · April 2021"
TURCHIE = "Terry Turchie, head of the UNABOM Task Force (retired)"
PUCKETT = "Kathleen Puckett, FBI special agent and profiler (retired)"
CABIN_CROP = "1386:780:267:0"  # cuts the FBI video's burnt-in captions

# places (lon, lat)
CHI, EVN, LKF, SLC, NSH, BRK = [-87.65, 41.87], [-87.68, 42.05], [-87.84, 42.26], [-111.89, 40.76], [-86.80, 36.14], [-122.26, 37.87]
AUB, ANN, SAC, TIB, NHV, NCD = [-122.23, 47.31], [-83.74, 42.28], [-121.49, 38.58], [-122.46, 37.87], [-72.92, 41.31], [-74.26, 40.86]
LIN, DC, SF = [-112.68, 46.95], [-77.04, 38.9], [-122.42, 37.77]
US = [-97, 39, 30]
ALL = [  # every UNABOM device, in order (FBI timeline)
    (CHI, "Chicago", "1978"), (EVN, "Evanston", "1979"), (CHI, "Flight 444", "1979"), (LKF, "Lake Forest", "1980"), (SLC, "Salt Lake City", "1981"),
    (NSH, "Nashville", "1982"), (BRK, "Berkeley", "1982"), (BRK, "Berkeley", "1985"), (AUB, "Auburn", "1985"), (ANN, "Ann Arbor", "1985"),
    (SAC, "Sacramento", "1985"), (SLC, "Salt Lake City", "1987"), (TIB, "Tiburon", "1993"), (NHV, "New Haven", "1993"), (NCD, "North Caldwell", "1994"), (SAC, "Sacramento", "1995")]
def pins(upto, red=(), at0=0.05, step=0.04):
    seen, out = set(), []
    for i, (ll, name, yr) in enumerate(ALL[:upto]):
        if name in seen or name == "Flight 444": continue
        seen.add(name)
        out.append(dict(ll=ll, name="" if name in ("Evanston", "Lake Forest", "Tiburon") else name, at=at0 + step * len(out), red=name in red, pulse=False, side="l" if name in ("Chicago", "Evanston", "Tiburon", "Sacramento", "North Caldwell") else None))
    return [{k: v for k, v in p.items() if v is not None} for p in out]

SEQ = [
    # ================= COLD OPEN =================
    hold(4.0, T(["APRIL 3, 1996", "NEAR LINCOLN, MONTANA"], sfx=[{"src": "wind", "vol": 0.3}]), id="open", chapter="Cold open"),
    sync("s00", 4.4, 15.4, TAPE(POD, PODSUB, "Steve Lewis, Inside the FBI",
         [[0, 5.6, "April 3, 1996. Two FBI agents and a U.S. Forest Service"], [5.6, 11.0, "police officer knock on the door of a 10-by-12-foot cabin secluded in the Montana mountains."]])),
    vo("o01", "The cabin has one room. No electricity. No running water. The man who lives here gets around on an old bicycle, and keeps mostly to himself.",
       P("cabin_out", [[1.05, 0.5, 0.5], [1.22, 0.55, 0.5]], credit=EV, loc="Near Lincoln, Montana"),
       P("bicycle", [[1.05, 0.5, 0.5], [1.18, 0.45, 0.5]], credit=EV)),
    vo("o02", "The agents don't have an arrest warrant. They have a search warrant, and a theory. A theory that rests, to a remarkable degree, on the way this man writes.",
       P("mailbox", [[1.05, 0.5, 0.5], [1.25, 0.62, 0.45]], credit=EV),
       P("typewriter", [[1.05, 0.5, 0.5], [1.3, 0.48, 0.6]], credit=EV)),
    vo("o03", "If they're right, this is the man the FBI has been hunting for seventeen years. Someone who builds bombs out of scrap wood and wire, and sends them to people he has never met. Sixteen bombs. Three people dead. Nearly two dozen injured.",
       P("shrapnel", [[1.0, 0.5, 0.5], [1.15, 0.45, 0.5]], fit="print", credit="FBI · fragments of the 1987 Salt Lake City bomb"),
       M([US, [-97, 39, 34]], pins=pins(16, red=("Sacramento", "North Caldwell")), sfx="whoosh", w=1.3),
       S("bombs · 1978–1995", n=16, srcl="FBI")),
    vo("o04", "He has left no fingerprints. No useful hair or fibre. For most of those years, the only picture anyone has of him is a sketch. A man in a hooded sweatshirt and aviator sunglasses.",
       P("sketch", [[1.0, 0.5, 0.45], [1.35, 0.5, 0.36]], fit="print", grade="archive", credit="FBI composite sketch · February 1987")),
    vo("o05", "The man inside the cabin is a former mathematics professor. In the FBI's files, he is suspect number two thousand, four hundred and sixteen.",
       P("berkeley68", [[1.05, 0.5, 0.4], [1.3, 0.52, 0.35]], grade="bw", credit="George Bergman · CC BY-SA 4.0", loc="UC Berkeley, 1968"),
       T(["SUSPECT No. 2,416"], sfx="stamp"), tail=0.6),
    vo("o06", "This is the story of how the FBI found him. Not with a fingerprint, or a satellite, or a lucky traffic stop. But with an essay. And a brother.",
       P("manifesto_wp", [[1.0, 0.5, 0.5], [1.2, 0.5, 0.45]], fit="print", credit="FBI · the typed manuscript sent to The Washington Post"),
       dict(k="black"), tail=0.8),
    hold(7.5, dict(k="title", title="FC", sub="The seventeen-year hunt for the Unabomber", sfx=[{"src": "boom_hit", "vol": 0.6, "at": 0.3}, {"src": "riser", "vol": 0.25, "at": 0}]), id="title"),

    # ================= CHAPTER 1 · THE PARKING LOT =================
    card("Chapter One", "The Parking Lot", id="ch1"),
    vo("c01", "It starts on May twenty-fifth, 1978, in a parking lot at the University of Illinois campus in Chicago. Someone finds a package on the ground. It's addressed. It's stamped. The return address is a professor at Northwestern University, so it's sent back to him.",
       M([[-88, 42, 160], [-87.7, 41.95, 420]], pins=[dict(ll=CHI, name="Chicago", sub="May 25, 1978", at=0.15, red=True), dict(ll=EVN, name="Evanston", sub="Northwestern University", at=0.45, side="l")],
         routes=[dict(pts=[CHI, EVN], at=0.5, d=0.3)], sfx="whoosh", w=1.2),
       C("v_typing", 6.0, grade="bw", label=REP, credit="Sounds of Changes · CC BY 3.0")),
    vo("c02", "The professor has never seen it before. He calls campus security. A security officer opens it, and it explodes in his hands. He survives, with minor injuries.",
       P("package", [[1.0, 0.5, 0.5], [1.2, 0.5, 0.45]], fit="print", credit="FBI laboratory photo · a UNABOM package", label="FBI LAB PHOTO · NOT THE 1978 DEVICE")),
    vo("c03", "Years later, investigators would puzzle over that first package. It carried ten dollars in stamps, but nobody had mailed it. It had been left beside a car. Why?",
       P("package", [[1.6, 0.5, 0.3], [1.9, 0.5, 0.28]], fit="print", credit="FBI laboratory photo"),
       T(["$10 IN STAMPS", "NEVER MAILED"], sfx="tick"), tail=0.8),
    vo("c04", "A year later, a graduate student at Northwestern opens a box left in a room students share. It looks like a present. He's hurt too. Then, in November 1979, the bomber does something that brings in the FBI.",
       P("hist_books", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.45]], credit=EV, grade="cool")),
    vo("c05", "American Airlines Flight 444 takes off from Chicago for Washington. In the luggage compartment is a bomb. In the air, it goes off, and the cabin fills with smoke.",
       P("727", [[1.05, 0.5, 0.5], [1.2, 0.55, 0.5]], grade="archive", label=REP, credit="American Airlines Boeing 727 · Eduard Marmet, CC BY-SA 3.0"),
       M([[-82, 40.5, 70], [-82, 40.5, 85]], pins=[dict(ll=CHI, name="Chicago", at=0.05), dict(ll=DC, name="Washington", at=0.3)], routes=[dict(pts=[CHI, [-83, 41.4], DC], at=0.1, d=0.55, red=True)], sfx="whoosh")),
    vo("c06", "The plane lands safely. Several passengers suffer from smoke inhalation. It could have been much worse. The bomb just didn't work the way it was meant to.",
       P("727b", [[1.05, 0.5, 0.5], [1.15, 0.45, 0.5]], grade="archive", label=REP, credit="American Airlines Boeing 727 · Kambui, CC BY 2.0")),
    sync("s01a", 302.3, 324.5, TAPE(POD, PODSUB, TURCHIE,
         [[0, 3.4, "The third bomb was interesting because it had been placed on an airplane."], [3.8, 11.0, "Most people don't realize that almost immediately in the Unabomber's career, he could have brought down an airplane and killed many people."],
          [11.4, 22.2, "But that third bomb, which was on that plane in 1979, flying from Chicago to Washington, D.C., simply malfunctioned and didn't work right."]])),
    vo("c07", "Now the FBI takes the case, with the A.T.F. and the Postal Inspection Service. Their targets so far are universities and an airline. So the Bureau gives the case a code name. UNABOM. UN for university, A for airline, BOM for bombing.",
       PDF("vault1@6", [[1.0, 0.5, 0.3], [1.5, 0.35, 0.18]], credit="FBI Records: The Vault · UNABOM Task Force daily summary"),
       T(["UN · A · BOM", "UNIVERSITY · AIRLINE · BOMBING"], sfx="tick")),
    vo("c08", "Seven months later, the president of United Airlines, Percy Wood, opens a package at his home outside Chicago. Inside is a novel called Ice Brothers. The bomb is hidden in the book. He survives, badly hurt.",
       M([[-87.8, 42.1, 300], [-87.84, 42.2, 520]], pins=[dict(ll=LKF, name="Lake Forest", sub="June 10, 1980", at=0.2, red=True)]),
       P("sci_books", [[1.05, 0.5, 0.5], [1.25, 0.55, 0.45]], credit=EV, grade="cool")),
    vo("c09", "The bombs keep coming, and they keep moving. A hallway at the University of Utah, in 1981. Vanderbilt, in Nashville, the next spring, where a secretary opens a package meant for her boss. Cory Hall, the engineering building at Berkeley, twice. A Boeing plant near Seattle. A psychology professor in Michigan.",
       M([US, [-100, 40, 32]], pins=pins(10), sfx="whoosh", w=1.3),
       P("cory", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], credit="Cory Hall, UC Berkeley · Wikimedia Commons, CC BY-SA 4.0", loc="Cory Hall, Berkeley")),
    vo("c10", "The FBI's lab takes every fragment apart. It doesn't help. The bomber builds his devices from scrap. Scraps of wood. Ordinary wire. Pieces of pipe. Parts you could find almost anywhere.",
       P("pipes", [[1.05, 0.5, 0.5], [1.25, 0.5, 0.55]], credit=EV),
       P("parts", [[1.05, 0.5, 0.5], [1.2, 0.45, 0.5]], credit=EV)),
    sync("s02", 569.1, 580.4, TAPE(POD, PODSUB, PUCKETT,
         [[0, 5.8, "This guy left practically no way to trace back any evidence that was left at the scene,"], [5.8, 9.9, "parts of the bombs, components, anything else."], [9.9, 11.3, "He was a real cipher."]])),
    sync("s03", 592.9, 616.3, TAPE(POD, PODSUB, PUCKETT,
         [[0, 7.0, "In this case, they had no latent fingerprints, no hair and fibers that led anywhere."], [7.0, 13.4, "Even in some of these devices along the way, the batteries were even stripped."], [13.4, 16.8, "You couldn't even trace the batteries back to where they were purchased or acquired,"],
          [16.8, 23.3, "and a lot of the wood and different things looked just like junk that was picked up by the side of the road."]])),
    vo("c11", "Then, in December 1985, in Sacramento, California, a man named Hugh Scrutton steps out of his computer store, and picks up what looks like a piece of lumber in the parking lot.",
       M([[-121.6, 38.6, 300], [-121.49, 38.58, 700]], pins=[dict(ll=SAC, name="Sacramento", sub="December 11, 1985", at=0.2, red=True)], sfx="whoosh"),
       P("shelf", [[1.1, 0.5, 0.5], [1.25, 0.5, 0.5]], grade="cool", credit=EV)),
    vo("c12", "He was thirty-eight. He was the first person the bomber killed.",
       dict(k="stat", big="HUGH SCRUTTON", size=96, sub="Sacramento, California · December 11, 1985"), tail=2.0),

    # ================= CHAPTER 2 · THE WITNESS =================
    card("Chapter Two", "The Witness", id="ch2"),
    vo("c13", "February twentieth, 1987. Salt Lake City. Behind the window of a computer store called CAAMS, an employee notices a man in the parking lot. He bends down near the wheel of a car, leaves something on the ground, and walks away.",
       M([[-111.5, 40.8, 200], [-111.89, 40.76, 600]], pins=[dict(ll=SLC, name="Salt Lake City", sub="February 20, 1987", at=0.2, red=True)], sfx="whoosh"),
       P("hoodie", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.4]], fit="print", credit=EV)),
    vo("c14", "Minutes later, the owner's son pulls in, and picks up what looks like boards with nails sticking out. It explodes. He survives, with severe injuries. But this time, someone has seen the bomber.",
       P("shrapnel", [[1.1, 0.5, 0.5], [1.35, 0.4, 0.5]], fit="print", credit="FBI · fragments of the Salt Lake City bomb")),
    sync("s04", 946.9, 960.8, TAPE(POD, PODSUB, TURCHIE,
         [[0, 3.8, "Cory Hall, UC Berkeley. That's a big factor in this."], [4.4, 7.6, "Think of all that, and now look at this composite."], [8.2, 13.9, "Look at this man in 1987 with the gray hooded sweatshirt and the aviator sunglasses."]])),
    vo("c15", "The witness's description becomes the sketch. The hood. The glasses. A mustache. It goes all over the country. And then the bomber does the one thing the investigators fear most. He stops.",
       P("sketch", [[1.0, 0.5, 0.5], [1.5, 0.5, 0.4]], fit="print", grade="archive", credit="FBI composite sketch · 1987"),
       dict(k="black"), tail=1.0),
    vo("c16", "One year without a bomb. Then two. Then six. Some people on the case start to wonder if he's dead, or has simply decided to stop.",
       dict(k="timeline", items=[["1987", "Salt Lake City"], ["1988", "—"], ["1989", "—"], ["1990", "—"], ["1991", "—"], ["1992", "—"]], focus=5, w=1.2, sfx="tick"),
       P("cabin_loftwin", [[1.05, 0.5, 0.5], [1.15, 0.5, 0.4]], grade="cool", credit=EV)),
    vo("c17", "Theories pile up. He's an aircraft mechanic. He's a scientist. Investigators even look at several women, because nobody can be sure the bomber is a man. The FBI's suspect list keeps growing.",
       T(["AIRCRAFT MECHANIC?", "SCIENTIST?", "A MAN? — NOT CERTAIN"], left=True, sfx="tick")),
    vo("c18", "Then, on June twenty-second, 1993, a geneticist in Tiburon, California, opens a package in his kitchen. Two days later, a computer scientist at Yale, David Gelernter, opens another. Both men are badly injured. The bomber is back. And he is getting more dangerous.",
       M([US, [-100, 40, 32]], pins=[dict(ll=TIB, name="Tiburon", sub="June 22, 1993", at=0.1, red=True, side="l"), dict(ll=NHV, name="New Haven", sub="June 24, 1993", at=0.4, red=True)], sfx="whoosh"),
       S("years of silence, then two bombs in three days", big="6", srcl="FBI")),
    vo("c19", "And for the first time, he starts to talk. He sends a letter to The New York Times.",
       P("clippings", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], credit=EV), tail=0.4),
    sync("s05", 714.1, 733.8, TAPE(POD, PODSUB, PUCKETT,
         [[0, 7.7, "The letter said, essentially: we are an anarchist group. We are the anarchist group FC."], [9.0, 15.0, "And, you know, by the time you receive this, something significant will have occurred."],
          [15.7, 19.7, "And then what fascinated me was the statement, \"if nothing goes wrong.\""]])),
    vo("c20", "F.C. The investigators didn't believe the part about a group. Nobody, they reasoned, could keep a group that quiet for fifteen years. This was one man. Careful. Patient. And now, writing.",
       T(["\"FC\""], sfx="stamp"),
       P("triptych", [[1.0, 0.5, 0.5], [1.12, 0.5, 0.5]], grade="cool", credit=EV)),

    # ================= CHAPTER 3 · THE TASK FORCE =================
    card("Chapter Three", "The Task Force", id="ch3"),
    vo("c21", "By 1993, the FBI, the A.T.F. and the postal inspectors had been pulled together into a single UNABOM Task Force, in San Francisco. Early in 1994, an agent named Terry Turchie, in the FBI's Palo Alto office, got a call from headquarters.",
       M([[-122.3, 37.6, 600], [-122.42, 37.77, 1000]], pins=[dict(ll=SF, name="San Francisco", sub="UNABOM Task Force", at=0.15, red=True), dict(ll=[-122.14, 37.44], name="Palo Alto", at=0.4, side="l")], sfx="whoosh"),
       PDF("vault1@10", [[1.0, 0.5, 0.3], [1.5, 0.4, 0.2]], credit="FBI Records: The Vault · UNABOM Task Force fax cover")),
    sync("s06", 194.0, 211.4, TAPE(POD, PODSUB, TURCHIE,
         [[0, 6.6, "He said, \"When do you think you can be here? How quickly can you get up to San Francisco from Palo Alto?\""], [7.2, 13.5, "So I said, \"Well, Ed, I have a number of things to wrap up, of course. So how about a couple of weeks?\""],
          [14.0, 17.4, "And he said, \"How about this afternoon at about two or three o'clock?\""]])),
    vo("c22", "Turchie took over a team that was tired. Some of the bombings were fifteen years old. So they started again, from the beginning. Every bombing re-investigated. Every theory written into a single document, and argued over, week after week. Every person on the team, agent or not, in the room.",
       PDF("vault1@1", [[1.0, 0.5, 0.3], [1.6, 0.5, 0.62]], credit="FBI Records: The Vault · FBI Laboratory report, UNABOM Major Case 75"),
       T(["UNABOM", "KNOWN FACTS, FICTION, AND THEORY"], sfx="tick")),
    vo("c23", "Turchie also asked for a new profile of the bomber. He gave the job to Special Agent Kathleen Puckett, who was working toward a doctorate in clinical psychology. She started with the victims. What did they have in common?",
       PDF("vault1@6", [[1.2, 0.5, 0.5], [1.5, 0.5, 0.6]], credit="FBI Records: The Vault · UNABOM Task Force daily summary")),
    sync("s07", 800.0, 815.8, TAPE(POD, PODSUB, PUCKETT,
         [[0, 2.9, "None of the victims knew each other."], [2.9, 9.0, "None of them had anything in common. None of them had been to school together, or had a fraternity membership…"],
          [9.8, 15.8, "And we thought, you know, he's picking these people up out of things he's reading."]])),
    vo("c24", "So the team looked hard at what the bomber himself had left behind. That first package in Chicago, the one that was never mailed. Turchie suggested a simple reason. Maybe it didn't fit in the mailbox.",
       P("package", [[1.1, 0.5, 0.5], [1.4, 0.5, 0.45]], fit="print", grade="cool", credit="FBI laboratory photo")),
    vo("c25", "They rebuilt the package to size, and pulled the postal records for the mailbox that stood nearby in 1978. It wouldn't have fit. Which meant the bomber had probably carried it there himself, from somewhere close. He knew Chicago.",
       T(["TOO BIG FOR THE MAILBOX", "LEFT BY HAND · HE KNEW CHICAGO"], sfx="tick"),
       M([[-90, 42, 60], [-87.65, 41.87, 220]], pins=[dict(ll=CHI, name="Chicago", sub="1978 – 1980", at=0.3, red=True)])),
    vo("c26", "Put the bombings in order, and a life starts to appear. Chicago, from 1978 to 1980. Salt Lake City, in the early eighties. Then the San Francisco Bay Area. The task force began telling the public exactly that. And it put up a reward. One million dollars.",
       M([US, [-102, 41, 30]], pins=[dict(ll=CHI, name="Chicago", sub="1978–80", at=0.08), dict(ll=SLC, name="Salt Lake City", sub="1981–87", at=0.3), dict(ll=SF, name="Bay Area", sub="1985 →", at=0.52, side="l")],
         routes=[dict(pts=[CHI, SLC, SF], at=0.1, d=0.55, red=True)], sfx="whoosh", w=1.3),
       P("reward", [[1.0, 0.5, 0.3], [1.25, 0.5, 0.18]], fit="print", credit="FBI · UNABOM reward poster")),
    vo("c27", "It didn't stop him. On December tenth, 1994, an advertising executive named Thomas Mosser opened a package at his home in North Caldwell, New Jersey. His wife and their toddler had just left the house. He was killed.",
       M([[-74.5, 40.8, 300], [-74.26, 40.86, 800]], pins=[dict(ll=NCD, name="North Caldwell, N.J.", sub="December 10, 1994", at=0.2, red=True)], sfx="whoosh"),
       PDF("vault1@1", [[1.3, 0.5, 0.72], [1.5, 0.5, 0.72]], credit="FBI Records: The Vault · FBI Laboratory report, December 1994")),
    vo("c28", "Four months later, in Sacramento, a package arrived at the office of the California Forestry Association, addressed to its former president. The man who opened it, the current president, Gilbert Murray, was killed.",
       M([[-121.6, 38.6, 300], [-121.49, 38.58, 700]], pins=[dict(ll=SAC, name="Sacramento", sub="April 24, 1995", at=0.2, red=True)]),
       dict(k="stat", big="GILBERT MURRAY", size=96, sub="Sacramento, California · April 24, 1995")),
    vo("c29", "Two deaths in four months. And the bomber was about to make his boldest move yet.",
       dict(k="black"), tail=1.4),

    # ================= CHAPTER 4 · THE ESSAY =================
    card("Chapter Four", "The Essay", id="ch4"),
    vo("c30", "In the summer of 1995, the bomber sent an offer to The New York Times, The Washington Post, and others. He had written an essay. About thirty-five thousand words. If a major paper printed it in full, he wrote, he would desist from terrorism.",
       C("v_typing", 14.0, grade="bw", label=REP, credit="Sounds of Changes · CC BY 3.0"),
       P("auc02", [[1.0, 0.5, 0.5], [1.3, 0.4, 0.45]], credit="U.S. Marshals Service · manuscript from the cabin, 2011 auction")),
    vo("c31", "The title was Industrial Society and Its Future. Its first line reads: The Industrial Revolution and its consequences have been a disaster for the human race.",
       DOC(["INDUSTRIAL SOCIETY AND ITS FUTURE", "by FC · 1995"], ["INTRODUCTION", "1. The Industrial Revolution and its consequences", "have been a disaster for the human race."],
           hl=[dict(line=1, at=0.35, d=0.2), dict(line=2, at=0.6, d=0.15)], kb=[[1.0, 0.5, 0.4], [1.3, 0.5, 0.42]], sfx="page", w=1)),
    vo("c32", "The first answer, inside the FBI, was no. You don't hand a killer a newspaper. But inside the task force, the argument changed.",
       P("manifesto_wp", [[1.1, 0.5, 0.5], [1.4, 0.4, 0.4]], fit="print", grade="cool", credit="FBI · the typed manuscript")),
    vo("c33", "Kathleen Puckett was all but certain the promise to stop was hollow. And the essay itself was full of very particular ideas, and very particular habits. The British spelling, analyse. Words in capitals instead of italics. Somebody, they reasoned, would have read this voice before.",
       DOC(["INDUSTRIAL SOCIETY AND ITS FUTURE", "features flagged by the task force"], ["\"ANALYSE\"  — British spelling", "WORDS IN CAPITALS FOR EMPHASIS", "THE AUTHOR WRITES AS \"WE\""],
           hl=[dict(line=0, at=0.2, d=0.12), dict(line=1, at=0.5, d=0.12)], kb=[[1.0, 0.5, 0.4], [1.2, 0.5, 0.45]], sfx="page")),
    sync("s08", 973.7, 993.9, TAPE(POD, PODSUB, TURCHIE,
         [[0, 5.8, "Somebody would recognize this, because, first of all, the writings were very passionate, and it was obvious…"], [5.8, 16.5, "that there's no question this man really believes in what he's writing here."],
          [16.5, 20.2, "So he probably held these beliefs his entire life."]])),
    vo("c34", "The recommendation went up to the Director of the FBI, Louis Freeh, and the Attorney General, Janet Reno. They approved it. Publish it, and hope that a reader recognizes the author.",
       T(["RECOMMENDATION: PUBLISH", "APPROVED · FBI DIRECTOR LOUIS FREEH · ATTORNEY GENERAL JANET RENO"], sfx="stamp")),
    vo("c35", "On September nineteenth, 1995, after a joint decision with The New York Times, The Washington Post printed the whole thing, as a special section.",
       dict(k="stat", big="SEPT. 19, 1995", size=120, sub="The Washington Post prints the essay in full"), tail=0.8),
    vo("c36", "The phones lit up. By February, well over fifty thousand people had called the UNABOM tip line. Thousands of names. Only one of them would matter.",
       S("calls to the UNABOM tip line, Sept. 1995 – Feb. 1996", n=50000, pre=">", srcl="FBI"),
       P("auc03", [[1.0, 0.5, 0.5], [1.25, 0.55, 0.4]], credit="U.S. Marshals Service · handwritten drafts, 2011 auction")),
    vo("c37", "Somewhere among the readers was a woman named Linda Patrik. She had been worried about her husband's older brother for some time. She asked her husband to read it.",
       dict(k="black"), tail=0.6),

    # ================= CHAPTER 5 · THE BROTHER =================
    card("Chapter Five", "The Brother", id="ch5"),
    vo("c38", "Her husband was David Kaczynski. His older brother, Ted, had been the brilliant one. Born in Chicago in 1942. Harvard at sixteen. A doctorate in mathematics from the University of Michigan.",
       P("brothers", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.45]], grade="archive", credit="U.S. Marshals Service · family photo from the cabin, 2011 auction"),
       P("yearbook", [[1.0, 0.5, 0.45], [1.15, 0.5, 0.4]], grade="bw", fit="print", credit="Evergreen Park High School yearbook"),
       P("auc50", [[1.0, 0.5, 0.5], [1.3, 0.5, 0.35]], credit="U.S. Marshals Service · diplomas, 2011 auction")),
    vo("c39", "In 1967, at twenty-five, he became an assistant professor at Berkeley, reportedly the youngest in the university's history. Two years later, he quit. In 1971, he moved to a plot of land near Lincoln, Montana, into a cabin with no power and no running water.",
       P("berkeley68", [[1.0, 0.5, 0.5], [1.2, 0.5, 0.42]], grade="bw", credit="George Bergman · CC BY-SA 4.0", loc="UC Berkeley, 1968"),
       M([[-112, 46, 90], [-112.68, 46.95, 400]], pins=[dict(ll=LIN, name="Lincoln, Montana", at=0.25, red=True)], sfx="whoosh"),
       P("lincoln", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.5]], credit="Lincoln, Montana · Montanabw, CC BY-SA 4.0")),
    vo("c40", "Chicago. Berkeley, where two of the bombs went off. Salt Lake City, where Ted had lived for a while. David read the essay about a week after it came out. Then he went looking through old family papers, and found letters his brother had written in the nineteen-seventies.",
       M([US, [-104, 42, 30]], pins=[dict(ll=CHI, name="Chicago", at=0.05), dict(ll=SLC, name="Salt Lake City", at=0.2), dict(ll=BRK, name="Berkeley", at=0.35, side="l"), dict(ll=LIN, name="Lincoln", at=0.5, red=True)], sfx="whoosh"),
       P("auc27", [[1.0, 0.5, 0.5], [1.25, 0.4, 0.45]], credit="U.S. Marshals Service · letters, 2011 auction")),
    vo("c41", "The ideas were the same. Some of the phrasing was the same. But the family was afraid. Afraid of being wrong about Ted. And afraid of being right, and of what an armed raid on a remote cabin might end like.",
       P("cabin", [[1.05, 0.5, 0.5], [1.2, 0.55, 0.5]], grade="cool", credit=EV), tail=0.6),
    vo("c42", "They went slowly. They hired a private investigator, and then a Washington lawyer named Tony Bisceglie. A former FBI profiler compared Ted's letters with the essay, and put the odds of the same author at better than sixty percent.",
       S("first outside estimate: same author", n=60, pre=">", suf="%", srcl="Clinton Van Zandt, early 1996")),
    vo("c43", "In February 1996, Bisceglie called the FBI. He handed over a twenty-three-page essay that Ted had written in 1971. The copy went to the task force in San Francisco.",
       P("auc31", [[1.0, 0.5, 0.5], [1.3, 0.5, 0.4]], credit="U.S. Marshals Service · typed papers, 2011 auction"),
       T(["SUSPECT No. 2,416", "THEODORE JOHN KACZYNSKI"], sfx="stamp")),
    vo("c44", "Terry Turchie read it. One phrase stopped him: the sphere of human freedom. He went back to the manifesto, and found it there.",
       DOC(["INDUSTRIAL SOCIETY AND ITS FUTURE", "the line Turchie found"], ["\"…industrial-technological society cannot be reformed", "in such a way as to prevent it from progressively", "narrowing the sphere of human freedom.\""],
           hl=[dict(line=2, at=0.4, d=0.25)], kb=[[1.0, 0.5, 0.4], [1.35, 0.5, 0.55]], sfx="page", w=1.2)),
    vo("c45", "The FBI's linguistic analysts compared the writing line by line, and concluded that the author of the family's papers and the author of the manifesto were almost certainly the same man. Not everyone agreed. But combined with everything else the task force knew, it was enough for a judge.",
       P("auc04", [[1.0, 0.5, 0.5], [1.3, 0.5, 0.4]], credit="U.S. Marshals Service · handwritten journals, 2011 auction"),
       T(["SEARCH WARRANT", "U.S. DISTRICT COURT · DISTRICT OF MONTANA"], sfx="stamp")),
    vo("c46", "And then the clock started running. In early April, CBS News learned David's name. Louis Freeh asked the network for twenty-four hours. The warrant had to be signed, now.",
       P("lincoln2", [[1.05, 0.5, 0.55], [1.2, 0.55, 0.5]], grade="cool", stamp="LINCOLN, MONTANA", credit="Lincoln, Montana, 2015 · Montanabw · CC BY-SA 4.0"), tail=0.8),

    # ================= CHAPTER 6 · THE CABIN =================
    card("Chapter Six", "The Cabin", id="ch6"),
    vo("c47", "April third, 1996. The knock on the cabin door. Theodore Kaczynski is fifty-three years old. The agents get their first look inside, and what they see on the shelves tells them almost immediately.",
       P("arrest", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.45]], credit="FBI · April 3, 1996 · agent's face redacted by the FBI", stamp="APRIL 3, 1996 · LINCOLN, MONTANA"),
       P("shelves", [[1.05, 0.5, 0.5], [1.25, 0.5, 0.45]], credit=EV)),
    sync("s09", 1129.0, 1159.0, TAPE(POD, PODSUB, TURCHIE,
         [[0, 9.3, "On the shelves across the back of the cabin… there were these containers, and they were labeled."], [9.9, 19.9, "And one was labeled with the chemical compound for potassium chlorate. And there was sodium chloride…"],
          [20.8, 30.0, "There was sugar and zinc and aluminum and lead and silver oxide. All of these compounds had shown up in various UNABOM devices."]])),
    vo("c48", "There were bomb parts in oatmeal cans. Batteries. Wire. Lengths of pipe. Kaczynski was arrested for possessing explosive materials. The search went on for days.",
       P("multimeter", [[1.0, 0.5, 0.5], [1.2, 0.5, 0.45]], credit=EV),
       P("boxes", [[1.05, 0.5, 0.5], [1.2, 0.5, 0.5]], credit=EV)),
    sync("s10", 1193.9, 1214.7, TAPE(POD, PODSUB, TURCHIE,
         [[0, 3.3, "By the time we were finished the first 24 hours,"], [3.8, 13.2, "we had to stop the search because there was a live bomb under his bed, wrapped and essentially ready to mail,"],
          [13.5, 20.8, "except it did not have any address or indicator of where the victim might be or who the victim could be."]])),
    vo("c49", "Puckett had been right. He hadn't planned to stop.",
       P("livebomb", [[1.0, 0.5, 0.5], [1.3, 0.48, 0.5]], credit=EV + " · the unmailed bomb"), tail=1.2),
    vo("c50", "There was a typewriter. What appeared to be the original typed manuscript of the manifesto. And journals. About forty thousand handwritten pages, describing bomb experiments, and the bombings themselves.",
       P("typewriter", [[1.0, 0.5, 0.5], [1.2, 0.5, 0.5]], credit=EV),
       P("auc05", [[1.0, 0.5, 0.5], [1.25, 0.5, 0.45]], credit="U.S. Marshals Service · notebooks, 2011 auction"),
       S("handwritten journal pages", n=40000, srcl="FBI")),
    sync("s11", 1224.3, 1257.9, TAPE(POD, PODSUB, TURCHIE,
         [[0, 3.0, "There was a small manila envelope."], [4.0, 14.2, "And in that envelope, there were admissions and confessions to all 16 UNABOM crimes in detail."],
          [14.5, 18.3, "And in some selected notes, he said:"], [18.3, 25.8, "I finally was ready to begin my bombing campaign in May of 1978. I had everything ready…"],
          [25.8, 33.6, "\"I get on the bus. I go to Illinois. Nobody knows I'm there. I get out there and my bomb doesn't fit in the mailbox.\""]], w=1)),
    vo("c51", "The mailbox. The detail the task force had worked out on its own was right there, in the bomber's own words.",
       P("mailbox", [[1.1, 0.5, 0.5], [1.4, 0.62, 0.45]], grade="cool", credit=EV), tail=1.2),

    # ================= CHAPTER 7 · AFTER =================
    card("Chapter Seven", "Unsealed", id="ch7"),
    vo("c52", "Kaczynski was indicted on ten counts. Prosecutors sought the death penalty. His own lawyers wanted to argue that he was mentally ill. He refused to let them.",
       P("mug_full", [[1.0, 0.5, 0.4], [1.2, 0.5, 0.3]], fit="print", grade="archive", credit="FBI booking photo · 1996")),
    vo("c53", "On January twenty-second, 1998, in federal court in California, he pleaded guilty to every charge, in exchange for a life sentence without parole. That May, the judge gave him four life sentences, plus thirty years.",
       P("mug", [[1.0, 0.5, 0.4], [1.15, 0.5, 0.36]], fit="print", grade="archive", credit="FBI · 1996"),
       T(["GUILTY · ALL COUNTS", "4 LIFE SENTENCES + 30 YEARS · NO PAROLE"], sfx="stamp")),
    vo("c54", "He spent the next twenty-three years at the supermax prison in Florence, Colorado. In June 2023, he died by suicide in a federal prison medical center in North Carolina. He was eighty-one.",
       P("adx", [[1.05, 0.5, 0.5], [1.18, 0.5, 0.5]], grade="cool", credit="Federal Bureau of Prisons · ADX Florence"),
       P("prison", [[1.0, 0.5, 0.4], [1.12, 0.5, 0.35]], fit="print", grade="bw", credit="FBI · 1999")),
    vo("c55", "David Kaczynski had been promised his name would stay secret. It didn't. His brother never spoke to him again. The FBI paid him the one million dollar reward. He gave most of it to the families of the people his brother had killed and injured.",
       P("brothers", [[1.05, 0.6, 0.5], [1.18, 0.65, 0.48]], grade="bw", credit="U.S. Marshals Service · family photo, 2011 auction"),
       P("reward", [[1.3, 0.5, 0.15], [1.5, 0.5, 0.12]], fit="print", grade="cool", credit="FBI")),
    vo("c56", "The cabin was hauled away as evidence. Today it stands, rebuilt plank by plank, inside FBI Headquarters in Washington.",
       C("v_cabin", 7.0, crop=CABIN_CROP, credit="FBI · reconstruction at FBI Headquarters, 2020"),
       C("v_cabin", 33.0, crop=CABIN_CROP, credit="FBI · reconstruction at FBI Headquarters, 2020")),
    vo("c57", "For seventeen years, the most careful bomber the FBI had ever seen left them almost nothing. No prints. No useful fibres. No witnesses, except one. In the end, what gave him away was the one thing he couldn't stop himself from leaving. His own words. And a family willing to read them.",
       P("sketch", [[1.2, 0.5, 0.4], [1.35, 0.5, 0.38]], fit="print", grade="archive", credit="FBI composite sketch · 1987"),
       P("booking", [[1.05, 0.5, 0.4], [1.25, 0.5, 0.36]], fit="print", grade="archive", credit="FBI booking photo · 1996"),
       P("auc04", [[1.2, 0.5, 0.5], [1.4, 0.5, 0.45]], grade="cool", credit="U.S. Marshals Service")),
    sync("s12", 1283.9, 1290.5, TAPE(POD, PODSUB, TURCHIE, [[0, 6.6, "And that is the lesson, really, that came out of UNABOM: the way we organized, and the fact that we never gave up."]])),
    vo("c58", "Three people were killed. Twenty-three others were injured. The three who died were Hugh Scrutton, Thomas Mosser, and Gilbert Murray.",
       T(["HUGH SCRUTTON · 1985", "THOMAS J. MOSSER · 1994", "GILBERT B. MURRAY · 1995"]), tail=2.5),
    vo("c59", "A one-room cabin near Lincoln, Montana. And the man inside, who signed himself F.C.",
       P("cabin_out", [[1.15, 0.5, 0.5], [1.3, 0.5, 0.48]], grade="cool", credit=EV), tail=2.5),
    hold(9.0, dict(k="end", lines=["FC",
                                   "Sources: FBI history and records, the FBI Vault, Inside the FBI podcast (2021)",
                                   "Archive audio and evidence photos: FBI and U.S. Marshals Service (public domain)",
                                   "Music: Kevin MacLeod (incompetech.com), CC BY 3.0",
                                   "Every source is listed in the description"]), id="end"),
    hold(6.0, dict(k="brand", sub="Secret cases. Hidden truths.", sfx=[{"src": "boom1_far", "vol": 0.35, "at": 0.3}]), id="brand"),
]

MUSIC = [
    dict(at="open", until="o03", src="mu_drone_d", vol=0.45, fin=30),
    dict(at="o03", until="title", src="mu_gathering_darkness", vol=0.28, fin=20),
    dict(at="title", until="ch1", src="mu_lightless_dawn", vol=0.5, fin=10),
    dict(at="c01", until="s01a", src="mu_long_note_two", vol=0.26),
    dict(at="c07", until="s02", src="mu_interloper", vol=0.24),
    dict(at="c11", until="ch2", src="mu_ossuary_air", vol=0.26),
    dict(at="c13", until="s04", src="mu_dark_walk", vol=0.24),
    dict(at="c15", until="s05", src="mu_long_note_three", vol=0.26),
    dict(at="c20", until="ch3", src="mu_drone_d", vol=0.4),
    dict(at="c21", until="s06", src="mu_echoes_of_time", vol=0.24),
    dict(at="c22", until="s07", src="mu_long_note_two", vol=0.22),
    dict(at="c24", until="c27", src="mu_interloper", vol=0.24),
    dict(at="c27", until="ch4", src="mu_darkest_child", vol=0.24),
    dict(at="c30", until="s08", src="mu_echoes_of_time", vol=0.24),
    dict(at="c34", until="ch5", src="mu_long_note_three", vol=0.26),
    dict(at="c38", until="c41", src="mu_heartbreaking", vol=0.22),
    dict(at="c41", until="c46", src="mu_ossuary_air", vol=0.24),
    dict(at="c46", until="ch6", src="mu_darkest_child", vol=0.26),
    dict(at="c47", until="s09", src="mu_ossuary_turn", vol=0.24),
    dict(at="c48", until="s11", src="mu_gathering_darkness", vol=0.22),
    dict(at="c51", until="ch7", src="mu_drone_d", vol=0.4),
    dict(at="c52", until="c56", src="mu_dark_walk", vol=0.22),
    dict(at="c56", until="brand", src="mu_heartbreaking", vol=0.3, uoff=5),
]
SFX = [dict(at="c12", src="subhum", vol=0.25), dict(at="c49", src="subhum", vol=0.25), dict(at="o01", src="wind", vol=0.18)]

FILM = dict(id="unabomber", title="FC", voice=dict(ref="fd176117735446968cca7911ee4da42b", speed=1.0, name="DEEP STORY (fish.audio library voice)"),
            seq=SEQ, music=MUSIC, sfx=SFX, credits={})
Path(__file__).with_suffix(".json").write_text(json.dumps(FILM, ensure_ascii=False, indent=1), encoding="utf-8")
print("blocks", len(SEQ), "words", sum(len(b["text"].split()) for b in SEQ if b["t"] == "vo"))
