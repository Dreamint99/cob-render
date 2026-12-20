// Real Masum (Kashim Uddin Masum) — vertical reel engine, 1080x1920.
// Style (owner 2026-12-20): minimal, editorial, pro. Near-black ground, warm white type, ONE orange accent,
// hairline diagrams, mask reveals and eased slides (no bounce, no stickers, no avatar).
// Type: Anek Bangla (variable wght/wdth) for Bangla, Inter for Latin + figures, JetBrains Mono for code.
// Spec + VO lengths: public/masumtech/<id>/props.json (scripts/masumtech_make.py). Never call hooks inside conditional JSX.
import React from "react";
import { AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig, Easing, delayRender, continueRender, Loop } from "remotion";

export type Scene = { kind: string; label: string; icon: string; title: string; vo: string; n?: number; big?: string; kick?: string; chips?: string[]; stat?: string[]; steps?: string[][]; src: string; frames: number };
export type Spec = { id: string; title: string; topic?: string; handle?: string; name?: string; scenes: Scene[] };
export const reelTotal = (s: Spec) => s.scenes.reduce((a, x) => a + x.frames, 0);

const BG = "#0B0B0C", INK = "#F2EFE9", MUT = "#8A8782", DIM = "#2A2928", ACC = "#FF5A1F";
const BN = "Anek", EN = "InterV", MONO = "JBMono";
const useFonts = (id: string) => {
  const [h] = React.useState(() => delayRender("fonts"));
  React.useEffect(() => {
    Promise.all([[BN, "AnekBangla.ttf", "100 800"], [EN, "Inter.ttf", "100 900"], [MONO, "JetBrainsMono-Regular.ttf", "400"]].map(([n, f, w]) => {
      const ff = new FontFace(n, `url(${staticFile(`masumtech/${id}/fonts/${f}`)})`, { weight: w });
      return ff.load().then(() => document.fonts.add(ff)).catch(() => {});
    })).then(() => continueRender(h));
  }, [h, id]);
};
const bn = (s: number | string) => String(s).replace(/\d/g, (d) => "০১২৩৪৫৬৭৮৯"[+d]);
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const E = Easing.bezier(0.16, 1, 0.3, 1); // expo-out: fast in, long settle
const t = (f: number, a: number, b: number, from = 0, to = 1) => interpolate(f, [a, b], [from, to], { ...cl, easing: E });
const keyOf = (s: Scene) => (s.kind === "cta" ? "cta" : s.icon);
const bnType = (w = 600, wd = 100): React.CSSProperties => ({ fontFamily: BN, fontWeight: w, fontVariationSettings: `"wdth" ${wd}` });
const enType = (w = 600): React.CSSProperties => ({ fontFamily: EN, fontWeight: w, fontFeatureSettings: '"tnum","ss01"' });

// line-by-line mask reveal (text slides up from behind a hairline mask)
const Reveal: React.FC<{ d?: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ d = 0, children, style }) => {
  const f = useCurrentFrame(); const p = t(f, d, d + 18);
  return <div style={{ overflow: "hidden", ...style }}><div style={{ transform: `translateY(${(1 - p) * 105}%)`, opacity: 0.2 + 0.8 * p }}>{children}</div></div>;
};
const Fade: React.FC<{ d?: number; y?: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ d = 0, y = 30, children, style }) => {
  const f = useCurrentFrame(); const p = t(f, d, d + 20);
  return <div style={{ opacity: p, transform: `translateY(${(1 - p) * y}px)`, ...style }}>{children}</div>;
};
const Count: React.FC<{ to: number; a: number; b: number; from?: number; dec?: number; bangla?: boolean }> = ({ to, a, b, from = 0, dec = 0, bangla = true }) => {
  const f = useCurrentFrame(); const v = t(f, a, b, from, to).toFixed(dec);
  return <>{bangla ? bn(v) : v}</>;
};
const Rule: React.FC<{ d?: number; top: number; left?: number; right?: number; color?: string }> = ({ d = 0, top, left = 72, right = 72, color = DIM }) => {
  const f = useCurrentFrame();
  return <div style={{ position: "absolute", top, left, right, height: 2, background: color, transform: `scaleX(${t(f, d, d + 24)})`, transformOrigin: "left" }} />;
};

/* ---------- header ---------- */
const Header: React.FC<{ spec: Spec; cur: number; prog: number[] }> = ({ spec, cur, prog }) => {
  const f = useCurrentFrame();
  return <>
    <div style={{ position: "absolute", left: 72, right: 72, top: 56, display: "flex", gap: 8 }}>
      {prog.map((p, i) => <div key={i} style={{ flex: 1, height: 4, borderRadius: 2, background: DIM, overflow: "hidden" }}>
        <div style={{ height: "100%", width: `${(i < cur ? 1 : i === cur ? p : 0) * 100}%`, background: INK }} /></div>)}
    </div>
    <div style={{ position: "absolute", left: 72, right: 72, top: 88, display: "flex", alignItems: "center", gap: 20, opacity: t(f, 0, 16) }}>
      <Img src={staticFile(`masumtech/${spec.id}/logo.svg`)} style={{ width: 66, height: 66 }} />
      <div style={{ ...enType(700), fontSize: 34, letterSpacing: 4, color: INK, flex: 1 }}>{spec.name || "KASHIM UDDIN MASUM"}</div>
      <div style={{ ...enType(500), fontSize: 30, color: MUT }}>{spec.handle || "@realmasum"}</div>
    </div>
    <Rule top={170} color="#3a3835" />
    <div style={{ position: "absolute", left: 72, right: 72, top: 196, display: "flex", gap: 22, alignItems: "flex-start" }}>
      <div style={{ width: 10, height: 10, borderRadius: 5, background: ACC, marginTop: 18, opacity: t(f, 8, 20) }} />
      <div>
        <Reveal d={6}><div style={{ ...bnType(500), fontSize: 30, color: MUT, lineHeight: 1.3 }}>আজকে আমরা আলোচনা করবো</div></Reveal>
        <Reveal d={10}><div style={{ ...bnType(600, 96), fontSize: 42, color: INK, lineHeight: 1.25 }}>{spec.topic || spec.title}</div></Reveal>
      </div>
    </div>
  </>;
};

/* ---------- captions: lower third, clean, active word in accent ---------- */
const Captions: React.FC<{ text: string; frames: number }> = ({ text, frames }) => {
  const f = useCurrentFrame();
  const w = text.split(/\s+/); const speak = Math.max(1, frames - 14);
  const wt = w.map((x) => x.length + 2); const tot = wt.reduce((a, b) => a + b, 0);
  let acc = 0; const at = wt.map((x) => { const s = acc; acc += x; return (s / tot) * speak; });
  let n = at.findIndex((_, i) => f < (at[i + 1] ?? Infinity)); if (n < 0) n = w.length - 1;
  const per = 5; const c0 = Math.floor(n / per) * per;
  const p = t(f, at[c0], at[c0] + 8);
  return <div style={{ position: "absolute", left: 72, right: 72, top: 1500, textAlign: "center", ...bnType(600, 100), fontSize: 64, lineHeight: 1.3,
    opacity: p, transform: `translateY(${(1 - p) * 14}px)` }}>
    {w.slice(c0, c0 + per).map((x, j) => { const i = c0 + j;
      return <span key={i} style={{ color: i === n ? ACC : i < n ? INK : "#5b5955", marginRight: "0.26em" }}>{x}</span>; })}
  </div>;
};

/* ---------- scene title: index + headline ---------- */
const Title: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame();
  const words = s.title.split(" ");
  // split headline into ~2 balanced lines for the mask reveal
  const half = Math.ceil(words.length / 2); const lines = s.title.length > 18 ? [words.slice(0, half).join(" "), words.slice(half).join(" ")] : [s.title];
  return <>
    <div style={{ position: "absolute", left: 72, right: 72, top: 372, display: "flex", alignItems: "center", gap: 18, opacity: t(f, 4, 18) }}>
      <div style={{ ...enType(600), fontSize: 28, color: ACC }}>{s.n ? `0${s.n}` : "—"}</div>
      <div style={{ height: 2, width: t(f, 6, 30) * 80, background: ACC }} />
      <div style={{ ...bnType(500), fontSize: 30, color: MUT }}>{s.n ? `স্কিল নম্বর ${bn(s.n)}` : s.kick}</div>
    </div>
    <div style={{ position: "absolute", left: 72, right: 72, top: 430 }}>
      {lines.map((l, i) => <Reveal key={i} d={8 + i * 5}><div style={{ ...bnType(650, 92), fontSize: s.title.length > 30 ? 78 : 92, lineHeight: 1.12, color: INK, letterSpacing: -1 }}>{l}</div></Reveal>)}
    </div>
  </>;
};

/* ---------- hairline diagrams, one per scene (stage y≈700..1380) ---------- */
const Y0 = 720;
const Box: React.FC<{ x: number; y: number; w: number; h: number; d?: number; r?: number; fill?: string; stroke?: string }> = ({ x, y, w, h, d = 0, r = 18, fill = "transparent", stroke = "#4a4845" }) => {
  const f = useCurrentFrame(); const p = t(f, d, d + 22);
  return <div style={{ position: "absolute", left: x, top: y + (1 - p) * 40, width: w, height: h, borderRadius: r, border: `2px solid ${stroke}`, background: fill, opacity: p }} />;
};

const HookArt: React.FC = () => {
  const f = useCurrentFrame();
  const yr = Math.round(interpolate(f, [6, 40], [2024, 2027], { ...cl, easing: Easing.out(Easing.cubic) }));
  return <>
    <div style={{ position: "absolute", left: 60, top: Y0 + 20, ...bnType(700, 80), fontSize: 340, lineHeight: 1, color: INK, letterSpacing: -10, opacity: t(f, 0, 12) }}>{bn(yr)}<span style={{ color: ACC }}>.</span></div>
    <Rule d={30} top={Y0 + 390} />
    <div style={{ position: "absolute", left: 72, right: 72, top: Y0 + 420, display: "flex", gap: 18 }}>
      {[5, 4, 3, 2, 1].map((k, i) => { const p = t(f, 36 + i * 5, 56 + i * 5);
        return <div key={k} style={{ flex: 1, height: 150, borderRadius: 16, border: `2px solid ${p > 0.95 && i === 4 ? ACC : "#4a4845"}`, display: "grid", placeItems: "center",
          ...enType(300), fontSize: 64, color: i === 4 ? ACC : MUT, opacity: p, transform: `translateY(${(1 - p) * 40}px)` }}>{bn(k)}</div>; })}
    </div>
  </>;
};

const WhyArt: React.FC = () => {
  const f = useCurrentFrame();
  const a = t(f, 20, 60), b = t(f, 34, 84);
  const H = 420;
  return <>
    <div style={{ position: "absolute", left: 72, top: Y0, ...enType(200), fontSize: 230, lineHeight: 1, color: INK, letterSpacing: -8 }}>
      +<Count to={62} a={40} b={90} bangla={false} /><span style={{ color: ACC }}>%</span></div>
    <Fade d={50}><div style={{ position: "absolute", left: 80, top: Y0 + 250, ...bnType(500), fontSize: 32, color: MUT, maxWidth: 440, lineHeight: 1.35 }}>AI স্কিল চাওয়া চাকরিতে বেশি বেতন অফার · PwC ২০২৬</div></Fade>
    <div style={{ position: "absolute", right: 72, top: Y0 + 40, width: 360, height: H, display: "flex", alignItems: "flex-end", gap: 40, borderBottom: `2px solid #4a4845` }}>
      <div style={{ flex: 1, height: H * 0.58 * a, border: `2px solid #4a4845`, borderBottom: "none", borderRadius: "10px 10px 0 0" }} />
      <div style={{ flex: 1, height: H * 0.94 * b, background: ACC, borderRadius: "10px 10px 0 0" }} />
    </div>
    <div style={{ position: "absolute", right: 72, top: Y0 + H + 56, width: 360, display: "flex", gap: 40, ...bnType(500), fontSize: 26, color: MUT, textAlign: "center", opacity: t(f, 40, 60) }}>
      <div style={{ flex: 1 }}>সাধারণ</div><div style={{ flex: 1, color: INK }}>AI স্কিল</div></div>
  </>;
};

const VideoArt: React.FC = () => {
  const f = useCurrentFrame();
  const head = t(f, 30, 220);
  const clips = [[0, 0.24], [0.26, 0.44], [0.46, 0.7], [0.72, 0.86], [0.88, 1]];
  return <>
    <Box x={72} y={Y0} w={300} h={560} r={44} d={4} />
    <div style={{ position: "absolute", left: 96, top: Y0 + 24, width: 252, height: 512, borderRadius: 28, overflow: "hidden", opacity: t(f, 10, 30) }}>
      {[0, 1, 2].map((k) => <div key={k} style={{ position: "absolute", left: 0, right: 0, height: 512, top: k * 512 - ((f * 3) % 512), background: ["#1b1a19", "#232120", "#1b1a19"][k] }}>
        <div style={{ position: "absolute", left: 20, bottom: 60, width: 150, height: 10, borderRadius: 5, background: "#4a4845" }} />
        <div style={{ position: "absolute", left: 20, bottom: 36, width: 100, height: 10, borderRadius: 5, background: "#3a3835" }} />
        <div style={{ position: "absolute", right: 22, bottom: 130, width: 16, height: 16, borderRadius: 8, background: k === 1 ? ACC : "#4a4845" }} />
      </div>)}
    </div>
    <div style={{ position: "absolute", left: 420, right: 72, top: Y0 + 90 }}>
      <Fade d={16}><div style={{ ...bnType(500), fontSize: 28, color: MUT, marginBottom: 18 }}>টাইমলাইন</div></Fade>
      {[0, 1, 2].map((row) => <div key={row} style={{ position: "relative", height: 54, marginBottom: 14 }}>
        {clips.map(([a, b], i) => { const p = t(f, 24 + i * 7 + row * 12, 44 + i * 7 + row * 12);
          return <div key={i} style={{ position: "absolute", top: 0, bottom: 0, left: `${a * 100}%`, width: `${(b - a) * 100}%`, borderRadius: 8,
            background: row === 0 ? (i === 2 ? ACC : "#3a3835") : "transparent", border: row ? "2px solid #3a3835" : "none", transform: `scaleX(${p})`, transformOrigin: "left" }} />; })}
      </div>)}
      <div style={{ position: "absolute", top: 52, height: 196, left: `${head * 100}%`, width: 2, background: INK }} />
      <div style={{ position: "absolute", top: 40, left: `calc(${head * 100}% - 7px)`, width: 16, height: 16, borderRadius: 8, background: INK }} />
    </div>
    <div style={{ position: "absolute", left: 420, right: 72, top: Y0 + 380, display: "flex", flexDirection: "column", gap: 10 }}>
      {["CapCut", "Premiere Pro", "Descript"].map((x, i) => <Reveal key={x} d={70 + i * 6}><div style={{ ...enType(500), fontSize: 40, color: i ? MUT : INK }}>{x}</div></Reveal>)}
    </div>
  </>;
};

const DataArt: React.FC = () => {
  const f = useCurrentFrame();
  const vals = [0.42, 0.66, 0.38, 0.92, 0.58, 0.74];
  return <>
    <div style={{ position: "absolute", left: 72, right: 72, top: Y0, height: 300, display: "grid", gridTemplateColumns: "repeat(4,1fr)", borderTop: `2px solid #3a3835` }}>
      {Array.from({ length: 16 }, (_, i) => { const r = Math.floor(i / 4); const on = t(f, 14 + i * 3, 24 + i * 3);
        return <div key={i} style={{ borderBottom: "2px solid #2a2928", display: "flex", alignItems: "center", paddingLeft: 6, ...(r === 0 ? bnType(500) : enType(400)), fontSize: r === 0 ? 26 : 34, color: r === 0 ? MUT : INK, opacity: on }}>
          {r === 0 ? ["মাস", "সেল", "লাভ", "বৃদ্ধি"][i % 4] : bn(((i * 37) % 80) + 12)}</div>; })}
    </div>
    <div style={{ position: "absolute", left: 72, right: 72, top: Y0 + 340, height: 260, display: "flex", alignItems: "flex-end", gap: 22, borderBottom: "2px solid #4a4845" }}>
      {vals.map((v, i) => <div key={i} style={{ flex: 1, height: `${v * 100 * t(f, 60 + i * 5, 96 + i * 5)}%`, background: i === 3 ? ACC : "#3a3835", borderRadius: "8px 8px 0 0" }} />)}
    </div>
    <div style={{ position: "absolute", left: 72, top: Y0 + 630, display: "flex", alignItems: "baseline", gap: 26, opacity: t(f, 110, 130) }}>
      <div style={{ ...bnType(600), fontSize: 48, color: MUT, position: "relative" }}>১ দিন<div style={{ position: "absolute", left: -4, right: -4, top: "55%", height: 3, background: MUT, transform: `scaleX(${t(f, 125, 140)})`, transformOrigin: "left" }} /></div>
      <div style={{ ...enType(300), fontSize: 48, color: MUT }}>→</div>
      <div style={{ ...bnType(650), fontSize: 64, color: ACC }}>১০ মিনিট</div>
    </div>
  </>;
};

const CODE = ["const site = await ai.build({", "  type: 'landing page',", "  lang: 'bn',", "})", "deploy(site)  // ✓ live"];
const CodeArt: React.FC = () => {
  const f = useCurrentFrame();
  let left = Math.floor(Math.max(0, f - 12) * 1.4);
  return <>
    <Box x={72} y={Y0} w={936} h={370} r={20} d={2} />
    <div style={{ position: "absolute", left: 104, top: Y0 + 30, display: "flex", gap: 10, opacity: t(f, 8, 20) }}>{[0, 1, 2].map((k) => <div key={k} style={{ width: 14, height: 14, borderRadius: 7, background: "#3a3835" }} />)}</div>
    <div style={{ position: "absolute", left: 104, top: Y0 + 74 }}>
      {CODE.map((l, i) => { const s = l.slice(0, Math.max(0, left)); const typing = left > 0 && left <= l.length; left -= l.length;
        return <div key={i} style={{ fontFamily: MONO, fontSize: 34, lineHeight: 1.55, color: i === 4 ? ACC : i % 2 ? MUT : INK, whiteSpace: "pre" }}>{s}{typing && Math.floor(f / 8) % 2 ? <span style={{ color: ACC }}>▍</span> : ""}</div>; })}
    </div>
    <div style={{ position: "absolute", left: 72, top: Y0 + 420, display: "flex", alignItems: "flex-end", gap: 30 }}>
      <div style={{ ...enType(200), fontSize: 200, lineHeight: 0.9, color: INK, letterSpacing: -6, opacity: t(f, 160, 175) }}><Count to={178} a={160} b={210} bangla={false} /><span style={{ color: ACC }}>%</span></div>
      <Fade d={180}><div style={{ ...bnType(500), fontSize: 30, color: MUT, lineHeight: 1.35, paddingBottom: 18 }}>বছরে বৃদ্ধি<br />AI ইন্টিগ্রেশন · Upwork</div></Fade>
    </div>
  </>;
};

const MegaArt: React.FC = () => {
  const f = useCurrentFrame();
  const pts = [[0, 300], [140, 262], [260, 278], [400, 190], [540, 168], [700, 70], [936, 10]];
  const d = pts.map((p, i) => (i ? "L" : "M") + p[0] + " " + p[1]).join(" ");
  const p = t(f, 30, 140);
  const last = pts[pts.length - 1];
  return <>
    <div style={{ position: "absolute", left: 72, top: Y0, ...enType(200), fontSize: 200, lineHeight: 1, color: INK, letterSpacing: -6 }}>
      <Count to={12.4} a={20} b={200} dec={1} bangla={false} />K</div>
    <Fade d={30}><div style={{ position: "absolute", left: 80, top: Y0 + 210, ...bnType(500), fontSize: 30, color: MUT }}>ফলোয়ার, একটা পরিষ্কার ব্র্যান্ড থেকে</div></Fade>
    <svg width="936" height="320" style={{ position: "absolute", left: 72, top: Y0 + 300, overflow: "visible" }}>
      {[0, 1, 2, 3].map((k) => <line key={k} x1="0" x2="936" y1={k * 100 + 10} y2={k * 100 + 10} stroke="#2a2928" strokeWidth="2" />)}
      <path d={d} fill="none" stroke={ACC} strokeWidth="5" strokeLinejoin="round" strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - p} />
      <circle cx={last[0]} cy={last[1]} r={12} fill={ACC} opacity={p > 0.98 ? 1 : 0} />
    </svg>
    <div style={{ position: "absolute", left: 72, right: 72, top: Y0 + 660, display: "flex", gap: 40, ...bnType(500), fontSize: 34, color: MUT }}>
      {["SEO", "কপিরাইটিং", "পার্সোনাল ব্র্যান্ড"].map((x, i) => <Fade key={x} d={90 + i * 8}><span style={{ color: i === 2 ? INK : MUT }}>{x}</span></Fade>)}
    </div>
  </>;
};

const NODES = [[200, 120, "ট্রিগার"], [540, 330, "AI"], [200, 560, "ইমেইল"], [880, 120, "ক্লায়েন্ট"], [880, 560, "রিপোর্ট"]] as const;
const EDGES = [[0, 1], [1, 2], [1, 3], [1, 4]];
const AgentArt: React.FC = () => {
  const f = useCurrentFrame();
  return <>
    <svg width="1080" height="700" style={{ position: "absolute", left: 0, top: Y0 - 20 }}>
      {EDGES.map(([a, b], i) => { const p = t(f, 20 + i * 8, 46 + i * 8); const [x1, y1] = NODES[a], [x2, y2] = NODES[b];
        return <line key={i} x1={x1} y1={y1} x2={x1 + (x2 - x1) * p} y2={y1 + (y2 - y1) * p} stroke="#4a4845" strokeWidth="2" />; })}
      {EDGES.map(([a, b], i) => { if (f < 70 + i * 10) return null; const q = ((f - 70 - i * 10) / 40) % 1; const [x1, y1] = NODES[a], [x2, y2] = NODES[b];
        return <circle key={"p" + i} cx={x1 + (x2 - x1) * q} cy={y1 + (y2 - y1) * q} r="8" fill={ACC} />; })}
      {NODES.map(([x, y], i) => { const p = t(f, 8 + i * 6, 30 + i * 6); return <circle key={"n" + i} cx={x} cy={y} r={(i === 1 ? 92 : 14) * p} fill={i === 1 ? ACC : BG} stroke={i === 1 ? ACC : INK} strokeWidth="3" />; })}
    </svg>
    {NODES.map(([x, y, l], i) => { const done = i > 1 && f > 120 + i * 10;
      return <div key={i} style={{ position: "absolute", left: x - 160, width: 320, top: Y0 - 20 + y + (i === 1 ? -36 : 30), textAlign: "center", opacity: t(f, 20 + i * 6, 40 + i * 6),
        ...(i === 1 ? enType(700) : bnType(500)), fontSize: i === 1 ? 64 : 36, color: i === 1 ? BG : INK }}>{l}{done ? <span style={{ color: ACC, ...enType(600) }}>  ✓</span> : null}</div>; })}
    <div style={{ position: "absolute", left: 72, right: 72, top: Y0 + 640, display: "flex", justifyContent: "center", gap: 44, ...enType(500), fontSize: 36, color: MUT }}>
      {["n8n", "Make", "Zapier"].map((x, i) => <Fade key={x} d={80 + i * 6}>{x}</Fade>)}
    </div>
  </>;
};

const PlanArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame();
  const p = t(f, 10, 130); const R = 170, C = 2 * Math.PI * R;
  return <>
    <svg width="400" height="400" style={{ position: "absolute", left: 60, top: Y0 }}>
      <circle cx="200" cy="200" r={R} fill="none" stroke="#2a2928" strokeWidth="6" />
      <circle cx="200" cy="200" r={R} fill="none" stroke={ACC} strokeWidth="6" strokeLinecap="round" strokeDasharray={C} strokeDashoffset={C * (1 - p)} transform="rotate(-90 200 200)" />
    </svg>
    <div style={{ position: "absolute", left: 60, top: Y0, width: 400, height: 400, display: "grid", placeItems: "center", textAlign: "center" }}>
      <div><div style={{ ...bnType(650, 85), fontSize: 150, lineHeight: 1, color: INK }}><Count to={90} a={10} b={130} /></div><div style={{ ...bnType(500), fontSize: 34, color: MUT }}>দিন</div></div>
    </div>
    <div style={{ position: "absolute", left: 510, right: 72, top: Y0 + 10 }}>
      {(s.steps || []).map((x, i) => <div key={i} style={{ borderTop: "2px solid #2a2928", padding: "22px 0" }}>
        <Reveal d={30 + i * 18}><div style={{ ...bnType(650), fontSize: 46, color: i === 0 ? ACC : INK, lineHeight: 1.15 }}>{bn(x[0])}</div></Reveal>
        <Reveal d={34 + i * 18}><div style={{ ...bnType(500), fontSize: 30, color: MUT, lineHeight: 1.3 }}>{x[1]}</div></Reveal>
      </div>)}
    </div>
  </>;
};

const CtaArt: React.FC<{ spec: Spec }> = ({ spec }) => {
  const f = useCurrentFrame();
  return <>
    <div style={{ position: "absolute", left: 72, right: 72, top: Y0, display: "flex", justifyContent: "space-between" }}>
      {[5, 4, 3, 2, 1].map((k, i) => { const p = t(f, 20 + i * 8, 44 + i * 8);
        return <div key={k} style={{ ...bnType(600, 80), fontSize: 170, lineHeight: 1, color: i === 4 ? ACC : INK, opacity: p, transform: `translateY(${(1 - p) * 60}px)` }}>{bn(k)}</div>; })}
    </div>
    <Rule d={60} top={Y0 + 220} />
    <Fade d={70}><div style={{ position: "absolute", left: 72, top: Y0 + 260, ...bnType(500), fontSize: 36, color: MUT }}>কমেন্টে শুধু নম্বরটা লিখুন</div></Fade>
    <div style={{ position: "absolute", left: 72, right: 72, top: Y0 + 400, opacity: t(f, 100, 120), transform: `translateY(${(1 - t(f, 100, 120)) * 30}px)` }}>
      <div style={{ ...bnType(500), fontSize: 30, color: MUT, marginBottom: 8 }}>প্রতিদিন নতুন টেক ভিডিও</div>
      <div style={{ display: "flex", alignItems: "center", gap: 30 }}>
        <Img src={staticFile(`masumtech/${spec.id}/logo.svg`)} style={{ width: 150, height: 150 }} />
        <div style={{ ...enType(700), fontSize: 88, color: INK, letterSpacing: -2 }}>{spec.handle || "@realmasum"}</div>
      </div>
    </div>
  </>;
};

const Art: React.FC<{ s: Scene; spec: Spec }> = ({ s, spec }) => {
  const k = keyOf(s);
  if (k === "hook") return <HookArt />;
  if (k === "why") return <WhyArt />;
  if (k === "video") return <VideoArt />;
  if (k === "data") return <DataArt />;
  if (k === "code") return <CodeArt />;
  if (k === "mega") return <MegaArt />;
  if (k === "agent") return <AgentArt />;
  if (k === "plan") return <PlanArt s={s} />;
  return <CtaArt spec={spec} />;
};

/* ---------- scene shell: content slides out left as the next one enters; a hairline accent sweep marks the cut ---------- */
const Shell: React.FC<{ s: Scene; spec: Spec; idx: number }> = ({ s, spec, idx }) => {
  const f = useCurrentFrame();
  const out = t(f, s.frames - 10, s.frames);
  const sweep = idx === 0 ? 0 : t(f, 0, 14);
  return <AbsoluteFill>
    <AbsoluteFill style={{ opacity: 1 - out, transform: `translateX(${-out * 60}px)` }}>
      <Title s={s} />
      <Art s={s} spec={spec} />
      <Captions text={s.vo} frames={s.frames} />
    </AbsoluteFill>
    {idx > 0 ? <div style={{ position: "absolute", left: 0, top: 352, height: 2, width: `${sweep * 100}%`, background: ACC, opacity: 1 - t(f, 14, 30) }} /> : null}
  </AbsoluteFill>;
};

const GRAIN = `url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")`;

export const Reel: React.FC<{ spec: Spec }> = ({ spec }) => {
  useFonts(spec.id);
  const f = useCurrentFrame(); const { durationInFrames } = useVideoConfig();
  const starts: number[] = []; let acc = 0; for (const s of spec.scenes) { starts.push(acc); acc += s.frames; }
  const cur = Math.max(0, starts.findIndex((st, i) => f < st + spec.scenes[i].frames));
  const prog = spec.scenes.map((s, i) => Math.min(1, Math.max(0, (f - starts[i]) / s.frames)));
  const outro = t(f, durationInFrames - 16, durationInFrames - 1);
  return <AbsoluteFill style={{ background: BG, overflow: "hidden" }}>
    <AbsoluteFill style={{ background: "radial-gradient(90% 50% at 50% 0%, #1a1918 0%, transparent 70%)" }} />
    <Loop durationInFrames={82 * 30}><Audio src={staticFile(`masumtech/${spec.id}/music.mp3`)} volume={0.07} /></Loop>
    {spec.scenes.map((s, i) => <Sequence key={i} from={starts[i]} durationInFrames={s.frames}>
      <Shell s={s} spec={spec} idx={i} />
      <Audio src={staticFile(s.src)} />
      {i > 0 ? <Audio src={staticFile(`masumtech/${spec.id}/whoosh.mp3`)} volume={0.18} /> : null}
    </Sequence>)}
    <Header spec={spec} cur={cur} prog={prog} />
    <AbsoluteFill style={{ backgroundImage: GRAIN, opacity: 0.06, mixBlendMode: "screen", pointerEvents: "none" }} />
    <AbsoluteFill style={{ background: BG, opacity: outro }} />
  </AbsoluteFill>;
};
