// Real Masum story engine: one spec → long film (1920x1080) or reel (1080x1920). Real photos/footage first, graphics only where they explain.
// Specs: src/rmlong/specs/<id>.json → scripts/rmlong_make.py voices them and writes src/rmlong/props/<id>.json (shots already timed).
// Themes give each series its own world: atlas (countries: paper, ink, vermilion) · case (Bangladesh case files: ink, bone, amber).
// Restraint rule: slow moves, hard cuts or short dissolves, one accent, no glitch/shake/flashy zoom.
import React from "react";
import { AbsoluteFill, Audio, Easing, Img, Loop, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { feature } from "topojson-client";
import world from "world-atlas/countries-50m.json";

export type Shot = { k: string; from: number; len: number; tr?: string; [x: string]: any };
export type Cap = { w: string; a: number; b: number };
export type Para = { src?: string; frames: number; shots: Shot[]; caps?: Cap[] };
export type Film = { id: string; theme: any; vertical?: boolean; title: string; music?: { file: string; from: number; vol?: number }[]; paras: Para[]; credits: Record<string, string>; hook?: string };
export const filmLen = (f: Film) => f.paras.reduce((a, p) => a + p.frames, 0);

const TH = {
  atlas: { bg: "#EDE4D1", ink: "#1D1A16", mut: "#6E6455", acc: "#C93A22", land: "#DCCFB4", sea: "#B9CDC9", line: "rgba(29,26,22,.32)", card: "#F8F3E7", on: "#F8F3E7", dark: false },
  case: { bg: "#121614", ink: "#ECE6D8", mut: "#98988B", acc: "#F0B429", land: "#29312D", sea: "#0E1716", line: "rgba(236,230,216,.28)", card: "#1C221F", on: "#17150E", dark: true },
  work: { bg: "#F2EFE9", ink: "#15171C", mut: "#6B6A68", acc: "#FF5A1F", land: "#DDD8CE", sea: "#C9D3D6", line: "rgba(21,23,28,.16)", card: "#FFFFFF", on: "#FFFFFF", dark: false },
};
let HEAD = "RMSerif"; // the work theme (income, AI skills) speaks in the clean Anek face, the story themes in serif
type Th = typeof TH.atlas;
const Ctx = React.createContext<{ th: Th; v: boolean; id: string; credits: Record<string, string> }>({ th: TH.atlas, v: false, id: "", credits: {} });
const useC = () => React.useContext(Ctx);

const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const OUT = Easing.bezier(0.16, 1, 0.3, 1), IO = Easing.bezier(0.45, 0, 0.2, 1);
const r = (f: number, a: number, b: number, e = OUT) => interpolate(f, [a, b], [0, 1], { ...cl, easing: e });
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const bnd = (s: string | number) => String(s).replace(/\d/g, (d) => "০১২৩৪৫৬৭৮৯"[+d]);
const group = (n: number) => { const s = String(Math.round(n)); if (s.length <= 3) return s; const h = s.slice(0, -3).replace(/\B(?=(\d{2})+(?!\d))/g, ","); return h + "," + s.slice(-3); };
const serif = (size: number): React.CSSProperties => HEAD === "RMAnek" ? { fontFamily: "RMAnek", fontWeight: 750, fontSize: size * 1.04, lineHeight: 1.24, fontVariationSettings: `"wdth" 86` } : { fontFamily: "RMSerif", fontWeight: 700, fontSize: size, lineHeight: 1.28 };
const sans = (size: number, w = 600, wd = 92): React.CSSProperties => ({ fontFamily: "RMAnek", fontWeight: w, fontSize: size, lineHeight: 1.3, fontVariationSettings: `"wdth" ${wd}` });
const rnd = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

const useFonts = () => {
  const [h] = React.useState(() => delayRender("fonts"));
  React.useEffect(() => {
    Promise.all([["RMSerif", "NotoSerifBengali.ttf", "100 900"], ["RMAnek", "AnekBangla.ttf", "100 800"]].map(([n, f, w]) => {
      const ff = new FontFace(n, `url(${staticFile("fonts/" + f)})`, { weight: w });
      return ff.load().then(() => document.fonts.add(ff));
    })).then(() => continueRender(h));
  }, [h]);
};

/* ---------- media ---------- */
const GRADE = { work: "contrast(1.04) saturate(.95)", atlas: "contrast(1.05) saturate(1.06)", case: "contrast(1.08) saturate(.86) brightness(.95)" };
const Media: React.FC<{ m: string; f: number; len: number; mv?: string; pos?: string; start?: number; rate?: number }> = ({ m, f, len, mv = "in", pos = "50% 50%", start = 0, rate = 1 }) => {
  const { id, th } = useC(); const p = f / Math.max(1, len);
  const z = mv === "out" ? 1.13 - 0.1 * p : mv === "hold" ? 1.03 : 1.03 + 0.1 * p;
  const x = mv === "left" ? lerp(2.4, -2.4, p) : mv === "right" ? lerp(-2.4, 2.4, p) : 0, y = mv === "up" ? lerp(2.4, -2.4, p) : mv === "down" ? lerp(-2.4, 2.4, p) : 0;
  const zz = "left right up down".includes(mv) ? 1.09 : z;
  // the zoom grows from `pos`, so the spare picture on each side is (zz-1)*pos: never slide further than that, or a black strip shows
  const [px, py] = (pos + " 50%").split(" ").map((t) => ({ left: 0, top: 0, center: 50, right: 100, bottom: 100 } as Record<string, number>)[t] ?? parseFloat(t)), hr = (zz - 1) * 100;
  const cl = (t: number, o: number) => Math.max(-hr * (1 - o / 100), Math.min((hr * o) / 100, t));
  const st: React.CSSProperties = { width: "100%", height: "100%", objectFit: "cover", objectPosition: pos, transform: `translate(${cl(x, px)}%,${cl(y, py)}%) scale(${zz})`, transformOrigin: pos, filter: th.dark ? GRADE.case : th === (TH.work as Th) ? GRADE.work : GRADE.atlas };
  return m.endsWith(".mp4") ? <OffthreadVideo src={staticFile(`rmlong/${id}/${m}`)} style={{ ...st, transform: "scale(1.02)" }} muted startFrom={Math.round(start * 30)} playbackRate={rate} />
    : <Img src={staticFile(`rmlong/${id}/${m}`)} style={st} />;
};
const Credit: React.FC<{ m: string; dark?: boolean }> = ({ m, dark }) => {
  const { credits, v, th } = useC(); const c = credits[m]; if (!c) return null;
  return <div style={{ position: "absolute", right: v ? 40 : 44, top: v ? 172 : 34, ...sans(v ? 19 : 18, 500), color: dark ? th.mut : "rgba(255,255,255,.82)", textShadow: dark ? "none" : "0 1px 8px rgba(0,0,0,.9)", maxWidth: v ? 700 : 900, textAlign: "right" }}>{c}</div>;
};
const Lower: React.FC<{ cap: string; sub?: string; f: number }> = ({ cap, sub, f }) => {
  const { v, th } = useC(); const k = r(f, 8, 30);
  return <div style={{ position: "absolute", left: v ? 56 : 96, bottom: v ? 780 : 92, maxWidth: v ? 860 : 1250, opacity: k }}>
    <div style={{ width: 64 * k, height: 5, background: th.acc, marginBottom: 14 }} />
    <div style={{ ...serif(v ? 46 : 48), color: "#FBF6EA", textShadow: "0 2px 22px rgba(0,0,0,.85)" }}>{cap}</div>
    {sub ? <div style={{ ...sans(v ? 30 : 28, 500), color: "rgba(251,246,234,.86)", textShadow: "0 2px 14px rgba(0,0,0,.9)", marginTop: 4 }}>{sub}</div> : null}
  </div>;
};
// hand-drawn ring/arrow: x,y,rx,ry are fractions of the frame
const Ann: React.FC<{ a: any; f: number }> = ({ a, f }) => {
  const { width: W, height: H } = useVideoConfig(); const { th } = useC();
  const at = a.d ?? 26, k = r(f, at, at + 26, IO), x = a.x * W, y = a.y * H, rx = (a.rx ?? 0.08) * W, ry = (a.ry ?? 0.12) * H;
  let d = ""; for (let i = 0; i <= 44; i++) { const t = (i / 40) * Math.PI * 2 - 2.2, j = 1 + 0.035 * Math.sin(i * 0.9 + a.x * 9) + i * 0.0012; d += `${i ? "L" : "M"}${(x + Math.cos(t) * rx * j).toFixed(1)} ${(y + Math.sin(t) * ry * j).toFixed(1)}`; }
  const lx = (a.lx ?? a.x + 0.16) * W, ly = (a.ly ?? a.y - 0.2) * H, kl = r(f, at + 20, at + 38);
  return <>
    <svg width={W} height={H} style={{ position: "absolute", inset: 0, filter: "drop-shadow(0 2px 6px rgba(0,0,0,.55))" }}>
      <path d={d} fill="none" stroke={th.acc} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - k} />
    </svg>
    {a.t ? <div style={{ position: "absolute", left: lx, top: ly, transform: `rotate(-2deg) scale(${0.94 + 0.06 * kl})`, transformOrigin: "left top", opacity: kl, background: th.acc, color: th.on, padding: "6px 20px 9px", ...sans(38, 700), whiteSpace: "nowrap" }}>{a.t}</div> : null}
  </>;
};

const Full: React.FC<{ s: Shot; f: number }> = ({ s, f }) => <AbsoluteFill style={{ background: "#0b0b0a", overflow: "hidden" }}>
  <Media m={s.m} f={f} len={s.len} mv={s.mv} pos={s.pos} start={s.start} rate={s.rate} />
  <AbsoluteFill style={{ background: s.cap ? "linear-gradient(180deg,rgba(8,8,7,.32),transparent 22%,transparent 48%,rgba(8,8,7,.78))" : "linear-gradient(180deg,rgba(8,8,7,.3),transparent 20%,transparent 72%,rgba(8,8,7,.38))" }} />
  {(s.ann || []).map((a: any, i: number) => <Ann key={i} a={a} f={f} />)}
  {s.cap ? <Lower cap={s.cap} sub={s.sub} f={f} /> : null}
  <Credit m={s.m} />
</AbsoluteFill>;

/* ---------- paper table ---------- */
const Ground: React.FC<{ children?: React.ReactNode; f: number }> = ({ children, f }) => {
  const { th } = useC(); const { width: W, height: H } = useVideoConfig();
  if (th === (TH.work as Th)) return <AbsoluteFill style={{ background: "linear-gradient(160deg,#F8F6F2,#ECE7DE)", overflow: "hidden" }}>{children}</AbsoluteFill>;
  return <AbsoluteFill style={{ background: th.bg, overflow: "hidden" }}>
    <AbsoluteFill style={{ background: th.dark ? "radial-gradient(ellipse at 50% 38%, rgba(255,255,255,.06), transparent 62%)" : "radial-gradient(ellipse at 45% 35%, rgba(255,255,255,.5), transparent 60%), radial-gradient(ellipse at 50% 50%, transparent 55%, rgba(93,70,34,.22))" }} />
    <svg width={W} height={H} style={{ position: "absolute", inset: 0, opacity: th.dark ? 0.1 : 0.2 }}>{Array.from({ length: 90 }, (_, i) => <line key={i} x1={rnd(i) * W} y1={rnd(i + 200) * H} x2={rnd(i) * W + (rnd(i + 400) - 0.5) * 90} y2={rnd(i + 200) * H + (rnd(i + 600) - 0.5) * 26} stroke={th.ink} strokeWidth={0.8} opacity={0.5 * rnd(i + 800)} />)}</svg>
    {children}
  </AbsoluteFill>;
};
const Print: React.FC<{ m: string; w: number; h: number; x: number; y: number; rot: number; f: number; d: number; len: number; cap?: string; pos?: string; mv?: string }> = ({ m, w, h, x, y, rot, f, d, len, cap, pos, mv }) => {
  const { credits } = useC(); const k = r(f, d, d + 24);
  return <div style={{ position: "absolute", left: x - w / 2, top: y - h / 2, width: w, opacity: Math.min(1, k * 2.4), transform: `translateY(${(1 - k) * 70}px) rotate(${rot + (1 - k) * 5}deg)`, background: "#FCFAF3", padding: 16, paddingBottom: cap ? 14 : 16, boxShadow: "0 3px 6px rgba(30,20,5,.25), 0 30px 60px rgba(30,20,5,.34)" }}>
    <div style={{ width: "100%", height: h, overflow: "hidden", background: "#222" }}><Media m={m} f={f} len={len} mv={mv || "in"} pos={pos} /></div>
    {cap ? <div style={{ ...sans(29, 600), color: "#2a251d", padding: "10px 4px 0" }}>{cap}</div> : null}
    {credits[m] ? <div style={{ ...sans(15, 500), color: "#7d735f", padding: "2px 4px 0" }}>{credits[m]}</div> : null}
    <div style={{ position: "absolute", left: "50%", top: -20, width: 150, height: 40, marginLeft: -75, background: "rgba(233,214,160,.78)", transform: `rotate(${rot > 0 ? -3 : 3}deg)`, boxShadow: "0 1px 3px rgba(0,0,0,.18)" }} />
  </div>;
};
const Prints: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { width: W, height: H } = useVideoConfig(); const { v, th } = useC(); const it = s.items as any[]; const n = it.length;
  const L = (s as any).box ? (s as any).box : v ? (n === 1 ? [[540, 760, 860, 760, -2]] : n === 2 ? [[480, 540, 760, 500, -3.5], [600, 1070, 780, 480, 2.6]] : [[400, 440, 660, 380, -4], [680, 800, 660, 400, 3], [420, 1130, 700, 380, -2]])
    : (n === 1 ? [[s.t ? 1240 : 960, 510, 1120, 720, -1.6]] : n === 2 ? [[560, 500, 850, 600, -3], [1370, 560, 850, 600, 2.4]] : [[420, 460, 640, 450, -4], [980, 590, 680, 480, 1.8], [1520, 450, 640, 450, 4]]);
  const p = f / s.len;
  return <Ground f={f}><AbsoluteFill style={{ transform: `scale(${1 + 0.045 * p}) translateX(${(s.i % 2 ? -1 : 1) * 14 * p}px)` }}>
    {it.map((q, i) => { const [x, y, w, h, rot] = L[i]; return <Print key={i} m={q.m} cap={q.cap} pos={q.pos} mv={q.mv} x={x} y={y} w={w} h={h} rot={rot} f={f} len={s.len} d={i * Math.min(38, (s.len * 0.55) / n)} />; })}
  </AbsoluteFill>
    {s.t && !v ? <div style={{ position: "absolute", left: 96, top: H * 0.3, width: 500, opacity: r(f, 10, 34) }}><div style={{ width: 60, height: 6, background: th.acc, marginBottom: 22 }} /><div style={{ ...serif(62), color: th.ink }}>{s.t}</div>{s.sub ? <div style={{ ...sans(31, 500), color: th.mut, marginTop: 14 }}>{s.sub}</div> : null}</div> : null}
  </Ground>;
};

/* ---------- map (Natural Earth 50m) ---------- */
const GEO = (feature(world as any, (world as any).objects.countries) as any).features as any[];
const EXTRA: Record<string, any> = {};
const ringsOf = (g: any): number[][][] => !g ? [] : g.type === "Polygon" ? g.coordinates : g.type === "MultiPolygon" ? g.coordinates.flat() : [];
const useGeo = (id: string, name?: string) => {
  const key = id + "/" + name; const [, up] = React.useState(0); const [h] = React.useState(() => (name && !EXTRA[key] ? delayRender("geo " + key) : null));
  React.useEffect(() => { if (h === null) return; fetch(staticFile(`rmlong/${id}/geo/${name}.json`)).then((x) => x.json()).then((j) => { EXTRA[key] = j; up((q) => q + 1); continueRender(h); }); }, [h]);
  return name ? EXTRA[key] : null;
};
const merc = (lat: number) => (180 / Math.PI) * Math.log(Math.tan(Math.PI / 4 + (lat * Math.PI) / 360));
const MapS: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { th, v, id } = useC(); const { width: W, height: H } = useVideoConfig(); const extra = useGeo(id, s.geo);
  const c0 = s.cam[0], c1 = s.cam[1] || c0; const k = r(f, s.hold0 ?? 8, Math.min(s.len * 0.62, 110), IO);
  const zf = v ? 0.68 : 1, z = Math.exp(lerp(Math.log(c0[2]), Math.log(c1[2]), k)) * zf * (1 + 0.025 * (f / s.len));
  const cx = lerp(c0[0], c1[0], k), cy = merc(lerp(c0[1], c1[1], k)); const oy = v ? H * 0.42 : H / 2;
  const P = (lo: number, la: number): [number, number] => [W / 2 + (lo - cx) * z, oy - (merc(Math.max(-84, Math.min(84, la))) - cy) * z];
  const path = (rings: number[][][]) => { let d = ""; for (const g of rings) { let a = 1e9, b = -1e9, c = 1e9, e = -1e9, wrap = false; const q: string[] = [];
    for (let i = 0; i < g.length; i++) { if (i && Math.abs(g[i][0] - g[i - 1][0]) > 180) wrap = true; const [x, y] = P(g[i][0], g[i][1]); a = Math.min(a, x); b = Math.max(b, x); c = Math.min(c, y); e = Math.max(e, y); q.push(x.toFixed(1) + " " + y.toFixed(1)); }
    if (wrap || b < -50 || a > W + 50 || e < -50 || c > H + 50) continue; d += "M" + q.join("L") + "Z"; } return d; };
  const hl: string[] = s.hl || [];
  return <AbsoluteFill style={{ background: th.sea, overflow: "hidden" }}>
    <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
      {s.nobase ? <rect width={W} height={H} fill={th.land} /> : GEO.map((g, i) => { const d = path(ringsOf(g.geometry)); if (!d) return null; const on = hl.includes(g.properties.name);
        return <path key={i} d={d} fill={on ? th.acc : th.land} fillOpacity={on ? lerp(0.12, 0.86, r(f, 22, 60)) : 1} stroke={th.line} strokeWidth={on ? 2.4 : 1.3} strokeLinejoin="round" />; })}
      {extra ? (extra.features as any[]).map((g, i) => { if (g.geometry.type.includes("LineString")) { const L = (g.geometry.type === "LineString" ? [g.geometry.coordinates] : g.geometry.coordinates) as number[][][];
        return <path key={"l" + i} d={L.map((q) => "M" + q.map((c) => P(c[0], c[1]).map((n) => n.toFixed(1)).join(" ")).join("L")).join("")} fill="none" stroke={th.ink} strokeOpacity={0.6} strokeWidth={3} strokeLinejoin="round" />; }
        const st = (s.fills || {})[g.properties.country] || th.acc; const k2 = r(f, 20 + i * 0.35, 44 + i * 0.35);
        return <path key={"x" + i} d={path(ringsOf(g.geometry))} fill={st} fillOpacity={0.85 * k2} stroke={th.ink} strokeOpacity={k2 * 0.7} strokeWidth={1.2} />; }) : null}
      {(s.route || []).length ? (() => { const q = (s.route as number[][]).map(([a, b]) => P(a, b)); const kk = r(f, s.rd ?? 30, (s.rd ?? 30) + 60, IO); return <path d={"M" + q.map((a) => a.join(" ")).join("L")} fill="none" stroke={th.ink} strokeWidth={6} strokeDasharray="1 1" pathLength={1} strokeDashoffset={1 - kk} strokeLinecap="round" />; })() : null}
    </svg>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, transparent 52%, rgba(20,14,4,.34))" }} />
    {(s.labels || []).map((p: any, i: number) => { const [x, y] = P(p.ll[0], p.ll[1]); return <div key={"t" + i} style={{ position: "absolute", left: x, top: y, transform: "translate(-50%,-50%)", whiteSpace: "nowrap", ...serif(p.size || 48), color: p.c || th.ink, opacity: (p.o ?? 0.92) * r(f, p.d ?? 16, (p.d ?? 16) + 18) }}>{p.t}</div>; })}
    {(s.pins || []).map((p: any, i: number) => { const [x, y] = P(p.ll[0], p.ll[1]); const d = p.d ?? 40 + i * 16, kk = r(f, d, d + 18); const left = p.side === "l";
      return <div key={i} style={{ position: "absolute", left: x, top: y, opacity: kk }}>
        <div style={{ position: "absolute", left: -12, top: -12, width: 24, height: 24, borderRadius: 12, background: "#fff", border: `7px solid ${th.dark ? "#111" : th.ink}`, boxSizing: "border-box", transform: `scale(${kk})` }} />
        <div style={{ position: "absolute", [left ? "right" : "left"]: 24, top: -34, whiteSpace: "nowrap", background: th.card, color: th.ink, padding: "5px 18px 9px", ...sans(p.size || 36, 700), boxShadow: "0 6px 18px rgba(0,0,0,.24)" }}>{p.t}{p.sub ? <span style={{ ...sans(25, 500), color: th.mut, marginLeft: 12 }}>{p.sub}</span> : null}</div>
      </div>; })}
    {s.t ? <div style={{ position: "absolute", left: v ? 56 : 90, top: v ? 210 : 74, background: th.card, color: th.ink, padding: "10px 26px 16px", ...serif(v ? 46 : 46), opacity: r(f, 6, 24), boxShadow: "0 10px 30px rgba(0,0,0,.2)" }}>{s.t}</div> : null}
    <div style={{ position: "absolute", right: 40, bottom: v ? 545 : 26, ...sans(16, 500), color: th.dark ? "rgba(255,255,255,.5)" : "rgba(29,26,22,.6)" }}>{s.src || "ম্যাপ: Natural Earth"}</div>
  </AbsoluteFill>;
};

/* ---------- words and numbers ---------- */
const Back: React.FC<{ s: Shot; f: number; children: React.ReactNode }> = ({ s, f, children }) => s.m
  ? <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}><AbsoluteFill><Media m={s.m} f={f} len={s.len} mv={s.mv} pos={s.pos} start={s.start} /></AbsoluteFill><AbsoluteFill style={{ background: "rgba(10,9,7,.62)" }} />{children}<Credit m={s.m} /></AbsoluteFill>
  : <Ground f={f}>{children}</Ground>;
const Word: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { th, v } = useC(); const col = s.m ? "#FBF6EA" : th.ink; const hl = (s.hl || "").split(" ").filter(Boolean); let n = 0; const lines = String(s.t).split("\n");
  const longest = Math.max(...lines.map((l) => l.length)); const wk = HEAD === "RMAnek" ? 1.22 : 1; const size = s.size || Math.round(wk * Math.min(v ? 118 : 150, Math.round((v ? 1560 : 2900) / Math.max(9, longest))));
  return <Back s={s} f={f}><AbsoluteFill style={{ justifyContent: "center", alignItems: v ? "flex-start" : s.left ? "flex-start" : "center", padding: v ? "0 64px 260px" : "0 130px", textAlign: v || s.left ? "left" : "center", transform: `scale(${1 + 0.03 * (f / s.len)})` }}>
    {lines.map((l, i) => <div key={i} style={{ ...serif(size), color: col }}>{l.split(" ").map((w) => { const d = n++ * 4; const k = r(f, d, d + 18); const on = hl.includes(w);
      return <span key={n} style={{ display: "inline-block", marginRight: "0.26em", opacity: k, transform: `translateY(${(1 - k) * 26}px)`, color: on ? (s.m && !th.dark ? "#FF7A5C" : th.acc) : col }}>{w}</span>; })}</div>)}
    {s.sub ? <div style={{ ...sans(v ? 38 : 40, 500), color: s.m ? "rgba(251,246,234,.86)" : th.mut, marginTop: 26, maxWidth: 1300, opacity: r(f, 20, 42) }}>{s.sub}</div> : null}
  </AbsoluteFill></Back>;
};
const Num: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { th, v } = useC(); const k = r(f, 4, Math.min(56, s.len * 0.6)); const val = s.raw || bnd(s.plain ? Math.round(s.n * k) : group(s.n * k)); const col = s.m ? "#FBF6EA" : th.ink;
  return <Back s={s} f={f}><AbsoluteFill style={{ justifyContent: "center", padding: v ? "0 64px 260px" : "0 140px" }}>
    <div style={{ ...serif(v ? 210 : 300), lineHeight: 1.1, color: s.m && !th.dark ? "#FF7A5C" : th.acc, whiteSpace: "nowrap" }}>{s.pre || ""}{val}<span style={{ ...serif(v ? 84 : 110), color: col, marginLeft: 20 }}>{s.u || ""}</span></div>
    <div style={{ width: `${r(f, 14, 50) * (v ? 700 : 900)}px`, height: 4, background: col, opacity: 0.4, margin: "18px 0 24px" }} />
    <div style={{ ...sans(v ? 48 : 52, 600), color: col, maxWidth: v ? 900 : 1300, opacity: r(f, 16, 38) }}>{s.t}</div>
    {s.src ? <div style={{ ...sans(24, 500), color: s.m ? "rgba(251,246,234,.75)" : th.mut, marginTop: 20, opacity: r(f, 26, 44) }}>সূত্র: {s.src}</div> : null}
  </AbsoluteFill></Back>;
};
// a field of marks: n marks, `on` stay lit after the turn (e.g. 952 skulls, 58 left)
const Field: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { th, v } = useC(); const { width: W } = useVideoConfig(); const few = s.n <= 150, cols = few ? (v ? 9 : 17) : v ? 26 : 56, gap = few ? (v ? 106 : 98) : v ? 37 : 30, x0 = v ? 60 : 120, y0 = v ? 320 : 150; const turn = s.turn ?? s.len * 0.45;
  const lit = new Set<number>(); let q = 0; while (lit.size < s.on && q < 9999) lit.add(Math.floor(rnd(q++ + 5) * s.n));
  return <Ground f={f}><svg width={W} height={v ? 1500 : 1080} style={{ position: "absolute", inset: 0 }}>{Array.from({ length: s.n }, (_, i) => { const cx = x0 + (i % cols) * gap + gap / 2, cy = y0 + Math.floor(i / cols) * gap + gap / 2; const a = r(f, (i / s.n) * Math.min(40, turn * 0.6), (i / s.n) * Math.min(40, turn * 0.6) + 10); const o = r(f, turn, turn + 26); const on = lit.has(i);
    return <circle key={i} cx={cx} cy={cy} r={gap * 0.33} fill={on ? th.acc : th.ink} opacity={a * (on ? 1 : lerp(0.8, 0.13, o))} />; })}</svg>
    <div style={{ position: "absolute", left: x0, top: y0 + Math.ceil(s.n / cols) * gap + 40, right: 90, ...serif(v ? 54 : 60), color: th.ink }}>{f < turn ? s.t : s.t2}</div>
  </Ground>;
};
const Quote: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { th, v } = useC(); const col = s.m ? "#FBF6EA" : th.ink; const ws = String(s.t).split(" ");
  return <Back s={s} f={f}><AbsoluteFill style={{ justifyContent: "center", padding: v ? "0 70px 260px" : "0 220px" }}>
    <div style={{ borderLeft: `8px solid ${th.acc}`, paddingLeft: v ? 36 : 52 }}><div style={{ ...serif(s.size || (v ? 58 : 66)), lineHeight: 1.42, color: col }}>{ws.map((w, i) => <span key={i} style={{ opacity: 0.14 + 0.86 * r(f, 6 + (i / ws.length) * Math.min(s.len * 0.55, 90), 16 + (i / ws.length) * Math.min(s.len * 0.55, 90)) }}>{w} </span>)}</div>
      <div style={{ ...sans(v ? 31 : 32, 500), color: s.m ? "rgba(251,246,234,.8)" : th.mut, marginTop: 24, opacity: r(f, 24, 44) }}>{s.by}</div></div>
  </AbsoluteFill></Back>;
};
const Time: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { th, v } = useC(); const it = s.items as [string, string][]; const n = it.length; const step = Math.min(45, (s.len * 0.75) / n);
  if (v) return <Ground f={f}><div style={{ position: "absolute", left: 92, top: 300, width: 5, height: r(f, 0, step * n) * (n * 205 - 60), background: th.acc }} />{it.map(([y, t], i) => { const k = r(f, i * step, i * step + 20); return <div key={i} style={{ position: "absolute", left: 80, top: 288 + i * 205, opacity: k }}><div style={{ position: "absolute", width: 29, height: 29, borderRadius: 15, background: th.acc }} /><div style={{ marginLeft: 66, width: 830 }}><div style={{ ...serif(58), color: th.acc, lineHeight: 1 }}>{y}</div><div style={{ ...sans(38, 600), color: th.ink, marginTop: 8 }}>{t}</div></div></div>; })}</Ground>;
  const w = 1680 / n;
  return <Ground f={f}>{s.t ? <div style={{ position: "absolute", left: 120, top: 190, ...serif(76), color: th.ink, opacity: r(f, 0, 20) }}>{s.t}</div> : null}
    <div style={{ position: "absolute", left: 120, top: 520, height: 5, width: r(f, 0, step * n, Easing.linear) * 1680, background: th.acc }} />
    {it.map(([y, t], i) => { const k = r(f, i * step, i * step + 22); return <div key={i} style={{ position: "absolute", left: 120 + i * w, top: 508, width: w - 34, opacity: k }}><div style={{ width: 29, height: 29, borderRadius: 15, background: th.acc }} /><div style={{ position: "absolute", top: -128, ...serif(n > 4 ? 58 : 92), color: th.ink, whiteSpace: "nowrap" }}>{y}</div><div style={{ ...sans(n > 4 ? 34 : 46, 600), color: th.ink, opacity: 0.82, marginTop: 28 }}>{t}</div></div>; })}</Ground>;
};
const Pair: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { v, th } = useC(); const k = r(f, 0, 26); const B = ({ q, i }: any) => <div style={{ position: "absolute", ...(v ? { left: 0, width: "100%", height: "50%", top: i ? "50%" : 0, transform: `translateX(${(1 - k) * (i ? 100 : -100)}%)` } : { top: 0, height: "100%", width: "50%", left: i ? "50%" : 0, transform: `translateY(${(1 - k) * (i ? 100 : -100)}%)` }), overflow: "hidden" }}>
    <Media m={q.m} f={f} len={s.len} pos={q.pos} mv={i ? "out" : "in"} /><div style={{ position: "absolute", left: 40, bottom: v ? (i ? 330 : 40) : 60, background: th.acc, color: th.on, padding: "6px 22px 10px", ...sans(38, 700) }}>{q.cap}</div><Credit m={q.m} /></div>;
  return <AbsoluteFill style={{ background: "#0b0b0a" }}><B q={s.a} i={0} /><B q={s.b} i={1} /><div style={{ position: "absolute", background: th.bg, ...(v ? { left: 0, right: 0, top: "50%", height: 8, marginTop: -4 } : { top: 0, bottom: 0, left: "50%", width: 8, marginLeft: -4 }) }} /></AbsoluteFill>;
};
// nested squares: one country inside another inside another (order-3 enclave). Schematic, labelled as such.
const Nest: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { th, v } = useC(); const { width: W } = useVideoConfig(); const it = s.items as [string, string][]; const n = it.length; const S = v ? 920 : 860, cx = v ? W / 2 : 1300, cy = v ? 760 : 540, step = (s.len * 0.72) / n; const z = lerp(1, 1.1, f / s.len);
  return <Ground f={f}>{it.map(([lab, c], i) => { const q = S * Math.pow(0.66, i), k = r(f, i * step, i * step + 24); return <div key={i} style={{ position: "absolute", left: cx - (q * z) / 2, top: cy - (q * z) / 2, width: q * z, height: q * z, borderRadius: 18 + 16 * rnd(i), background: c, opacity: k, transform: `rotate(${[0, -3, 4, -5][i % 4]}deg) scale(${0.86 + 0.14 * k})`, boxShadow: "0 12px 40px rgba(0,0,0,.35)", border: "3px solid rgba(255,255,255,.75)", boxSizing: "border-box" }}><div style={{ position: "absolute", left: 18, top: 10, ...sans(Math.max(23, 40 - i * 6), 700), color: "#fff", textShadow: "0 1px 8px rgba(0,0,0,.6)" }}>{lab}</div></div>; })}
    <div style={{ position: "absolute", left: v ? 64 : 110, top: v ? 200 : 300, width: v ? 940 : 640, ...serif(v ? 50 : 62), color: th.ink, opacity: r(f, 4, 26) }}>{s.t}</div>
    <div style={{ position: "absolute", left: v ? 64 : 110, top: v ? 1270 : 960, ...sans(22, 500), color: th.mut }}>বোঝানোর নকশা, মাপ অনুযায়ী আঁকা নয়</div>
  </Ground>;
};

/* ---------- chapter, title, end ---------- */
const Chapter: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { th, v } = useC(); const { width: W, height: H } = useVideoConfig(); const k = r(f, 0, 30, IO), o = r(f, 10, 34);
  if (v) return <Full s={{ ...s, k: "full", cap: undefined }} f={f} />;
  const alt = (s.n || 0) % 3; // three layouts so chapters never repeat the same card back to back
  const txt = (col: string) => <><div style={{ ...serif(alt === 2 ? 130 : 230), lineHeight: 1, color: alt === 2 ? col : th.acc, opacity: o }}>{bnd(s.n)}</div><div style={{ ...serif(82), color: col, marginTop: 22, opacity: o, transform: `translateY(${(1 - o) * 24}px)` }}>{s.t}</div>{s.sub ? <div style={{ ...sans(34, 500), color: col, opacity: 0.75 * o, marginTop: 14 }}>{s.sub}</div> : null}</>;
  if (alt === 1) return <Ground f={f}><div style={{ position: "absolute", right: 0, top: 0, width: "58%", height: "100%", clipPath: `inset(0 0 0 ${(1 - k) * 100}%)` }}><Media m={s.m} f={f} len={s.len} pos={s.pos} /><Credit m={s.m} /></div><div style={{ position: "absolute", left: 110, top: 0, width: 640, height: H, display: "flex", flexDirection: "column", justifyContent: "center" }}>{txt(th.ink)}</div></Ground>;
  if (alt === 2) return <AbsoluteFill style={{ background: "#000" }}><Media m={s.m} f={f} len={s.len} pos={s.pos} mv="out" /><AbsoluteFill style={{ background: "linear-gradient(90deg,rgba(8,8,7,.82),rgba(8,8,7,.1) 72%)" }} /><div style={{ position: "absolute", left: 120, top: 0, width: 900, height: H, display: "flex", flexDirection: "column", justifyContent: "center", borderLeft: `10px solid ${th.acc}`, paddingLeft: 50 }}>{txt("#FBF6EA")}</div><Credit m={s.m} /></AbsoluteFill>;
  return <Ground f={f}><Print m={s.m} x={W * 0.67} y={H * 0.48} w={980} h={680} rot={1.8} f={f} d={0} len={s.len} pos={s.pos} /><div style={{ position: "absolute", left: 110, top: 0, width: 620, height: H, display: "flex", flexDirection: "column", justifyContent: "center" }}>{txt(th.ink)}</div></Ground>;
};
const Title: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { th, v } = useC(); const o = r(f, 10, 40);
  return <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}><Media m={s.m} f={f} len={s.len} pos={s.pos} mv={s.mv || "out"} start={s.start} /><AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(8,8,7,.42), rgba(8,8,7,.8))" }} />
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", textAlign: "center", padding: "0 100px" }}><div style={{ ...sans(38, 600), color: th.dark ? th.acc : "#FFB09C", opacity: o, letterSpacing: 1 }}>{s.series}</div><div style={{ ...serif(v ? 104 : 148), color: "#FBF6EA", opacity: o, transform: `scale(${lerp(0.97, 1.02, f / s.len)})` }}>{s.t}</div><div style={{ width: 420 * r(f, 20, 60), height: 5, background: th.acc, marginTop: 30 }} /></AbsoluteFill><Credit m={s.m} /></AbsoluteFill>;
};
const End: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { th, v } = useC(); const { width: W } = useVideoConfig();
  return <Ground f={f}><div style={{ position: "absolute", left: v ? 0 : 120, right: v ? 0 : undefined, top: v ? 520 : 300, width: v ? undefined : 760, textAlign: v ? "center" : "left", opacity: r(f, 0, 22) }}>
    <Img src={staticFile("rmlong/logo.svg")} style={{ width: 190, height: 190 }} /><div style={{ ...serif(v ? 64 : 66), color: th.ink, marginTop: 18, padding: v ? "0 80px" : 0 }}>{s.t}</div><div style={{ ...sans(36, 600), color: th.mut, marginTop: 10 }}>{s.sub}</div></div>
    {v ? null : <div style={{ position: "absolute", left: W - 860, top: 300, width: 740, height: 416, border: `4px dashed ${th.line}`, borderRadius: 12, display: "grid", placeItems: "center", ...sans(36, 600), color: th.mut, opacity: r(f, 14, 34) }}>{HEAD === "RMAnek" ? "পরের ভিডিও" : "পরের গল্প"}</div>}
  </Ground>;
};

/* ---------- work theme: conversation, steps, comparison, real web page ---------- */
const CARD: React.CSSProperties = { background: "#fff", borderRadius: 34, boxShadow: "0 2px 4px rgba(20,16,8,.06), 0 34px 80px rgba(20,16,8,.14)" };
const Chat: React.FC<{ s: Shot; f: number }> = ({ s, f }) => { // items: [who, text]; who = me | ai. The first bubble types itself, the others follow
  const { v, th } = useC(); const it = s.items as [string, string][]; const tot = it.reduce((a, x) => a + x[1].length + 14, 0); const span = s.len * 0.8; let at = 6; const fs = s.size || (v ? 48 : 54);
  return <Ground f={f}><AbsoluteFill style={{ alignItems: "center", justifyContent: "center", paddingTop: v ? 200 : 40, paddingBottom: v ? 720 : 0, boxSizing: "border-box", transform: `scale(${1 + 0.02 * (f / s.len)})` }}>
    <div style={{ ...CARD, width: v ? 948 : 1560, padding: v ? "30px 34px 40px" : "36px 48px 50px", boxSizing: "border-box" }}>
      <div style={{ display: "flex", alignItems: "center", gap: 16, ...sans(v ? 30 : 30, 600), color: th.mut, paddingBottom: 20, borderBottom: `2px solid ${th.line}`, marginBottom: 26 }}><span style={{ width: 18, height: 18, borderRadius: 9, background: s.bad ? "#D7263D" : th.acc }} />{s.t}</div>
      {it.map(([who, t], i) => { const d = at, n = Math.max(10, ((t.length + 14) / tot) * span); at += n; const me = who === "me"; const k = r(f, d, d + 12); const c = Math.ceil(t.length * interpolate(f, [d + 3, d + n * 0.72], [0, 1], cl)); 
        return <div key={i} style={{ display: "flex", justifyContent: me ? "flex-end" : "flex-start", marginTop: i ? 22 : 0, opacity: k, transform: `translateY(${(1 - k) * 18}px)` }}>
          <div style={{ maxWidth: "88%", background: me ? th.acc : s.bad ? "#FBE9E7" : "#F1EEE8", color: me ? "#fff" : th.ink, borderRadius: me ? "30px 30px 8px 30px" : "30px 30px 30px 8px", padding: "20px 32px 24px", ...sans(fs, 600), lineHeight: 1.42, whiteSpace: "pre-wrap" }}><span>{t.slice(0, c)}</span><span style={{ opacity: 0 }}>{t.slice(c)}</span></div></div>; })}
    </div></AbsoluteFill></Ground>;
};
const Steps: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { v, th } = useC(); const it = s.items as string[]; const n = it.length, st = (s.len * 0.78) / n; const h = v ? Math.min(190, 640 / n) : Math.min(150, 640 / n);
  return <Ground f={f}><div style={{ position: "absolute", left: v ? 66 : 150, right: v ? 60 : 150, top: v ? 290 : 0, bottom: v ? undefined : 0, display: "flex", flexDirection: v ? "column" : "row", alignItems: v ? "stretch" : "center", gap: v ? 40 : 90 }}>
    {s.t ? <div style={{ width: v ? undefined : 560, flexShrink: 0, opacity: r(f, 0, 18) }}><div style={{ width: 64, height: 7, background: th.acc, marginBottom: 22 }} /><div style={{ ...serif(v ? 80 : 94), color: th.ink, whiteSpace: "pre-line" }}>{s.t}</div></div> : null}
    <div style={{ flex: 1 }}>{it.map((t, i) => { const d = 8 + i * st, k = r(f, d, d + 18), now = f >= d && (i === n - 1 || f < d + st); return <div key={i} style={{ minHeight: h, display: "flex", alignItems: "center", gap: v ? 30 : 38, borderTop: i ? `2px solid ${th.line}` : "none", opacity: k, transform: `translateX(${(1 - k) * 34}px)` }}>
      <span style={{ ...serif(v ? 80 : 88), width: v ? 78 : 92, color: now ? th.acc : th.mut, lineHeight: 1 }}>{bnd(i + 1)}</span><span style={{ ...sans(v ? 56 : 64, 650), color: th.ink, flex: 1 }}>{t}</span></div>; })}</div>
  </div></Ground>;
};
const Bars: React.FC<{ s: Shot; f: number }> = ({ s, f }) => { // items: [label, value, text]; the last one carries the accent
  const { v, th } = useC(); const it = s.items as [string, number, string][]; const mx = Math.max(...it.map((x) => x[1])); const W = v ? 940 : 1620;
  return <Ground f={f}><div style={{ position: "absolute", left: v ? 70 : 150, width: W, top: v ? 330 : 170 }}><div style={{ ...serif(v ? 82 : 80), color: th.ink, marginBottom: v ? 70 : 60, opacity: r(f, 0, 18), whiteSpace: "pre-line" }}>{s.t}</div>
    {it.map(([l, n, t], i) => { const d = 10 + i * Math.min(44, s.len * 0.3), k = r(f, d, d + 40, IO), last = i === it.length - 1; return <div key={i} style={{ marginBottom: it.length > 2 ? 30 : v ? 48 : 46, opacity: r(f, d, d + 12) }}><div style={{ ...sans(v ? 46 : 40, 600), color: th.mut, marginBottom: 14 }}>{l}</div><div style={{ display: "flex", alignItems: "center" }}><div style={{ width: Math.max(16, (n / mx) * W * (v ? 0.6 : 0.66) * k), height: it.length > 2 ? 92 : v ? 132 : 104, borderRadius: 16, background: last ? th.acc : "#C9C2B5" }} /><span style={{ ...serif(v ? 80 : 78), color: last ? th.acc : th.ink, marginLeft: 26, whiteSpace: "nowrap" }}>{t}</span></div></div>; })}
    {s.src ? <div style={{ ...sans(25, 500), color: th.mut, opacity: r(f, 30, 50) }}>সূত্র: {s.src}</div> : null}</div></Ground>;
};
const Vs: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { v, th } = useC(); const B = (q: any, i: number) => { const d = 4 + i * Math.min(60, s.len * 0.4), k = r(f, d, d + 20); return <div key={i} style={{ ...CARD, flex: v ? undefined : 1, boxSizing: "border-box", padding: v ? "30px 40px 38px" : "46px 54px 56px", borderTop: `10px solid ${i ? th.acc : "#B9B2A6"}`, opacity: k, transform: `translateY(${(1 - k) * 40}px)` }}><div style={{ ...sans(v ? 34 : 36, 700), color: i ? th.acc : th.mut }}>{q.h}</div><div style={{ ...sans(v ? 60 : 68, 650), color: i ? th.ink : "#77736C", marginTop: 12, lineHeight: 1.4, whiteSpace: "pre-line" }}>{q.t}</div></div>; };
  return <Ground f={f}><div style={{ position: "absolute", left: v ? 66 : 130, right: v ? 66 : 130, top: v ? 200 : 0, bottom: v ? 720 : 0, display: "flex", flexDirection: v ? "column" : "row", justifyContent: "center", alignItems: v ? "stretch" : "center", gap: v ? 34 : 54 }}>{B(s.a, 0)}{B(s.b, 1)}</div></Ground>;
};
// real page screenshot (img, 1240x1520) as a sheet; hi = [x,y,w,h] fractions of the picture get a marker stroke, the camera moves in on it
const Page: React.FC<{ s: Shot; f: number }> = ({ s, f }) => {
  const { v, th, id } = useC(); const q0 = Math.min(1, s.len / 110); const k = r(f, 12 * q0, 56 * q0, IO), m = r(f, 30 * q0, 64 * q0, IO); const h = s.hi || [0.1, 0.1, 0.8, 0.2]; const w = v ? 960 : 900, ih = (w * 1520) / 1240, vh = v ? 860 : 860; const z = lerp(1, Math.max(1, Math.min(s.z || 1.1, ((1 - h[0]) / h[2]) * 0.96)), k); const cy = (h[1] + h[3] / 2) * ih, cx = h[0] * w; const top = Math.max(0, Math.min(ih - vh, cy - vh / 2)) * k;
  return <Ground f={f}><div style={{ position: "absolute", left: v ? 60 : 900, top: v ? 330 : 110, width: w, height: vh, overflow: "hidden", borderRadius: 26, background: "#fff", boxShadow: "0 34px 80px rgba(20,16,8,.2)", opacity: r(f, 0, 12), transform: `translateY(${(1 - r(f, 0, 22)) * 50}px)` }}>
      <div style={{ position: "absolute", left: 0, top: -top, width: w, height: ih, transformOrigin: `${cx}px ${cy}px`, transform: `scale(${z})` }}><Img src={staticFile(`rmlong/${id}/${s.m}`)} style={{ width: w, height: ih }} /><div style={{ position: "absolute", left: h[0] * w - 6, top: h[1] * ih - 4, width: (h[2] * w + 12) * m, height: h[3] * ih + 8, background: "rgba(255,196,0,.42)", mixBlendMode: "multiply", borderRadius: 6 }} /></div></div>
    <div style={{ position: "absolute", left: v ? 60 : 120, top: v ? 200 : 0, height: v ? undefined : 1080, width: v ? 960 : 700, display: "flex", flexDirection: "column", justifyContent: "center", opacity: r(f, 6, 26) }}>{v ? null : <div style={{ width: 64, height: 7, background: th.acc, marginBottom: 24 }} />}<div style={{ ...serif(v ? 52 : 76), color: th.ink, whiteSpace: v ? "normal" : "pre-line" }}>{s.t}</div>{v ? null : <div style={{ ...sans(28, 500), color: th.mut, marginTop: 22 }}>{s.src}</div>}</div>
    {v ? <div style={{ position: "absolute", left: 60, top: 1200, ...sans(22, 500), color: th.mut }}>{s.src}</div> : null}</Ground>;
};

const KIND: Record<string, React.FC<{ s: Shot; f: number }>> = { full: Full, prints: Prints, map: MapS, word: Word, num: Num, field: Field, quote: Quote, time: Time, pair: Pair, nest: Nest, chapter: Chapter, title: Title, end: End, chat: Chat, steps: Steps, bars: Bars, vs: Vs, page: Page };
const XF = 9;
const ShotView: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame(); const C = KIND[s.k]; if (!C) throw new Error("unknown shot " + s.k);
  const st: React.CSSProperties = s.tr === "fade" ? { opacity: r(f, 0, XF, Easing.linear) } : s.tr === "wipe" ? { clipPath: `inset(0 ${(1 - r(f, 0, 18, IO)) * 100}% 0 0)` } : {};
  return <AbsoluteFill style={st}><C s={s} f={f} /></AbsoluteFill>;
};
const Grain: React.FC = () => { const f = useCurrentFrame(); return <Img src={staticFile("rmlong/grain.png")} style={{ position: "absolute", left: -(Math.floor(f / 2) * 97 % 200), top: -(Math.floor(f / 2) * 61 % 200), width: 2300, height: 2300, opacity: 0.05, mixBlendMode: "overlay", pointerEvents: "none" }} />; };
const Caps: React.FC<{ caps: Cap[]; light?: boolean }> = ({ caps, light }) => {
  const f = useCurrentFrame(); const { th } = useC(); const i = caps.findIndex((c) => f >= c.a && f < c.b); if (i < 0) return null;
  const g = Math.floor(i / 4) * 4;
  return <div style={{ position: "absolute", left: 60, right: 60, top: 1236, textAlign: "center", ...sans(62, 750, 90), lineHeight: 1.35, color: light ? th.ink : "#fff", WebkitTextStroke: light ? "0px transparent" : "9px rgba(12,10,7,.88)", paintOrder: "stroke fill" as any }}>{caps.slice(g, g + 4).map((c, j) => <span key={j} style={{ color: g + j === i ? (light ? "#E2450C" : th.dark ? th.acc : "#FFD23F") : light ? th.ink : "#fff" }}>{c.w} </span>)}</div>;
};

export const StoryFilm: React.FC<{ film: Film }> = ({ film }) => {
  HEAD = film.theme === "work" ? "RMAnek" : "RMSerif"; useFonts(); const v = !!film.vertical; const f = useCurrentFrame(); const total = filmLen(film); let at = 0;
  const shots: { s: Shot; a: number }[] = [], vo: { src: string; a: number; n: number }[] = [], caps: Cap[] = [];
  film.paras.forEach((p) => { p.shots.forEach((s) => shots.push({ s, a: at + s.from })); if (p.src) vo.push({ src: p.src, a: at, n: p.frames }); (p.caps || []).forEach((c) => caps.push({ ...c, a: c.a + at, b: c.b + at })); at += p.frames; });
  const mus = film.music || [];
  const nowS = shots.filter(({ a }) => f >= a).pop(); const light = film.theme === "work" && !!nowS && !["full", "prints", "end", "title"].includes(nowS.s.k);
  const card = shots.some(({ s, a }) => ["title", "end"].includes(s.k) && f >= a && f < a + s.len);
  return <Ctx.Provider value={{ th: TH[film.theme as keyof typeof TH], v, id: film.id.replace(/-r\d+$/, ""), credits: film.credits }}>
    <AbsoluteFill style={{ background: "#000" }}>
      {shots.map(({ s, a }, i) => <Sequence key={i} from={a} durationInFrames={s.len + (i < shots.length - 1 ? 18 : 0)} layout="none"><ShotView s={s} /></Sequence>)}
      <Grain />
      {v && film.hook ? <Sequence from={0} durationInFrames={78} layout="none"><HookLine t={film.hook} /></Sequence> : null}
      {v ? <Caps caps={caps} light={light} /> : null}
      {card ? null : <div style={{ position: "absolute", left: v ? 40 : 44, top: v ? 86 : 30, display: "flex", alignItems: "center", gap: 14 }}><Img src={staticFile("rmlong/logo.svg")} style={{ width: v ? 66 : 54, height: v ? 66 : 54 }} />{v ? <span style={{ ...sans(29, 700), color: light ? "#15171C" : "#fff", textShadow: light ? "none" : "0 1px 10px rgba(0,0,0,.85)" }}>Kashim Uddin Masum</span> : null}</div>}
      {v ? <div style={{ position: "absolute", left: 0, top: 0, height: 9, width: `${(f / total) * 100}%`, background: TH[film.theme as keyof typeof TH].acc }} /> : null}
      {vo.map((x, i) => <Sequence key={"v" + i} from={x.a} durationInFrames={x.n} layout="none"><Audio src={staticFile(x.src)} /></Sequence>)}
      {mus.map((m, i) => { const end = mus[i + 1]?.from ?? total, n = end - m.from + (i < mus.length - 1 ? 45 : 0); return <Sequence key={"m" + i} from={m.from} durationInFrames={n} layout="none"><Audio loop src={staticFile(`rmlong/music/${m.file}`)} volume={(q) => (m.vol ?? 0.1) * interpolate(q, [0, 45, Math.max(46, n - 60), Math.max(47, n)], [0, 1, 1, 0], cl)} /></Sequence>; })}
      {shots.filter(({ s }) => ["chapter", "title"].includes(s.k)).map(({ a }, i) => <Sequence key={"b" + i} from={a} durationInFrames={90} layout="none"><Audio src={staticFile("rmlong/fx/boom.mp3")} volume={0.16} /></Sequence>)}
      {shots.filter(({ s }) => ["prints", "map", "page", "bars", "vs"].includes(s.k)).map(({ a }, i) => <Sequence key={"w" + i} from={Math.max(0, a - 4)} durationInFrames={40} layout="none"><Audio src={staticFile("rmlong/fx/whoosh.mp3")} volume={0.09} /></Sequence>)}
    </AbsoluteFill>
  </Ctx.Provider>;
};
const HookLine: React.FC<{ t: string }> = ({ t }) => { const f = useCurrentFrame(); const { th } = useC(); const k = r(f, 0, 12), o = 1 - r(f, 68, 78);
  return <div style={{ position: "absolute", left: 56, right: 56, top: 250, opacity: o }}>{t.split("\n").map((l, i) => <div key={i} style={{ display: "table", background: i % 2 ? th.acc : "#FBF6EA", color: i % 2 ? th.on : "#1D1A16", padding: "8px 26px 18px", marginBottom: 8, ...serif(76), lineHeight: 1.25, clipPath: `inset(0 ${(1 - k) * 100}% 0 0)` }}>{l}</div>)}</div>; };

/* ---------- thumbnail: one real shot + few huge words (still, 1920x1080, rendered at 2/3) ---------- */
export type StoryThumbProps = { pack: string; theme: "atlas" | "case" | "work"; shot: any; lines: string[]; hl?: string; size?: number; tag?: string; frame?: number; ring?: any; side?: "l" | "r" };
export const StoryThumb: React.FC<StoryThumbProps> = ({ pack, theme, shot, lines, hl, size = 210, tag, frame = 150, ring, side = "l" }) => {
  HEAD = theme === "work" ? "RMAnek" : "RMSerif"; useFonts(); const th = TH[theme]; const C = KIND[shot.k]; const L = side === "l";
  return <Ctx.Provider value={{ th, v: false, id: pack, credits: {} }}><AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
    <C s={{ from: 0, len: 260, i: 0, ...shot }} f={frame} />
    <AbsoluteFill style={{ background: `linear-gradient(${L ? 90 : 270}deg, rgba(9,10,9,.94) 0%, rgba(9,10,9,.8) 34%, rgba(9,10,9,0) 66%)` }} />
    {ring ? <Ann a={{ d: 0, ...ring }} f={200} /> : null}
    <div style={{ position: "absolute", [L ? "left" : "right"]: 80, top: 0, bottom: 0, display: "flex", flexDirection: "column", justifyContent: "center", alignItems: "flex-start" }}>
      {lines.map((l, i) => <div key={i} style={{ ...sans(size, 800, 84), lineHeight: 1.16, whiteSpace: "nowrap", color: hl && l.trim().split(" ").some((w) => w === hl) || (hl && hl.includes(" ") && l.includes(hl)) ? (th.dark ? th.acc : "#FF6A4A") : "#FFFDF6", textShadow: "0 8px 40px rgba(0,0,0,.7)" }}>{l}</div>)}
      {tag ? <div style={{ marginTop: 34, background: th.acc, color: th.on, padding: "8px 34px 16px", ...sans(66, 700) }}>{tag}</div> : null}
    </div>
    <Img src={staticFile("rmlong/logo.svg")} style={{ position: "absolute", [L ? "right" : "left"]: 44, top: 44, width: 120, height: 120 }} />
  </AbsoluteFill></Ctx.Provider>;
};
