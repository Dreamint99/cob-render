"""Shot/block helpers for Declassified films (src/dclass/films/<id>.py: `from _helpers import *`)."""
import json
from pathlib import Path

REP, RECON = "Representative footage", "RECONSTRUCTION"
VOICE = dict(ref="fd176117735446968cca7911ee4da42b", speed=1.0, name="DEEP STORY (fish.audio library voice)")


def P(img, kb=None, w=1, **k): return dict(k="photo", img=img, kb=kb or [[1.04, 0.5, 0.5], [1.14, 0.5, 0.5]], w=w, **k)  # engine photo (img = raw name)
def C(v, ss, w=1, **k): return dict(k="clip", v=v, ss=ss, w=w, **k)  # engine clip
def M(cam, w=1, geo="world", **k): return dict(k="map", cam=cam, w=w, geo=geo, relief=False, kx=0.80, **k)  # engine map (geo/world.json is copied in)
def T(lines, w=1, **k): return dict(k="type", lines=lines, w=w, **k)
def Q(text, who, w=1, **k): return dict(k="quote", text=text, who=who, w=w, **k)
def S(sub, w=1, **k): return dict(k="stat", sub=sub, w=w, **k)
def TL(items, w=1, **k): return dict(k="timeline", items=items, w=w, **k)

# --- Declassified kinds ---
def D(dimg, kb=None, w=1, **k):  # scanned page
    return dict(k="dc_doc", dimg=dimg, kb=kb or [[1.0, 0.5, 0.42], [1.18, 0.5, 0.38]], w=w, sfx=k.pop("sfx", "page"), **k)
def DT(head, lines, w=1, **k):  # typed page (text as quoted in a source)
    return dict(k="dc_doc", head=head, lines=lines, kb=k.pop("kb", [[1.1, 0.5, 0.3], [1.28, 0.5, 0.33]]), w=w, sfx=k.pop("sfx", "type"), **k)
def PR(dimg, cap=None, w=1, **k): return dict(k="dc_print", dimg=dimg, cap=cap, w=w, kb=k.pop("kb", [[1.0, 0.5, 0.5], [1.12, 0.5, 0.45]]), **k)
def ORG(title, nodes, edges, w=1, **k): return dict(k="dc_org", title=title, nodes=nodes, edges=edges, w=w, **k)
def N(id, name, role, x, y, at=0.0, **k): return dict(id=id, name=name, role=role, x=x, y=y, at=at, **k)
def RC(w=1, **k): return dict(k="dc_recon", w=w, sfx=k.pop("sfx", "shutter"), **k)
def CNT(n, sub, w=1, **k): return dict(k="dc_count", n=n, sub=sub, w=w, **k)
def FILES(tabs, pick, title, w=1, **k): return dict(k="dc_files", tabs=tabs, pick=pick, title=title, w=w, sfx=k.pop("sfx", "drawer"), **k)
def BARS(title, bars, w=1, **k): return dict(k="dc_bars", title=title, bars=bars, w=w, **k)
def H(r, at=0.2, d=0.3): return dict(r=r, at=at, d=d)          # highlight rect on a scan
def HL(line, at=0.2, d=0.3): return dict(line=line, at=at, d=d)  # highlight a typed line
def RB(r, peel=None): return dict(r=r, peel=peel) if peel is not None else dict(r=r)  # redaction bar on a scan
def RL(line, peel=None, word=None):
    d = dict(line=line)
    if peel is not None: d["peel"] = peel
    if word: d["word"] = word
    return d
def ST(text, at=0.1, x=0.72, y=0.12, rot=-8, **k): return dict(text=text, at=at, x=x, y=y, rot=rot, **k)

# --- blocks ---
def vo(id, text, *shots, **k): return dict(t="vo", id=id, text=text, shots=[x for x in shots if x], **k)
def hold(dur, *shots, **k): return dict(t="hold", dur=dur, shots=list(shots), **k)
def chap(n, title, id=None):
    return dict(t="hold", id=id, dur=5.5, chapter=title, shots=[dict(k="dc_chapter", n=n, title=title, sfx=[{"src": "drawer", "vol": 0.4, "at": 0.05}, {"src": "boom_hit", "vol": 0.45, "at": 0.3}])])
def opening(sub, ref="", id="declass"):
    return dict(t="hold", id=id, dur=5.8, shots=[dict(k="dc_open", sub=sub, ref=ref, sfx=[{"src": "stamp", "vol": 0.6, "at": 0.9}, {"src": "stamp", "vol": 0.75, "at": 2.1}, {"src": "type", "vol": 0.3, "at": 2.8}])])
def title(t, sub, id="title"):
    return dict(t="hold", id=id, dur=6.0, chapter=None, shots=[dict(k="dc_title", title=t, sub=sub, sfx=[{"src": "boom1_far", "vol": 0.4, "at": 0.2}])])
def end(lines, id="end"): return dict(t="hold", id=id, dur=9.0, shots=[dict(k="end", lines=lines)])
def brand(id="brand"): return dict(t="hold", id=id, dur=6.0, shots=[dict(k="brand", sub="Secret cases. Hidden truths.", sfx=[{"src": "boom1_far", "vol": 0.35, "at": 0.3}])])


def write(file, fid, title_, seq, music, sfx=(), docs_total=0, credits=None, case=""):
    film = dict(id=fid, title=title_, voice=VOICE, seq=seq, music=music, sfx=list(sfx), credits=credits or {}, docs_total=docs_total, case=case, style="declassified")
    Path(file).with_suffix(".json").write_text(json.dumps(film, ensure_ascii=False, indent=1), encoding="utf-8")
    words = sum(len(b["text"].split()) for b in seq if b["t"] == "vo")
    shots = sum(len(b.get("shots", [])) for b in seq)
    print(f"{fid}: blocks {len(seq)}, words {words} (~{words / 145:.1f} min of narration), shots {shots}")
