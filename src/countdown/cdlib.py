"""Countdown film helpers (shared by src/usdoc/films/cd-*.py). Each film script builds SEQ with these and calls save().
Standard usdoc shots: P photo · C clip · MAP map · T type · Q quote · S stat · DOC typed doc · PDF scanned page · TL timeline · TAPE
Countdown shots: GAUGE · CHART · PROF (2.5D profile/diagram) · SPLIT (meanwhile) · DEC (decision point) · BOARD (status board) · OPEN (series ident)
Blocks: vo(id, text, *shots) · hold(dur, *shots) · card(n, title) ; the story clock is set with CLOCK anchors in save().
"""
import json
from pathlib import Path

REP, RECON = "Representative footage", "Reconstruction"
DEEP = dict(ref="fd176117735446968cca7911ee4da42b", speed=1.0, name="DEEP STORY (fish.audio library voice)")
_n = [0]


def P(img, kb=None, w=1, **k): return dict(k="photo", img=img, kb=kb or [[1.04, 0.5, 0.5], [1.14, 0.5, 0.5]], w=w, **k)
def C(v, ss, w=1, **k): return dict(k="clip", v=v, ss=ss, w=w, **k)
def MAP(geo, cam, w=1, **k): return dict(k="map", geo=geo, cam=cam, w=w, relief=k.pop("relief", False), kx=k.pop("kx", 0.84), **k)
def T(lines, w=1, **k): return dict(k="type", lines=lines, w=w, **k)
def Q(text, who, w=1, **k): return dict(k="quote", text=text, who=who, w=w, **k)
def S(sub, w=1, **k): return dict(k="stat", sub=sub, w=w, **k)
def DOC(head, lines, w=1, **k): return dict(k="doc", head=head, lines=lines, w=w, sfx=k.pop("sfx", "page"), **k)
def PDF(img, kb, hl=None, w=1, **k): return dict(k="doc", img=img, kb=kb, hl=hl or [], w=w, sfx=k.pop("sfx", "page"), **k)
def TL(items, focus, w=1, **k): return dict(k="timeline", items=items, focus=focus, w=w, sfx=k.pop("sfx", "tick"), **k)
def TAPE(head, sub, caps, w=1, **k): return dict(k="tape", head=head, sub=sub, caps=caps, w=w, **k)

def GAUGE(head, items, sub=None, w=1, **k): return dict(k="gauge", head=head, sub=sub, items=items, w=w, **k)
def g(label, v0, v1, unit="", mn=0, mx=100, **k): return dict(label=label, v0=v0, v1=v1, unit=unit, min=mn, max=mx, **k)
def CHART(head, x, y, series, sub=None, w=1, **k): return dict(k="chart", head=head, sub=sub, x=x, y=y, series=series, w=w, **k)
def PROF(view, w=1, **k): return dict(k="profile", view=view, w=w, **k)
def SPLIT(panels, head="MEANWHILE", w=1, **k): return dict(k="split", panels=panels, head=head, w=w, sfx=k.pop("sfx", "whoosh_b"), **k)
def pan(img, loc, time=None, label=None, kb=None, **k): return dict(img=img, loc=loc, time=time, label=label, kb=kb, **k)
def DEC(n, time, q, opts, pick, w=1, at=0.62, note=None, **k): return dict(k="decision", n=n, time=time, q=q, opts=opts, pick=pick, at=at, note=note, w=w, sfx=k.pop("sfx", [{"src": "tick", "vol": 0.3}, {"src": "hit", "vol": 0.25, "at": 0.1}]), **k)
def BOARD(head, rows, sub=None, w=1, **k): return dict(k="board", head=head, sub=sub, rows=rows, w=w, **k)
def OPEN(sub=None, n=5): return dict(k="cdopen", n=n, sub=sub, sfx=[{"src": "tick", "vol": 0.3}, {"src": "tick", "vol": 0.3, "at": 0.27}, {"src": "tick", "vol": 0.3, "at": 0.54},
                                                                {"src": "tick", "vol": 0.3, "at": 0.81}, {"src": "tick", "vol": 0.3, "at": 1.08}, {"src": "boom_hit", "vol": 0.5, "at": 1.4}])


def _tag(shots, bid):
    out = []
    for s in shots:
        if s:
            s = dict(s); s["bid"] = bid; out.append(s)
    return out


def vo(id, text, *shots, **k): return dict(t="vo", id=id, text=text, shots=_tag(shots, id), **k)
def hold(dur, *shots, id=None, **k):
    _n[0] += 1; bid = id or f"h{_n[0]}"
    return dict(t="hold", id=bid, dur=dur, shots=_tag(shots, bid), **k)
def card(n, title, id=None):
    return hold(5.5, dict(k="card", kicker=n, title=title, sfx=[{"src": "boom_hit", "vol": 0.5, "at": 0.2}]), id=id, chapter=title)
def hl(*rects, at=0.2, step=0.12): return [dict(r=r, at=at + i * step, d=0.1) for i, r in enumerate(rects)]
def hms(h, m=0, s=0): return h * 3600 + m * 60 + s


def save(path, fid, title, seq, music, sfx=(), clock=(), tl=None, fmt="hms", label="", credits=None):
    """clock: [(block_id, story_seconds | None, {fmt, label, hold})] anchors — the clock runs linearly between anchors;
    None hides it from that block on; hold=True keeps the value until the next anchor (then it jumps)."""
    film = dict(id=fid, title=title, voice=DEEP, seq=seq, music=list(music), sfx=list(sfx), credits=credits or {},
                cd=dict(fmt=fmt, label=label, clock=[[a, t, o] for a, t, *oo in clock for o in [oo[0] if oo else {}]], tl=tl))
    ids = [b["id"] for b in seq]
    for a, *_ in clock: assert a in ids, f"clock anchor {a} is not a block id"
    Path(path).with_suffix(".json").write_text(json.dumps(film, ensure_ascii=False, indent=1), encoding="utf-8")
    words = sum(len(b["text"].split()) for b in seq if b["t"] == "vo")
    print(fid, "blocks", len(seq), "words", words, f"~{words / 140:.1f} min of narration")
