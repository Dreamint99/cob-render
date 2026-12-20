"""Cold Case Board authoring helpers. A film script (src/coldcase/films/cb-<x>.py) does `from cb_lib import *`, builds SEQ
and calls save(FILM) → writes src/usdoc/films/cb-<x>.json (read by scripts/coldcase_make.py).

Usdoc shots (drawn by the usdoc engine, see src/usdoc/Engine.tsx): P photo · C clip · M map · T type · Q quote · S stat · DOC typed doc
· PDF page of a raw PDF · TL timeline · BLACK.   Board shots (drawn by src/coldcase/Board.tsx): Board(...).shot(...) · EV evidence bag ·
SUS suspect file · CLUES tally · opener (COLD CASE BOARD card).
Blocks: vo(id, text, *shots) · hold(sec, *shots) · card(n, title) chapter card · title(...) · end(...) · brand().
Board coordinates: the wall is 3600 x 2000 board px; camera keyframes are [x, y, zoom] (x,y = board point at screen centre,
zoom 0.53 ≈ whole wall, 1.0 = 1 board px per screen px, 1.6 = close-up on one card).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REP, RECON = "Representative footage", "RECONSTRUCTION"
DEEP_STORY = dict(ref="fd176117735446968cca7911ee4da42b", speed=1.0, name="DEEP STORY (fish.audio library voice)")
BW, BH = 3600, 2000


# ---------------- usdoc shots ----------------
def P(img, kb=None, w=1, **k): return dict(k="photo", img=img, kb=kb or [[1.04, 0.5, 0.5], [1.14, 0.5, 0.5]], w=w, **k)
def C(v, ss, w=1, **k): return dict(k="clip", v=v, ss=ss, w=w, **k)
def M(cam, w=1, geo="world", **k): return dict(k="map", cam=cam, w=w, geo=geo, relief=False, **k)
def T(lines, w=1, **k): return dict(k="type", lines=lines, w=w, **k)
def Q(text, who, w=1, **k): return dict(k="quote", text=text, who=who, w=w, **k)
def S(sub, w=1, **k): return dict(k="stat", sub=sub, w=w, **k)
def DOC(head, lines, w=1, **k): return dict(k="doc", head=head, lines=lines, w=w, sfx=k.pop("sfx", "page"), **k)
def PDF(img_page, kb, hl=None, w=1, **k): return dict(k="doc", img=img_page, kb=kb, hl=hl or [], w=w, sfx=k.pop("sfx", "page"), **k)
def HL(r, at=0.2, d=0.3): return dict(r=r, at=at, d=d)
def TL(items, focus=None, w=1, **k): return dict(k="timeline", items=items, focus=len(items) - 1 if focus is None else focus, w=w, **k)
def BLACK(w=1, **k): return dict(k="black", w=w, **k)


# ---------------- board shots ----------------
def EV(img, title, ev, sub=None, head="EXHIBIT", w=1, **k):
    """evidence bag close-up; ev = dict(item=, case=, date=, desc=)"""
    return dict(k="evbag", img=img, title=title, ev=ev, sub=sub, head=head, w=w, sfx=k.pop("sfx", [{"src": "bag", "vol": 0.3}]), **k)


def SUS(name, rows, img=None, stamp=None, col=None, at=0.62, kicker="PERSON OF INTEREST", file="SUSPECT FILE", w=1, **k):
    """suspect file card; rows = [(label, value), ...]; stamp e.g. 'RULED OUT' / 'PRIME SUSPECT' / 'CHARGED' slams at `at` (0..1)"""
    sfx = [{"src": "folder", "vol": 0.35}]
    d = dict(k="suspect", name=name, rows=[list(r) for r in rows], kicker=kicker, file=file, w=w, **k)
    if img: d["img"] = img
    if stamp:
        d.update(stamp2=stamp, stampAt=at, stampCol=col)
        d["_stamp_sfx"] = at
    d["sfx"] = sfx
    return d


def CLUES(lst, of, sub=None, w=1, **k):
    """full-screen tally: the last entry of lst is the new clue (typed + ticked)"""
    return dict(k="clues", list=lst, of=of, sub=sub, w=w, sfx=k.pop("sfx", [{"src": "typewriter", "vol": 0.35, "at": 0.9}, {"src": "stampslam", "vol": 0.25, "at": 1.7}]), **k)


def opener(file, sub, dur=6.0, id="ccb"):
    return dict(t="hold", id=id, dur=dur, shots=[dict(k="ccb", file=file, sub=sub, sfx=[{"src": "pin", "vol": 0.5, "at": 0.3}, {"src": "string", "vol": 0.35, "at": 0.9}, {"src": "boom_hit", "vol": 0.4, "at": 0.25}])])


class Board:
    """The evidence wall. add()/string()/stamp()/clue() queue changes; shot() emits a board shot that shows everything pinned so
    far, animating the queued changes in (items pinned one after another, then strings, then stamps, then the clue counter)."""

    def __init__(self, of=10):
        self.items, self.order, self.strings = {}, [], []
        self.q_items, self.q_strings, self.q_stamps = [], [], []
        self.clues, self.of, self.q_clue = 0, of, None

    def add(self, id, k, x, y, w, **kw):
        assert id not in self.items, id
        it = dict(id=id, k=k, x=x, y=y, w=w, **kw)
        it.setdefault("rot", round(((hash(id) % 7) - 3) * 0.7, 1))
        self.items[id] = it; self.order.append(id); self.q_items.append(id)
        return id

    # convenience item makers
    def photo(self, id, img, x, y, w=420, **kw): return self.add(id, "photo", x, y, w, img=img, **kw)
    def polaroid(self, id, x, y, w=360, img=None, cap="", **kw): return self.add(id, "polaroid", x, y, w, img=img, cap=cap, **kw)
    def card(self, id, x, y, w=560, title="", lines=(), **kw): return self.add(id, "card", x, y, w, title=title, lines=list(lines), **kw)
    def note(self, id, x, y, w=300, lines=(), **kw): return self.add(id, "note", x, y, w, lines=list(lines), pin=kw.pop("pin", "none"), **kw)
    def tag(self, id, x, y, text, w=440, **kw): return self.add(id, "tag", x, y, w, title=text, rot=kw.pop("rot", 0), **kw)
    def doc(self, id, img, x, y, w=520, **kw): return self.add(id, "doc", x, y, w, img=img, **kw)
    def chart(self, id, x, y, w=900, title="", bars=(), unit="", **kw): return self.add(id, "chart", x, y, w, title=title, bars=[list(b) for b in bars], unit=unit, rot=kw.pop("rot", -0.6), **kw)
    def strip(self, id, x, y, w=2600, marks=(), focus=None, **kw): return self.add(id, "strip", x, y, w, marks=[list(m) for m in marks], focus=focus, rot=kw.pop("rot", 0), pin=kw.pop("pin", "white"), **kw)

    def string(self, a, b, **kw): self.q_strings.append(dict(a=a, b=b, **kw))
    def stamp(self, id, t, col=None): self.q_stamps.append((id, t, col))
    def unstamp(self, id): self.items[id].pop("stamp", None)
    def set(self, id, **kw): self.items[id].update(kw)
    def remove(self, id):
        self.items.pop(id); self.order.remove(id); self.strings = [s for s in self.strings if id not in (s["a"], s["b"])]
    def clue(self, label=None): self.clues += 1; self.q_clue = label or ""

    def look(self, id, z=1.3, dx=0, dy=0):
        it = self.items[id]; return [it["x"] + dx, it["y"] + dy, z]

    def wide(self, z=0.53): return [BW / 2, BH / 2, z]

    def shot(self, cam=None, w=1, gap=0.55, t0=0.35, focus=None, hud=True, **k):
        """cam: list of [x, y, z] keyframes (default: slow push on the wall); items queued since the last shot pin in at t0, t0+gap…"""
        t = t0; sfx = []
        for id in self.q_items:
            self.items[id]["_at"] = round(t, 2); sfx.append({"src": "pin", "vol": 0.45, "at": round(t + 0.25, 2)}); t += gap
        for s in self.q_strings:
            s["at"] = round(t, 2); sfx.append({"src": "string", "vol": 0.3, "at": round(t, 2)}); t += 0.5; self.strings.append(s)
        for id, txt, col in self.q_stamps:
            self.items[id]["stamp"] = dict(t=txt, at=round(t, 2), col=col); self.items[id]["_sat"] = 1
            sfx.append({"src": "stampslam", "vol": 0.4, "at": round(t + 0.1, 2)}); t += 0.7
        items = []
        for id in self.order:
            it = dict(self.items[id]); a = it.pop("_at", None); it.pop("_sat", None)
            it["at"] = a
            if "stamp" in it and it["stamp"]:
                st = dict(it["stamp"]); st["at"] = st["at"] if self.items[id].get("_sat") else None; it["stamp"] = st
            items.append(it)
        strings = []
        for s in self.strings:
            s2 = dict(s); s2["at"] = s.get("at") if s in self.q_strings else None; strings.append(s2)
        clue = None
        if hud and (self.clues or self.q_clue is not None):
            clue = dict(n=self.clues, of=self.of, at=round(t + 0.2, 2) if self.q_clue is not None else None, label=self.q_clue or None)
            if self.q_clue is not None: sfx.append({"src": "tick", "vol": 0.4, "at": round(t + 0.2, 2)})
        for id in self.items: self.items[id].pop("_at", None); self.items[id].pop("_sat", None)
        for s in self.strings: s.pop("at", None)
        self.q_items, self.q_strings, self.q_stamps, self.q_clue = [], [], [], None
        d = dict(k="board", items=items, strings=strings, cam=cam or [[BW / 2, BH / 2, 0.55], [BW / 2, BH / 2, 0.6]], w=w, sfx=sfx, **k)
        if clue: d["clue"] = clue
        if focus: d["focus"] = focus
        return d


# ---------------- blocks ----------------
def vo(id, text, *shots, **k): return dict(t="vo", id=id, text=text, shots=[x for x in shots if x], **k)
def hold(dur, *shots, **k): return dict(t="hold", dur=dur, shots=list(shots), **k)
def card(n, title, id=None): return dict(t="hold", id=id, dur=5.5, chapter=title, shots=[dict(k="card", kicker=n, title=title, sfx=[{"src": "boom_hit", "vol": 0.5, "at": 0.2}])])
def title(t, sub, dur=7.5, id="title"): return hold(dur, dict(k="title", title=t, sub=sub, sfx={"src": "boom_hit", "vol": 0.6, "at": 0.3}), id=id)
def end(lines, dur=9.0): return hold(dur, dict(k="end", lines=lines), id="end")
def brand(dur=6.0): return hold(dur, dict(k="brand", sub="Secret cases. Hidden truths.", sfx=[{"src": "boom1_far", "vol": 0.35, "at": 0.3}]), id="brand")


def save(film):
    fid = film["id"]
    film.setdefault("voice", DEEP_STORY)
    film.setdefault("credits", {})
    p = ROOT / f"src/usdoc/films/{fid}.json"
    p.write_text(json.dumps(film, ensure_ascii=False, indent=1), encoding="utf-8")
    seq = film["seq"]
    words = sum(len(b["text"].split()) for b in seq if b["t"] == "vo")
    shots = sum(len(b.get("shots", [])) for b in seq)
    print(f"{fid}: blocks {len(seq)}, words {words} (~{words / 145:.1f} min of narration), shots {shots} -> {p.relative_to(ROOT)}")
