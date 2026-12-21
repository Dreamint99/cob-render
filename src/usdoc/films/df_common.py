"""THE DATA FILES — shared helpers for the df-* films (Case Unsealed). A film script does
    from df_common import *
then builds SEQ with the helpers and calls write(...). Render engine: src/datafiles (wraps src/usdoc, unchanged).

Media names: every raw file is work/usdoc/raw/<name>.<ext> with <name> prefixed by the film id (e.g. df_ftx_sbf_court);
licences live in work/datafiles/meta/<fid>.json (written by work/datafiles/fetch.py, never the shared raw/meta.json).

Chart grammar (see src/datafiles/DataFiles.tsx): amber = the money this story follows, red = loss / crime, grey = context.
Every chart carries src= (shown on screen as SOURCE · …) and its figure must be in <fid>.facts.md.
fmt dicts: {"pre": "$", "unit": "B"|"M"|"K"|"T", "dec": 1, "post": "%"}  → "$8.0 billion", "12%" …
"""
import json, shutil, sys
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REP, RECON = "Representative footage", "RECONSTRUCTION"
VOICE = dict(ref="fd176117735446968cca7911ee4da42b", speed=1.0, name="DEEP STORY (fish.audio library voice)")
USD = {"pre": "$"}
B = {"pre": "$", "unit": "B"}
Mn = {"pre": "$", "unit": "M"}
PCT = {"post": "%"}

# ---------- usdoc shots ----------
def P(img, kb=None, w=1, **k): return dict(k="photo", img=img, kb=kb or [[1.04, 0.5, 0.5], [1.14, 0.5, 0.5]], w=w, **k)
def PR(img, kb=None, w=1, **k): return P(img, kb or [[1.0, 0.5, 0.5], [1.12, 0.5, 0.45]], w=w, fit="print", **k)
def C(v, ss, w=1, **k): return dict(k="clip", v=v, ss=ss, w=w, **k)
def M(cam, w=1, geo="world", **k): return dict(k="map", cam=cam, w=w, geo=geo, relief=False, kx=0.80, **k)
def T(lines, w=1, **k): return dict(k="type", lines=lines, w=w, **k)
def Q(text, who, w=1, **k): return dict(k="quote", text=text, who=who, w=w, **k)
def S(sub, w=1, **k): return dict(k="stat", sub=sub, w=w, **k)
def DOC(head, lines, w=1, **k): return dict(k="doc", head=head, lines=lines, w=w, sfx=k.pop("sfx", "page"), **k)
def PDF(name, page, kb, hl=None, w=1, **k): return dict(k="doc", img=f"{name}@{page}", kb=kb, hl=hl or [], w=w, sfx=k.pop("sfx", "page"), **k)
def H(r, at=0.2, d=0.3): return dict(r=r, at=at, d=d)
def TL(items, focus=None, w=1, **k): return dict(k="timeline", items=items, focus=len(items) - 1 if focus is None else focus, w=w, **k)
def BLACK(w=1, **k): return dict(k="black", w=w, **k)

# ---------- Data Files chart shots ----------
def OPEN(title, w=1, **k): return dict(k="dfopen", title=title, w=w, sfx=k.pop("sfx", [{"src": "boom_hit", "vol": 0.45, "at": 0.5}]), **k)
def BARS(head, rows, src, fmt=None, w=1, **k):
    """rows: [{"l": label, "v": value, "note"?, "c"?: "red"|"amber"|"grey", "hi"?: True, "vt"?: shown text}]"""
    return dict(k="bars", head=head, rows=rows, src=src, fmt=fmt or {}, w=w, sfx=k.pop("sfx", "tick"), **k)
def COLS(head, items, src, fmt=None, w=1, **k):
    """items: [[label, value, color?, shown?], ...]  hi=index | hiFrom=index"""
    return dict(k="cols", head=head, items=items, src=src, fmt=fmt or {}, w=w, sfx=k.pop("sfx", "tick"), **k)
def LINE(head, series, src, fmt=None, w=1, **k):
    """series: [{"name", "pts": [[x, y], ...], "c": "amber"|"red"|"grey", "area"?: True}], marks=[{"x", "text", "c"?, "left"?}]"""
    return dict(k="line", head=head, series=series, src=src, fmt=fmt or {}, w=w, sfx=k.pop("sfx", "whoosh"), **k)
def COUNT(to, label, src, fmt=None, frm=0, w=1, **k):
    """big ticking number: kicker=, per= (second line), c="red" """
    return dict(k="counter", to=to, **{"from": frm}, label=label, src=src, fmt=fmt or {}, w=w, sfx=k.pop("sfx", "tick"), **k)
def FLOW(head, nodes, edges, src, w=1, **k):
    """nodes: [{"id", "l", "sub"?, "x": 0..1, "y": 0..1, "c"?, "at"?: 0..1}]  edges: [{"a", "b", "v", "l"?, "c"?, "at"?: 0..1, "d"?}]"""
    return dict(k="flow", head=head, nodes=nodes, edges=edges, src=src, w=w, sfx=k.pop("sfx", "whoosh"), **k)
def CMP(head, a, b, src, fmt=None, w=1, **k):
    """a/b: {"l", "v", "sub"?, "c"?, "vt"?}; verdict="×48" """
    return dict(k="compare", head=head, a=a, b=b, src=src, fmt=fmt or {}, w=w, sfx=k.pop("sfx", "tick"), **k)
def SQ(head, items, src, fmt=None, w=1, **k):
    """proportional squares (area = value): items [{"l", "v", "c"?, "vt"?}], the last one is amber by default"""
    return dict(k="squares", head=head, items=items, src=src, fmt=fmt or {}, w=w, sfx=k.pop("sfx", "tick"), **k)
def TX(head, cols, rows, src, w=1, **k):
    """ledger typed row by row; last column = status stamp (BLOCKED/REJECTED/... red, others amber). total=, widths=, hi= """
    return dict(k="tx", head=head, cols=cols, rows=rows, src=src, w=w, sfx=k.pop("sfx", "tick"), **k)
def DOTS(head, n, k_, label, src, w=1, **k):
    """unit grid: k_ of n cells filled (c=red default), big= text, label= right-hand caption"""
    return dict(k="dots", head=head, n=n, k_=k_, label=label, src=src, w=w, sfx=k.pop("sfx", "tick"), **k)
def SPLIT(img, head, rows, w=1, **k):
    """photo left half + a column of figures right: rows [{"l": label, "v": number, "fmt"?, "c"?} | {"l", "vt": text}]; src2= source"""
    return dict(k="split", img_split=img, head=head, rows=rows, w=w, **k)

def REVEAL(w=1, img=None, **k):
    """document reveal on a desk: img="name@page" (PDF/photo) or typed head=[...], lines=[...];
    red=[{"r": [x0,y0,x1,y1]} | {"line": i}, "peel": 0..1]  hl=[{"r"|"line", "at", "d"}]  ink={"text", "at", "x", "y", "rot"?, "c"?} (NOT stamp=, which usdoc uses)  tag="FILE …" """
    d = dict(k="reveal", w=w, sfx=k.pop("sfx", "page"), **k)
    if img: d["img_reveal"] = img
    return d


# ---------- blocks ----------
def vo(id, text, *shots, **k): return dict(t="vo", id=id, text=text, shots=[x for x in shots if x], **k)
def hold(dur, *shots, **k): return dict(t="hold", dur=dur, shots=list(shots), **k)
def card(n, title, id=None): return dict(t="hold", id=id, dur=5.5, chapter=title, shots=[dict(k="card", kicker=n, title=title, sfx=[{"src": "boom_hit", "vol": 0.5, "at": 0.2}])])
def title_card(title, sub, id="title"): return hold(7.5, dict(k="title", title=title, sub=sub, sfx={"src": "boom_hit", "vol": 0.6, "at": 0.3}), id=id)
def end_cards(title, lines):
    return [hold(9.0, dict(k="end", lines=[title] + lines), id="end"),
            hold(6.0, dict(k="brand", sub="Secret cases. Hidden truths.", sfx=[{"src": "boom1_far", "vol": 0.35, "at": 0.3}]), id="brand")]

MUSIC_DIR = ROOT / "public/usdoc/hanssen/audio"


def setup(fid):
    """copy the shared sound library + world/usa geo into public/usdoc/<fid> (once)"""
    pub = ROOT / f"public/usdoc/{fid}"
    (pub / "audio").mkdir(parents=True, exist_ok=True); (pub / "geo").mkdir(parents=True, exist_ok=True)
    for f in MUSIC_DIR.glob("*.mp3"):
        if not (pub / "audio" / f.name).exists(): shutil.copy2(f, pub / "audio" / f.name)
    for g in ("world.json", "usa.json"):
        if not (pub / "geo" / g).exists(): shutil.copy2(ROOT / "public/usdoc/hanssen/geo" / g, pub / "geo" / g)


def write(fid, title, file_no, seq, music, sfx=None, here=None):
    meta_p = ROOT / f"work/datafiles/meta/{fid}.json"
    meta = json.loads(meta_p.read_text(encoding="utf-8")) if meta_p.exists() else {}
    credits = {n: m.get("credit_line", "") for n, m in meta.items() if m.get("credit_line")}
    film = dict(id=fid, title=title, file=file_no, voice=VOICE, seq=seq, music=music, sfx=sfx or [], credits=credits)
    out = Path(here).with_suffix(".json") if here else ROOT / f"src/usdoc/films/{fid}.json"
    out.write_text(json.dumps(film, ensure_ascii=False, indent=1), encoding="utf-8")
    setup(fid)
    words = sum(len(b["text"].split()) for b in seq if b["t"] == "vo")
    shots = sum(len(b.get("shots", [])) for b in seq)
    print(f"{fid}: blocks {len(seq)} · words {words} (~{words / 150:.1f} min VO) · shots {shots}")
