// Real Masum (Kashim Uddin Masum) — vertical reel engine v3, 1080x1920.
// Owner feedback 2026-12-20: less music, much less text, modern + creative graphics, clean layout.
// Direction: product-keynote look. Each scene = one title + ONE hero object (real-looking UI built in code,
// floating in 3D with slow camera drift) + 3-word captions. Content lives between y 230 and 1330 so the
// Facebook/Instagram reel overlay (bottom ~550px, right rail) never covers it. One orange accent.
// Never call hooks inside conditional JSX: every diagram is its own component.
import React from "react";
import { AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig, Easing, delayRender, continueRender, Loop } from "remotion";

export type Scene = { kind: string; label: string; icon: string; title: string; vo: string; n?: number; big?: string; kick?: string; chips?: string[]; stat?: string[]; steps?: string[][]; src: string; frames: number;
  viz?: string; tag?: string; alerts?: string[][]; nodes?: string[][]; num?: number; suffix?: string; note?: string; myth?: string; fact?: string;
  app?: string; path?: string[]; final?: { kind: string; label?: string; to?: boolean; options?: string[]; from?: number; pick?: number }; items?: (string | string[])[];
  center?: string; ring?: (string | number)[][]; cards?: string[][]; img?: string; credit?: string; pos?: string };
export type Spec = { id: string; title: string; topic?: string; handle?: string; name?: string; scenes: Scene[] };
export const reelTotal = (s: Spec) => s.scenes.reduce((a, x) => a + x.frames, 0);

const BG = "#08080A", INK = "#F4F1EC", MUT = "#8B8883", LINE = "rgba(255,255,255,.09)", PANEL = "#0E0E10", ACC = "#FF5A1F";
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
const E = Easing.bezier(0.16, 1, 0.3, 1);
const t = (f: number, a: number, b: number, from = 0, to = 1) => interpolate(f, [a, b], [from, to], { ...cl, easing: E });
const keyOf = (s: Scene) => (s.kind === "cta" ? "cta" : s.icon);
const bnT = (w = 600, wd = 100): React.CSSProperties => ({ fontFamily: BN, fontWeight: w, fontVariationSettings: `"wdth" ${wd}` });
const enT = (w = 600): React.CSSProperties => ({ fontFamily: EN, fontWeight: w, fontFeatureSettings: '"tnum","ss01","cv11"' });
const abs = (x: number, y: number, extra: React.CSSProperties = {}): React.CSSProperties => ({ position: "absolute", left: x, top: y, ...extra });

/* ---------- icons (24px line set) ---------- */
const IC: Record<string, string> = {
  play: "M8 5.5v13l10.5-6.5z", chart: "M4 20V10M10 20V4M16 20v-7M22 20H2", code: "M8 6l-6 6 6 6M16 6l6 6-6 6",
  mega: "M3 10v4h4l6 4V6L7 10zM17 9a4 4 0 010 6M19.5 6.5a8 8 0 010 11", bolt: "M13 2L4 14h7l-1 8 9-12h-7z",
  mail: "M3 6h18v12H3zM3 7l9 6 9-6", spark: "M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z",
  check: "M5 12.5l4.5 4.5L19 7", send: "M3 11.5L21 3l-8.5 18-2-7.5z", heart: "M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z",
  msg: "M4 5h16v11H9l-5 4z", share: "M14 5l6 6-6 6M20 11H10a6 6 0 00-6 6", user: "M12 12a4 4 0 100-8 4 4 0 000 8zM4 21a8 8 0 0116 0",
  scissors: "M6 9a3 3 0 100-6 3 3 0 000 6zM6 21a3 3 0 100-6 3 3 0 000 6zM8.5 7.5L20 18M8.5 16.5L20 6", cc: "M3 5h18v14H3zM10 10a2.5 2.5 0 100 4M17 10a2.5 2.5 0 100 4",
  film: "M4 4h16v16H4zM8 4v16M16 4v16M4 9h4M4 15h4M16 9h4M16 15h4", cursor: "M5 3l14 7-6 2-2 6z",
  phone: "M7 2h10v20H7zM11 18.5h2", globe: "M12 3a9 9 0 100 18 9 9 0 000-18zM3 12h18M12 3c3.5 3.5 3.5 14.5 0 18M12 3c-3.5 3.5-3.5 14.5 0 18",
  lock: "M6 11h12v10H6zM8.5 11V7.5a3.5 3.5 0 017 0V11", key: "M8 15.5a3.5 3.5 0 110-7 3.5 3.5 0 010 7zM11.5 12H21M18 12v3M21 12v2",
  cloud: "M7 19h10.5a4.5 4.5 0 00.5-9A6.5 6.5 0 005.6 11.5 3.8 3.8 0 007 19z", eye: "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 15a3 3 0 100-6 3 3 0 000 6z",
  eyeoff: "M3 3l18 18M10.6 6.1A9.6 9.6 0 0112 6c6 0 10 6 10 6a17 17 0 01-3 3.6M6.6 6.6C3.9 8.3 2 12 2 12s4 7 10 7a9.7 9.7 0 004.5-1.1",
  pin: "M12 22s7-6.5 7-12a7 7 0 00-14 0c0 5.5 7 12 7 12zM12 12.5a2.5 2.5 0 100-5 2.5 2.5 0 000 5z", wifi: "M2 9a15 15 0 0120 0M5 12.5a10 10 0 0114 0M8.5 16a5 5 0 017 0M12 19.5v.1",
  shield: "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z", x: "M6 6l12 12M18 6L6 18", cart: "M3 4h2.5l2.2 11h10.6l2-8H6.3M9 20h.1M18 20h.1",
  mic: "M12 3a3 3 0 00-3 3v6a3 3 0 006 0V6a3 3 0 00-3-3zM5 11a7 7 0 0014 0M12 18v3", game: "M6 8h12a4 4 0 014 4v1.5a3 3 0 01-5.2 2L15 14H9l-1.8 1.5A3 3 0 012 13.5V12a4 4 0 014-4zM8 10.5v3M6.5 12h3M16 11h.1M18 13h.1",
  back: "M15 5l-7 7 7 7",
};
const Icon: React.FC<{ n: string; s?: number; c?: string; fill?: boolean; w?: number }> = ({ n, s = 28, c = INK, fill, w = 2 }) =>
  <svg width={s} height={s} viewBox="0 0 24 24" fill={fill ? c : "none"} stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" style={{ display: "block", flexShrink: 0 }}><path d={IC[n]} /></svg>;

/* ---------- 3D floating panel ---------- */
const Panel: React.FC<{ x: number; y: number; w: number; h: number; d?: number; rx?: number; ry?: number; seed?: number; accent?: boolean; style?: React.CSSProperties; children?: React.ReactNode }> =
  ({ x, y, w, h, d = 0, rx = 9, ry = -7, seed = 0, accent, style, children }) => {
    const f = useCurrentFrame(); const p = t(f, d, d + 30);
    const wob = Math.sin((f + seed * 40) / 75) * 2.2, wob2 = Math.cos((f + seed * 33) / 90) * 1.6;
    return <div style={abs(x, y, { width: w, height: h, perspective: 2200, perspectiveOrigin: "50% 20%", opacity: Math.min(1, p * 1.4) })}>
      <div style={{ position: "relative", width: "100%", height: "100%", borderRadius: 30, overflow: "hidden",
        transform: `translateY(${(1 - p) * 160}px) rotateX(${rx + (1 - p) * 22 + wob2}deg) rotateY(${ry + (1 - p) * -14 + wob}deg)`,
        background: "linear-gradient(180deg,#1A1A1D 0%,#111113 100%)", border: `1px solid ${accent ? "rgba(255,90,31,.55)" : LINE}`,
        boxShadow: `0 60px 140px rgba(0,0,0,.7), inset 0 1px 0 rgba(255,255,255,.07)${accent ? ", 0 0 80px rgba(255,90,31,.18)" : ""}`, ...style }}>{children}</div>
    </div>;
  };
const Pop: React.FC<{ d: number; x: number; y: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ d, x, y, children, style }) => {
  const f = useCurrentFrame(); const p = t(f, d, d + 18); const fl = Math.sin((f - d) / 22) * 6;
  return <div style={abs(x, y, { opacity: p, transform: `translateY(${(1 - p) * 30 + (p > 0.99 ? fl : 0)}px) scale(${0.85 + 0.15 * p})`, ...style })}>{children}</div>;
};
const Typed: React.FC<{ text: string; a: number; cps?: number; style?: React.CSSProperties }> = ({ text, a, cps = 1.1, style }) => {
  const f = useCurrentFrame(); const chars = Array.from(text); const n = Math.max(0, Math.min(chars.length, Math.floor((f - a) * cps)));
  return <span style={style}>{chars.slice(0, n).join("")}{f >= a && (n < chars.length || Math.floor(f / 15) % 2) ? <span style={{ color: ACC }}>|</span> : null}</span>;
};
const Chip: React.FC<{ children: React.ReactNode; on?: boolean; style?: React.CSSProperties }> = ({ children, on, style }) =>
  <div style={{ display: "inline-flex", alignItems: "center", gap: 10, padding: "12px 22px", borderRadius: 999, background: on ? ACC : "#1C1C20", color: on ? "#120A06" : INK, border: on ? "none" : `1px solid ${LINE}`, ...bnT(600), fontSize: 26, whiteSpace: "nowrap", ...style }}>{children}</div>;

/* ---------- header ---------- */
const Header: React.FC<{ spec: Spec; cur: number; prog: number[] }> = ({ spec, cur, prog }) => {
  const f = useCurrentFrame(); const a = t(f, 0, 20);
  return <>
    <div style={abs(64, 44, { right: 64, display: "flex", gap: 6 })}>
      {prog.map((p, i) => <div key={i} style={{ flex: 1, height: 3, borderRadius: 2, background: "rgba(255,255,255,.12)", overflow: "hidden" }}>
        <div style={{ height: "100%", width: `${(i < cur ? 1 : i === cur ? p : 0) * 100}%`, background: INK }} /></div>)}
    </div>
    <div style={abs(64, 76, { right: 64, display: "flex", alignItems: "center", gap: 20, opacity: a, transform: `translateY(${(1 - a) * -12}px)` })}>
      <Img src={staticFile(`masumtech/${spec.id}/logo.svg`)} style={{ width: 68, height: 68 }} />
      <div style={{ minWidth: 0 }}>
        <div style={{ ...enT(650), fontSize: 30, color: INK, letterSpacing: 0.2 }}>{spec.name || "Kashim Uddin Masum"}</div>
        <div style={{ ...bnT(500), fontSize: 24, color: MUT, whiteSpace: "nowrap", marginTop: 2 }}>আজকে আমরা আলোচনা করবো · <span style={{ color: INK }}>{spec.topic || spec.title}</span></div>
      </div>
    </div>
  </>;
};

/* ---------- title (one per scene) ---------- */
const Title: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame();
  const words = s.title.split(" "); const half = Math.ceil(words.length / 2);
  const lines = s.title.length > 20 ? [words.slice(0, half).join(" "), words.slice(half).join(" ")] : [s.title];
  const top = s.n || s.tag ? 300 : 262; const pill = s.n ? `0${s.n}` : s.tag;
  return <>
    {pill ? <div style={abs(64, 246, { display: "flex", alignItems: "center", gap: 14, opacity: t(f, 2, 16) })}>
      <div style={{ ...(s.n ? enT(700) : bnT(650)), fontSize: 24, color: ACC, padding: "6px 16px", border: `1.5px solid ${ACC}`, borderRadius: 999, letterSpacing: s.n ? 1 : 0 }}>{pill}</div>
      <div style={{ height: 1.5, width: t(f, 6, 30) * 120, background: "rgba(255,90,31,.6)" }} />
    </div> : null}
    <div style={abs(64, top, { right: 64 })}>
      {lines.map((l, i) => { const p = t(f, 6 + i * 5, 26 + i * 5);
        return <div key={i} style={{ overflow: "hidden", paddingBottom: 6 }}><div style={{ ...bnT(650, 94), fontSize: 66, lineHeight: 1.14, color: INK, letterSpacing: -0.5, transform: `translateY(${(1 - p) * 110}%)` }}>{l}</div></div>; })}
    </div>
  </>;
};

/* ---------- captions: 3 words at a time, centred, above the reel overlay ---------- */
const Captions: React.FC<{ text: string; frames: number }> = ({ text, frames }) => {
  const f = useCurrentFrame();
  const w = text.split(/\s+/).filter(Boolean); const speak = Math.max(1, frames - 14);
  const wt = w.map((x) => x.length + 2); const tot = wt.reduce((a, b) => a + b, 0);
  let acc = 0; const at = wt.map((x) => { const s = acc; acc += x; return (s / tot) * speak; });
  let n = at.findIndex((_, i) => f < (at[i + 1] ?? Infinity)); if (n < 0) n = w.length - 1;
  const per = 3; const c0 = Math.floor(n / per) * per; const p = t(f, at[c0], at[c0] + 7);
  return <div style={abs(64, 1262, { right: 64, textAlign: "center", ...bnT(700, 96), fontSize: 66, lineHeight: 1.2, opacity: p, transform: `translateY(${(1 - p) * 16}px) scale(${0.96 + 0.04 * p})`, textShadow: "0 6px 30px rgba(0,0,0,.8)" })}>
    {w.slice(c0, c0 + per).map((x, j) => <span key={j} style={{ color: c0 + j === n ? ACC : INK, marginRight: "0.24em" }}>{x}</span>)}
  </div>;
};

/* ================= scene heroes ================= */
const SK_ICONS = ["play", "chart", "code", "mega", "bolt"];
const HookArt: React.FC = () => {
  const f = useCurrentFrame();
  const yr = Math.round(interpolate(f, [8, 54], [2024, 2027], { ...cl, easing: Easing.out(Easing.cubic) }));
  const yp = t(f, 0, 20);
  return <>
    <div style={abs(0, 470, { width: 1080, textAlign: "center", ...bnT(700, 82), fontSize: 300, lineHeight: 1, color: INK, letterSpacing: -8, opacity: yp, transform: `scale(${0.9 + 0.1 * yp})` })}>{bn(yr)}<span style={{ color: ACC }}>.</span></div>
    <div style={abs(0, 800, { width: 1080, height: 360, perspective: 1600 })}>
      {[0, 1, 2, 3, 4].map((i) => { const k = i - 2; const p = t(f, 70 + i * 9, 104 + i * 9); const last = i === 4;
        const lift = last ? t(f, 150, 175) * -26 : 0;
        return <div key={i} style={{ position: "absolute", left: 540 - 88 + k * 158, top: 30 + k * k * 10 + lift, width: 176, height: 236, borderRadius: 24, boxSizing: "border-box",
          background: last ? "linear-gradient(180deg,#2A160E,#150C08)" : "linear-gradient(180deg,#1B1B1E,#121214)", border: `1px solid ${last ? ACC : LINE}`,
          boxShadow: `0 30px 70px rgba(0,0,0,.6)${last ? ", 0 0 60px rgba(255,90,31,.25)" : ""}`,
          transform: `translateY(${(1 - p) * 220}px) rotate(${k * 6}deg) rotateY(${(1 - p) * 90}deg)`, opacity: p,
          display: "flex", flexDirection: "column", justifyContent: "space-between", padding: 22 }}>
          <Icon n={SK_ICONS[i]} s={40} c={last ? ACC : MUT} />
          <div style={{ ...bnT(700, 85), fontSize: 92, lineHeight: 0.9, color: last ? ACC : INK }}>{bn(5 - i)}</div>
        </div>; })}
    </div>
  </>;
};

const WhyArt: React.FC = () => {
  const f = useCurrentFrame(); const p = t(f, 40, 150);
  const grey = "M0 210 C200 200 420 190 832 168", orange = "M0 214 C260 200 470 140 832 24";
  return <Panel x={74} y={490} w={932} h={660} d={4}>
    <div style={abs(44, 40, { ...bnT(500), fontSize: 28, color: MUT })}>AI স্কিল চাওয়া চাকরিতে বেতন অফার</div>
    <div style={abs(40, 84, { ...enT(300), fontSize: 168, lineHeight: 1, color: INK, letterSpacing: -6 })}>
      +{Math.round(t(f, 40, 150, 0, 62))}<span style={{ color: ACC }}>%</span></div>
    <svg width="852" height="260" style={abs(44, 300, { overflow: "visible" })}>
      {[0, 1, 2, 3].map((k) => <line key={k} x1="0" x2="832" y1={k * 75 + 10} y2={k * 75 + 10} stroke="rgba(255,255,255,.06)" strokeWidth="2" />)}
      <path d={grey} fill="none" stroke="#55534F" strokeWidth="4" strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - p} />
      <path d={orange} fill="none" stroke={ACC} strokeWidth="6" strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - p} />
      <circle cx="832" cy="24" r={p > 0.98 ? 11 : 0} fill={ACC} /><circle cx="832" cy="168" r={p > 0.98 ? 8 : 0} fill="#55534F" />
    </svg>
    <Pop d={150} x={640} y={250}><Chip on>AI স্কিল</Chip></Pop>
    <Pop d={160} x={660} y={500}><Chip>সাধারণ</Chip></Pop>
    <div style={abs(44, 600, { ...enT(500), fontSize: 20, color: "#5d5b57", letterSpacing: 1 })}>SOURCE · PwC 2026</div>
  </Panel>;
};

const VideoArt: React.FC = () => {
  const f = useCurrentFrame(); const head = (f * 1.6) % 860;
  const tools: [string, string][] = [["scissors", "CapCut"], ["film", "Premiere Pro"], ["cc", "Descript"]];
  const exp = t(f, 200, 400);
  return <Panel x={60} y={480} w={960} h={700} d={2} ry={-8}>
    <div style={abs(36, 36, { width: 300, height: 500, borderRadius: 22, overflow: "hidden", background: "#000" })}>
      <div style={{ position: "absolute", inset: -60, background: `radial-gradient(60% 45% at ${50 + Math.sin(f / 40) * 25}% ${40 + Math.cos(f / 50) * 15}%, #FF7A3D 0%, #8A2A0C 45%, #1a0b06 80%)` }} />
      <div style={abs(0, 300, { width: 300, height: 200, background: "linear-gradient(180deg,transparent,rgba(0,0,0,.7))" })} />
      <div style={abs(24, 380, { width: 200, height: 14, borderRadius: 7, background: "rgba(255,255,255,.9)" })} />
      <div style={abs(24, 406, { width: 140, height: 14, borderRadius: 7, background: "rgba(255,255,255,.55)" })} />
      <div style={abs(24, 466, { width: 252, height: 4, borderRadius: 2, background: "rgba(255,255,255,.25)" })} />
      <div style={abs(24, 466, { width: 252 * ((f % 150) / 150), height: 4, borderRadius: 2, background: INK })} />
    </div>
    {tools.map(([ic, l], i) => { const on = Math.floor(f / 90) % 3 === i;
      return <Pop key={l} d={24 + i * 8} x={370} y={40 + i * 92}><div style={{ width: 552, height: 76, borderRadius: 18, display: "flex", alignItems: "center", gap: 18, padding: "0 24px", boxSizing: "border-box",
        background: on ? "rgba(255,90,31,.12)" : PANEL, border: `1px solid ${on ? "rgba(255,90,31,.6)" : LINE}` }}>
        <Icon n={ic} s={30} c={on ? ACC : MUT} /><div style={{ ...enT(600), fontSize: 30, color: on ? INK : MUT }}>{l}</div>
        <div style={{ marginLeft: "auto", width: 52, height: 30, borderRadius: 15, background: on ? ACC : "#2a2a2e", position: "relative" }}>
          <div style={{ position: "absolute", top: 4, left: on ? 26 : 4, width: 22, height: 22, borderRadius: 11, background: INK }} /></div>
      </div></Pop>; })}
    <Pop d={190} x={370} y={340}><div style={{ width: 552, height: 196, borderRadius: 20, background: PANEL, border: `1px solid ${LINE}`, padding: 26, boxSizing: "border-box" }}>
      <div style={{ display: "flex", justifyContent: "space-between", ...enT(600), fontSize: 26, color: MUT }}><span>Export · 1080×1920</span><span style={{ color: exp > 0.99 ? ACC : INK }}>{Math.round(exp * 100)}%</span></div>
      <div style={{ marginTop: 22, height: 12, borderRadius: 6, background: "#232327" }}><div style={{ height: "100%", width: `${exp * 100}%`, borderRadius: 6, background: ACC }} /></div>
      <div style={{ marginTop: 24, display: "flex", alignItems: "center", gap: 12, ...bnT(600), fontSize: 28, color: exp > 0.99 ? INK : "#444" }}><Icon n="check" s={30} c={exp > 0.99 ? ACC : "#444"} w={3} />রিল রেডি</div>
    </div></Pop>
    <div style={abs(36, 566, { width: 888, height: 110 })}>
      {[0, 1, 2].map((r) => <div key={r} style={{ position: "absolute", left: 0, right: 0, top: r * 38, height: 30 }}>
        {r < 2 ? [[0, .22], [.24, .47], [.49, .71], [.73, 1]].map(([a, b], i) => { const p = t(f, 10 + i * 6 + r * 10, 34 + i * 6 + r * 10);
          return <div key={i} style={{ position: "absolute", top: 0, bottom: 0, left: `${a * 100}%`, width: `${(b - a) * 100}%`, borderRadius: 7, transform: `scaleX(${p})`, transformOrigin: "left",
            background: r === 0 ? `linear-gradient(90deg,#5a2412,#2b1710)` : i % 2 ? ACC : "#3a3a40" }} />; })
          : Array.from({ length: 74 }, (_, i) => { const a = Math.abs(Math.sin(i * 1.7 + f / 6));
            return <div key={i} style={{ position: "absolute", left: i * 12, top: 15 - (4 + a * 11), width: 6, height: 8 + a * 22, borderRadius: 3, background: "#4a4a50" }} />; })}
      </div>)}
      <div style={abs(head, -8, { width: 3, height: 124, background: INK, borderRadius: 2, boxShadow: "0 0 12px rgba(255,255,255,.5)" })} />
    </div>
  </Panel>;
};

const MONTHS = ["জানু", "ফেব্রু", "মার্চ", "এপ্রি", "মে", "জুন"]; const VALS = [0.42, 0.55, 0.48, 0.68, 0.6, 0.94];
const DataArt: React.FC = () => {
  const f = useCurrentFrame(); const ask = "গত ৬ মাসের সেলস রিপোর্ট বানাও"; const done = 20 + Array.from(ask).length / 1.1;
  return <Panel x={60} y={480} w={960} h={700} d={2} ry={7}>
    <div style={abs(36, 36, { width: 888, height: 96, borderRadius: 48, background: PANEL, border: `1px solid ${LINE}`, display: "flex", alignItems: "center", gap: 18, padding: "0 16px 0 30px", boxSizing: "border-box" })}>
      <Icon n="spark" s={34} c={ACC} />
      <Typed text={ask} a={20} style={{ ...bnT(500), fontSize: 32, color: INK, flex: 1 }} />
      <div style={{ width: 64, height: 64, borderRadius: 32, background: f > done + 4 ? ACC : "#26262a", display: "grid", placeItems: "center", transform: `scale(${f > done + 4 && f < done + 10 ? 0.88 : 1})` }}><Icon n="send" s={28} c={f > done + 4 ? "#120A06" : MUT} /></div>
    </div>
    <div style={abs(36, 168, { width: 888, height: 330, display: "flex", alignItems: "flex-end", gap: 26, borderBottom: `1px solid ${LINE}` })}>
      {VALS.map((v, i) => { const p = t(f, done + 14 + i * 6, done + 50 + i * 6); const top = i === 5;
        return <div key={i} style={{ flex: 1, height: "100%", position: "relative" }}>
          <div style={{ position: "absolute", bottom: 0, left: 0, right: 0, height: `${v * 88 * p}%`, borderRadius: "14px 14px 4px 4px", background: top ? `linear-gradient(180deg,${ACC},#B83A10)` : "#2C2C31" }} />
          {top ? <Pop d={done + 70} x={-30} y={0}><Chip on style={{ ...enT(700), fontSize: 26 }}>+38%</Chip></Pop> : null}
        </div>; })}
    </div>
    <div style={abs(36, 512, { width: 888, display: "flex", gap: 26 })}>{MONTHS.map((m) => <div key={m} style={{ flex: 1, textAlign: "center", ...bnT(500), fontSize: 24, color: MUT }}>{m}</div>)}</div>
    <Pop d={done + 110} x={36} y={572}><div style={{ display: "flex", gap: 18, alignItems: "center" }}>
      <Chip style={{ color: MUT, textDecoration: "line-through" }}>আগে ১ দিন</Chip>
      <Icon n="bolt" s={34} c={ACC} fill />
      <Chip on>এখন ১০ মিনিট</Chip>
    </div></Pop>
  </Panel>;
};

const CODE = ["const site = await ai.build({", "  prompt: 'landing page',", "  lang: 'bn',", "})", "deploy(site)  // live ✓"];
const CodeArt: React.FC = () => {
  const f = useCurrentFrame(); let left = Math.floor(Math.max(0, f - 16) * 0.9); const typed = left;
  const total = CODE.join("").length; const prog = Math.min(1, typed / total);
  const bars: [number, number, number, number, number, string][] = [[0.15, 40, 92, 420, 30, INK], [0.3, 40, 136, 300, 30, INK], [0.42, 40, 190, 380, 16, "#4a4a50"], [0.5, 40, 216, 260, 16, "#4a4a50"]];
  return <>
    <Panel x={54} y={470} w={740} h={400} d={0} ry={9} seed={1}>
      <div style={abs(26, 24, { display: "flex", gap: 10 })}>{[0, 1, 2].map((k) => <div key={k} style={{ width: 14, height: 14, borderRadius: 7, background: "#34343a" }} />)}</div>
      <div style={abs(30, 76)}>
        {CODE.map((l, i) => { const s = l.slice(0, Math.max(0, left)); const typing = left > 0 && left <= l.length; left -= l.length;
          return <div key={i} style={{ fontFamily: MONO, fontSize: 28, lineHeight: 1.65, whiteSpace: "pre", color: i === 4 ? ACC : INK }}>
            <span style={{ color: "#46464c", marginRight: 22 }}>{i + 1}</span>{s}{typing && Math.floor(f / 8) % 2 ? <span style={{ color: ACC }}>▍</span> : ""}</div>; })}
      </div>
    </Panel>
    <Panel x={318} y={760} w={706} h={440} d={40} ry={-9} rx={6} seed={2}>
      <div style={abs(0, 0, { width: 706, height: 58, borderBottom: `1px solid ${LINE}`, display: "flex", alignItems: "center", gap: 10, paddingLeft: 24, boxSizing: "border-box" })}>
        {[0, 1, 2].map((k) => <div key={k} style={{ width: 12, height: 12, borderRadius: 6, background: "#34343a" }} />)}
        <div style={{ marginLeft: 18, padding: "6px 22px", borderRadius: 999, background: PANEL, ...enT(500), fontSize: 20, color: MUT }}>realmasum.com</div>
        {prog > 0.98 ? <div style={{ marginLeft: "auto", marginRight: 20, display: "flex", alignItems: "center", gap: 6, ...enT(700), fontSize: 20, color: ACC }}><div style={{ width: 10, height: 10, borderRadius: 5, background: ACC }} />LIVE</div> : null}
      </div>
      {bars.map(([th, x, y, w, h, c], i) => <div key={i} style={abs(x, y, { width: w * t(prog, th, th + 0.12), height: h, borderRadius: 8, background: c })} />)}
      <div style={abs(40, 262, { width: 190, height: 56, borderRadius: 28, background: ACC, transform: `scaleX(${t(prog, 0.6, 0.72)})`, transformOrigin: "left" })} />
      {[0, 1, 2].map((k) => { const q = t(prog, 0.72 + k * 0.08, 0.84 + k * 0.08);
        return <div key={k} style={abs(40 + k * 214, 344, { width: 196, height: 74, borderRadius: 14, background: PANEL, border: `1px solid ${LINE}`, opacity: q, transform: `translateY(${(1 - q) * 20}px)` })} />; })}
    </Panel>
    <Pop d={340} x={64} y={960}><Chip on style={{ ...enT(700), fontSize: 26 }}>Upwork · +178%</Chip></Pop>
  </>;
};

const fmtK = (v: number) => (v >= 1000 ? (v / 1000).toFixed(1) + "K" : String(Math.round(v)));
const MegaArt: React.FC<{ spec: Spec }> = ({ spec }) => {
  const f = useCurrentFrame(); const g = t(f, 60, 380);
  return <>
    <Panel x={150} y={470} w={780} h={720} d={0} ry={-6} seed={3}>
      <div style={abs(32, 28, { display: "flex", alignItems: "center", gap: 16 })}>
        <Img src={staticFile(`masumtech/${spec.id}/logo.svg`)} style={{ width: 66, height: 66 }} />
        <div><div style={{ ...enT(650), fontSize: 28, color: INK }}>Real Masum</div><div style={{ ...bnT(500), fontSize: 22, color: MUT }}>এইমাত্র</div></div>
      </div>
      <div style={abs(32, 124, { width: 620, height: 16, borderRadius: 8, background: "#2C2C31" })} />
      <div style={abs(32, 152, { width: 430, height: 16, borderRadius: 8, background: "#2C2C31" })} />
      <div style={abs(32, 196, { width: 716, height: 390, borderRadius: 20, overflow: "hidden" })}>
        <div style={{ position: "absolute", inset: -40, background: `radial-gradient(70% 60% at ${40 + Math.sin(f / 45) * 20}% 40%, #FF7A3D, #7A240B 55%, #160906)` }} />
        <div style={abs(318, 155, { width: 80, height: 80, borderRadius: 40, background: "rgba(255,255,255,.92)", display: "grid", placeItems: "center" })}><Icon n="play" s={34} c="#111" fill /></div>
      </div>
      <div style={abs(32, 616, { display: "flex", gap: 44, ...enT(600), fontSize: 28, color: INK })}>
        <span style={{ display: "flex", alignItems: "center", gap: 12 }}><Icon n="heart" s={32} c={ACC} fill />{fmtK(g * 12400)}</span>
        <span style={{ display: "flex", alignItems: "center", gap: 12, color: MUT }}><Icon n="msg" s={30} c={MUT} />{fmtK(g * 860)}</span>
        <span style={{ display: "flex", alignItems: "center", gap: 12, color: MUT }}><Icon n="share" s={30} c={MUT} />{fmtK(g * 2100)}</span>
      </div>
    </Panel>
    <Pop d={130} x={640} y={430}><Chip on>+৮৪০ ফলোয়ার</Chip></Pop>
    <Pop d={220} x={64} y={700}><div style={{ width: 300, height: 150, borderRadius: 22, background: "#141416", border: `1px solid ${LINE}`, padding: 20, boxSizing: "border-box", boxShadow: "0 30px 70px rgba(0,0,0,.6)" }}>
      <div style={{ display: "flex", justifyContent: "space-between", ...bnT(500), fontSize: 22, color: MUT }}><span>রিচ</span><span style={{ ...enT(700), color: ACC }}>3.2×</span></div>
      <svg width="260" height="70" style={{ marginTop: 8 }}><path d="M0 62 L40 58 L80 60 L120 46 L160 40 L200 22 L260 6" fill="none" stroke={ACC} strokeWidth="4" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - t(f, 230, 300)} /></svg>
    </div></Pop>
  </>;
};

const NODES = [{ x: 490, y: 92, w: 280, ic: "mail", l: "নতুন ইমেইল" }, { x: 490, y: 330, w: 320, ic: "spark", l: "AI এজেন্ট" },
  { x: 170, y: 590, w: 290, ic: "send", l: "উত্তর দেয়" }, { x: 490, y: 590, w: 290, ic: "user", l: "ক্লায়েন্ট খোঁজে" }, { x: 810, y: 590, w: 290, ic: "chart", l: "রিপোর্ট" }];
const EDGES = [[0, 1], [1, 2], [1, 3], [1, 4]];
const AgentArt: React.FC = () => {
  const f = useCurrentFrame(); const NH = 100;
  return <Panel x={50} y={470} w={980} h={720} d={0} rx={12} ry={0}
    style={{ backgroundImage: "radial-gradient(rgba(255,255,255,.07) 1.5px, transparent 1.5px), linear-gradient(180deg,#161618,#101012)", backgroundSize: "28px 28px, 100% 100%" }}>
    <svg width="980" height="720" style={abs(0, 0)}>
      {EDGES.map(([a, b], i) => { const A = NODES[a], B = NODES[b]; const y1 = A.y + NH / 2, y2 = B.y - NH / 2, my = (y1 + y2) / 2;
        const d = `M${A.x} ${y1} C${A.x} ${my} ${B.x} ${my} ${B.x} ${y2}`; const p = t(f, 30 + i * 10, 70 + i * 10);
        return <g key={i}><path d={d} fill="none" stroke="#3a3a40" strokeWidth="3" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - p} />
          {f > 90 ? <path d={d} fill="none" stroke={ACC} strokeWidth="4" strokeLinecap="round" pathLength={100} strokeDasharray="6 94" strokeDashoffset={-((f * 1.6 + i * 25) % 100)} /> : null}</g>; })}
    </svg>
    {NODES.map((n, i) => { const p = t(f, 8 + i * 10, 36 + i * 10); const ai = i === 1; const done = i > 1 && f > 170 + (i - 2) * 40;
      return <div key={i} style={abs(n.x - n.w / 2, n.y - NH / 2, { width: n.w, height: NH, borderRadius: 22, boxSizing: "border-box", padding: "0 20px", display: "flex", alignItems: "center", gap: 14,
        background: ai ? "linear-gradient(180deg,#2A150C,#1A0E08)" : "#1B1B1F", border: `1.5px solid ${ai || done ? ACC : "#2E2E34"}`,
        boxShadow: ai ? `0 0 ${40 + Math.sin(f / 10) * 16}px rgba(255,90,31,.35)` : "0 20px 40px rgba(0,0,0,.4)", opacity: p, transform: `scale(${0.8 + 0.2 * p})` })}>
        <div style={{ width: 52, height: 52, borderRadius: 14, display: "grid", placeItems: "center", background: ai ? ACC : "#26262b", flexShrink: 0 }}><Icon n={n.ic} s={28} c={ai ? "#120A06" : INK} /></div>
        <div style={{ ...(ai ? enT(700) : bnT(600)), fontSize: ai ? 32 : 26, color: INK, whiteSpace: "nowrap" }}>{n.l}</div>
        {done ? <div style={{ marginLeft: "auto" }}><Icon n="check" s={28} c={ACC} w={3} /></div> : null}
      </div>; })}
    <div style={abs(730, 24, { display: "flex", alignItems: "center", gap: 10, padding: "8px 18px", borderRadius: 999, background: "#1B1B1F", border: `1px solid ${LINE}`, ...enT(700), fontSize: 24, color: INK, opacity: t(f, 200, 220) })}>
      <div style={{ width: 10, height: 10, borderRadius: 5, background: ACC }} />{Math.round(t(f, 200, 600, 0, 128))} tasks</div>
    <div style={abs(36, 670, { ...enT(500), fontSize: 22, color: "#5d5b57", letterSpacing: 1 })}>n8n · Make · Zapier</div>
  </Panel>;
};

const PlanArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame(); const day = Math.max(1, Math.round(t(f, 20, s.frames - 60, 1, 90)));
  const beat = Math.floor(s.frames / 4);
  return <Panel x={70} y={480} w={940} h={700} d={0} ry={-6}>
    <div style={abs(44, 30, { display: "flex", alignItems: "baseline", gap: 14 })}>
      <span style={{ ...bnT(500), fontSize: 30, color: MUT }}>দিন</span>
      <span style={{ ...bnT(700, 85), fontSize: 110, lineHeight: 1, color: INK }}>{bn(day)}</span>
      <span style={{ ...bnT(600), fontSize: 36, color: "#55534F" }}>/ ৯০</span>
    </div>
    <div style={abs(41, 180, { width: 858, display: "grid", gridTemplateColumns: "repeat(15, 46px)", gap: 12 })}>
      {Array.from({ length: 90 }, (_, i) => { const on = i < day; const cur = i === day - 1;
        return <div key={i} style={{ width: 46, height: 46, borderRadius: 12, background: cur ? INK : on ? ACC : "#202024", opacity: on && !cur ? 0.55 + 0.45 * (i / 90) : 1,
          boxShadow: cur ? "0 0 24px rgba(255,255,255,.5)" : "none" }} />; })}
    </div>
    <div style={abs(44, 566, { width: 852, display: "flex", gap: 18 })}>
      {(s.steps || []).map((x, i) => { const p = t(f, 40 + i * beat, 60 + i * beat);
        return <div key={i} style={{ flex: 1, opacity: 0.25 + 0.75 * p, borderTop: `3px solid ${p > 0.5 ? ACC : "#2a2a2e"}`, paddingTop: 16 }}>
          <div style={{ ...bnT(700), fontSize: 30, color: p > 0.5 ? ACC : MUT }}>{x[0]}</div>
          <div style={{ ...bnT(500), fontSize: 24, color: INK, lineHeight: 1.3 }}>{x[1]}</div>
        </div>; })}
    </div>
  </Panel>;
};

const CMTS = ["৩", "১", "৫", "১", "২", "৪", "১"];
const CtaArt: React.FC<{ spec: Spec; s: Scene }> = ({ spec, s }) => {
  const CM = (s.items as string[] | undefined) || CMTS;
  const f = useCurrentFrame(); const shown = Math.max(0, Math.min(CM.length, Math.floor((f - 20) / 16) + 1));
  const shift = interpolate(Math.max(0, shown - 4), [0, 3], [0, 252], cl); const click = 170; const fol = f > click;
  const cx = interpolate(f, [120, click], [1000, 830], { ...cl, easing: E }), cy = interpolate(f, [120, click], [1250, 1078], { ...cl, easing: E });
  return <>
    <Panel x={80} y={470} w={920} h={420} d={0} ry={6} seed={4}>
      <div style={abs(36, 26, { display: "flex", alignItems: "center", gap: 12, ...bnT(600), fontSize: 26, color: MUT })}><Icon n="msg" s={28} c={MUT} />কমেন্ট</div>
      <div style={abs(36, 84, { width: 848, height: 320, overflow: "hidden" })}>
        <div style={{ transform: `translateY(${-shift}px)` }}>
          {CM.slice(0, shown).map((c, i) => { const p = t(f, 20 + i * 16, 34 + i * 16);
            return <div key={i} style={{ height: 72, marginBottom: 12, display: "flex", alignItems: "center", gap: 16, opacity: p, transform: `translateX(${(1 - p) * -30}px)` }}>
              <div style={{ width: 56, height: 56, borderRadius: 28, background: ["#2b2b30", "#33302c", "#2c3030"][i % 3], display: "grid", placeItems: "center" }}><Icon n="user" s={26} c={MUT} /></div>
              <div style={{ padding: "8px 26px", borderRadius: 24, background: "#1F1F23", ...bnT(c.length > 3 ? 600 : 700), fontSize: c.length > 3 ? 30 : 38, color: c === "১" || c.includes("✓") ? ACC : INK }}>{c}</div>
              <div style={{ marginLeft: "auto", display: "flex", alignItems: "center", gap: 8, ...enT(600), fontSize: 22, color: MUT }}><Icon n="heart" s={24} c={i % 2 ? MUT : ACC} fill={!(i % 2)} />{(i * 7) % 20 + 3}</div>
            </div>; })}
        </div>
      </div>
    </Panel>
    <Panel x={80} y={940} w={920} h={230} d={60} ry={-6} seed={5}>
      <Img src={staticFile(`masumtech/${spec.id}/logo.svg`)} style={abs(32, 45, { width: 140, height: 140 })} />
      <div style={abs(200, 66)}><div style={{ ...enT(650), fontSize: 34, color: INK }}>Kashim Uddin Masum</div><div style={{ ...enT(500), fontSize: 26, color: MUT, marginTop: 6 }}>{spec.handle || "@realmasum"}</div></div>
      <div style={abs(656, 78, { width: 232, height: 74, borderRadius: 37, display: "flex", alignItems: "center", justifyContent: "center", gap: 10, boxSizing: "border-box",
        background: fol ? "transparent" : ACC, border: fol ? `1.5px solid ${LINE}` : "none", color: fol ? INK : "#120A06", ...bnT(700), fontSize: 28,
        transform: `scale(${f > click - 4 && f < click + 4 ? 0.92 : 1})` })}>{fol ? <><Icon n="check" s={26} c={ACC} w={3} />ফলোয়িং</> : "ফলো করুন"}</div>
    </Panel>
    {f > 115 && f < click + 40 ? <div style={abs(cx, cy, { opacity: 1 - t(f, click + 20, click + 40) })}><Icon n="cursor" s={52} c={INK} fill /></div> : null}
  </>;
};

const Art: React.FC<{ s: Scene; spec: Spec }> = ({ s, spec }) => {
  if (s.viz === "open") return <OpenArt s={s} />;
  if (s.viz === "stat") return <StatArt s={s} />;
  if (s.viz === "myth") return <MythArt s={s} />;
  if (s.viz === "flow") return <FlowArt s={s} />;
  if (s.viz === "phone") return <PhoneArt s={s} />;
  if (s.viz === "list") return <ListArt s={s} />;
  if (s.viz === "radial") return <RadialArt s={s} />;
  if (s.viz === "cards") return <CardsArt s={s} />;
  if (s.viz === "photo") return <PhotoArt s={s} />;
  const k = keyOf(s);
  if (k === "hook") return <HookArt />;
  if (k === "why") return <WhyArt />;
  if (k === "video") return <VideoArt />;
  if (k === "data") return <DataArt />;
  if (k === "code") return <CodeArt />;
  if (k === "mega") return <MegaArt spec={spec} />;
  if (k === "agent") return <AgentArt />;
  if (k === "plan") return <PlanArt s={s} />;
  return <CtaArt spec={spec} s={s} />;
};

/* ================= explainer visuals (spec-driven, series ep02+) ================= */
const fmtN = (n: number) => Math.round(n).toLocaleString("en-US");
const spread = (s: Scene, n: number, lead = 20, tail = 60) => Math.max(18, (s.frames - lead - tail) / Math.max(1, n));

// hook: a phone lock screen with notifications landing on it
const OpenArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame(); const al = s.alerts || []; const gap = spread(s, al.length, 20, s.frames * 0.35);
  return <>
    <Panel x={330} y={478} w={420} h={730} d={0} rx={6} ry={-10} style={{ borderRadius: 56, background: "linear-gradient(180deg,#1d1d21,#0d0d0f)" }}>
      <div style={{ position: "absolute", inset: 14, borderRadius: 44, overflow: "hidden", background: "radial-gradient(90% 60% at 50% 10%, #3a1a0d 0%, #120a07 55%, #0a0a0c 100%)" }}>
        <div style={abs(0, 70, { width: "100%", textAlign: "center", ...enT(300), fontSize: 110, color: INK, letterSpacing: -3 })}>9:41</div>
        <div style={abs(0, 200, { width: "100%", textAlign: "center", ...bnT(500), fontSize: 26, color: MUT })}>শনিবার, ২০ ডিসেম্বর</div>
        <div style={abs(150, 650, { width: 92, height: 6, borderRadius: 3, background: "rgba(255,255,255,.5)" })} />
      </div>
    </Panel>
    {al.map(([ic, app, msg], i) => { const d = 20 + i * gap; const p = t(f, d, d + 20); const hot = i === al.length - 1;
      return <div key={i} style={abs(130, 760 + i * 170, { width: 820, height: 140, borderRadius: 30, boxSizing: "border-box", padding: "0 30px", display: "flex", alignItems: "center", gap: 24,
        background: hot ? "linear-gradient(180deg,#2A150C,#1A0E08)" : "#1E1E22", border: `1.5px solid ${hot ? ACC : LINE}`, boxShadow: `0 40px 90px rgba(0,0,0,.7)${hot ? ", 0 0 60px rgba(255,90,31,.25)" : ""}`,
        opacity: p, transform: `translateY(${(1 - p) * -60}px) scale(${0.92 + 0.08 * p})` })}>
        <div style={{ width: 76, height: 76, borderRadius: 20, display: "grid", placeItems: "center", background: hot ? ACC : "#2a2a2f", flexShrink: 0 }}><Icon n={ic} s={40} c={hot ? "#120A06" : INK} /></div>
        <div style={{ minWidth: 0 }}>
          <div style={{ ...enT(600), fontSize: 24, color: hot ? ACC : MUT }}>{app}</div>
          <div style={{ ...bnT(650), fontSize: 36, color: INK, whiteSpace: "nowrap" }}>{msg}</div>
        </div>
      </div>; })}
  </>;
};

// one big number (or one big sentence) + a field of dots that fills up
const StatArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame(); const p = t(f, 20, Math.min(150, s.frames * 0.5));
  return <Panel x={70} y={480} w={940} h={700} d={0} ry={-6}>
    {s.num != null
      ? <div style={abs(44, 40, { ...enT(250), fontSize: 210, lineHeight: 1, color: INK, letterSpacing: -8 })}>{fmtN(p * s.num)}<span style={{ color: ACC }}>{s.suffix || ""}</span></div>
      : <div style={abs(44, 50, { right: 44, ...bnT(700, 92), fontSize: 92, lineHeight: 1.12, color: ACC })}>{(s.big || "").split(" ").map((w, i) => { const q = t(f, 10 + i * 5, 30 + i * 5);
          return <span key={i} style={{ display: "inline-block", marginRight: "0.25em", opacity: q, transform: `translateY(${(1 - q) * 30}px)` }}>{w}</span>; })}</div>}
    <div style={abs(48, s.num != null ? 268 : 330, { right: 48, ...bnT(600), fontSize: 40, lineHeight: 1.3, color: INK, opacity: t(f, 40, 60) })}>{s.label}</div>
    {s.num != null ? <div style={abs(48, 390, { width: 844, display: "grid", gridTemplateColumns: "repeat(30, 1fr)", gap: 8 })}>
      {Array.from({ length: 180 }, (_, i) => { const on = i / 180 < p; return <div key={i} style={{ height: 20, borderRadius: 6, background: on ? (i % 29 === 7 ? INK : ACC) : "#232327", opacity: on ? 0.55 + 0.45 * ((i * 37) % 10) / 10 : 1 }} />; })}
    </div> : <div style={abs(48, 520, { display: "flex", alignItems: "center", gap: 16, opacity: t(f, 70, 90) })}><Icon n="key" s={44} c={ACC} /><div style={{ height: 2, width: t(f, 70, 130) * 700, background: "linear-gradient(90deg,rgba(255,90,31,.8),transparent)" }} /></div>}
    <div style={abs(48, 640, { ...bnT(500), fontSize: 22, color: "#6a6863", letterSpacing: 0.3 })}>সূত্র: {s.note}</div>
  </Panel>;
};

// myth card gets struck through, fact card rises in
const MythArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame(); const fd = Math.round(s.frames * 0.34); const strike = t(f, fd - 24, fd - 4);
  return <>
    <Panel x={80} y={486} w={920} h={290} d={0} ry={6} seed={1}>
      <div style={abs(40, 34, { display: "flex", alignItems: "center", gap: 12, ...bnT(600), fontSize: 26, color: MUT })}><Icon n="x" s={30} c={MUT} w={3} />ভুল ধারণা</div>
      <div style={abs(40, 96, { right: 40, ...bnT(650), fontSize: 46, lineHeight: 1.25, color: strike > 0.5 ? "#6a6863" : INK, position: "absolute" })}>
        <span style={{ backgroundImage: `linear-gradient(${ACC},${ACC})`, backgroundRepeat: "no-repeat", backgroundSize: `${strike * 100}% 4px`, backgroundPosition: "0 55%" }}>{s.myth}</span></div>
    </Panel>
    <Panel x={80} y={820} w={920} h={340} d={fd} ry={-6} seed={2} accent>
      <div style={abs(40, 34, { display: "flex", alignItems: "center", gap: 12, ...bnT(650), fontSize: 26, color: ACC })}><Icon n="check" s={30} c={ACC} w={3} />সত্য</div>
      <div style={abs(40, 96, { right: 40, ...bnT(700), fontSize: 52, lineHeight: 1.22, color: INK })}>{s.fact}</div>
    </Panel>
  </>;
};

// vertical chain of nodes with data packets travelling down
const FlowArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame(); const ns = s.nodes || []; const n = ns.length; const H = 112, W = 640;
  const top = 500, span = 690 - H; const gap = spread(s, n, 10, s.frames * 0.45);
  const pos = ns.map((_, i) => ({ x: 540 + (i % 2 ? 80 : -80), y: top + (n > 1 ? (span * i) / (n - 1) : 0) + H / 2 }));
  return <>
    <svg width="1080" height="1920" style={abs(0, 0)}>
      {pos.slice(1).map((b, i) => { const a = pos[i]; const d = `M${a.x} ${a.y + H / 2} C${a.x} ${(a.y + b.y) / 2} ${b.x} ${(a.y + b.y) / 2} ${b.x} ${b.y - H / 2}`;
        const p = t(f, 20 + (i + 1) * gap - 14, 20 + (i + 1) * gap + 6); const live = f > 20 + (i + 1) * gap;
        return <g key={i}><path d={d} fill="none" stroke="#3a3a40" strokeWidth="3" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - p} />
          {live ? <path d={d} fill="none" stroke={ACC} strokeWidth="5" strokeLinecap="round" pathLength={100} strokeDasharray="5 28" strokeDashoffset={-((f * 1.4) % 33)} /> : null}</g>; })}
    </svg>
    {ns.map(([ic, l], i) => { const d = 10 + i * gap; const p = t(f, d, d + 22); const last = i === n - 1;
      return <div key={i} style={abs(pos[i].x - W / 2, pos[i].y - H / 2, { width: W, height: H, borderRadius: 28, boxSizing: "border-box", padding: "0 28px", display: "flex", alignItems: "center", gap: 22,
        background: last ? "linear-gradient(180deg,#2A150C,#1A0E08)" : "linear-gradient(180deg,#1C1C20,#141416)", border: `1.5px solid ${last ? ACC : LINE}`,
        boxShadow: `0 30px 70px rgba(0,0,0,.6)${last ? ", 0 0 50px rgba(255,90,31,.22)" : ""}`, opacity: p, transform: `translateY(${(1 - p) * 40}px) scale(${0.9 + 0.1 * p})` })}>
        <div style={{ width: 64, height: 64, borderRadius: 18, display: "grid", placeItems: "center", background: last ? ACC : "#2a2a2f", flexShrink: 0 }}><Icon n={ic} s={34} c={last ? "#120A06" : INK} /></div>
        <div style={{ ...bnT(650), fontSize: 38, color: INK, whiteSpace: "nowrap" }}>{l}</div>
        <div style={{ marginLeft: "auto", ...enT(700), fontSize: 22, color: last ? ACC : "#55534F" }}>{`0${i + 1}`}</div>
      </div>; })}
  </>;
};

// a phone walking through settings screens: tap the row, slide to the next screen, finish with button/toggle/radio
const FILL = [0.62, 0.48, 0.7, 0.4, 0.56, 0.66, 0.44];
const ROWAT = [2, 4, 1, 3, 5, 2, 4];
const PhoneArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame(); const path = s.path || []; const fin = s.final; const N = path.length + (fin ? 1 : 0);
  const per = Math.max(24, (s.frames - 50) / N); const T0 = 16;
  const cur = Math.min(N - 1, Math.max(0, Math.floor((f - T0) / per))); const local = f - T0 - cur * per;
  const slide = cur > 0 ? t(local, 0, 12) : 1; const tapAt = per * 0.58; const tapped = local > tapAt;
  const PW = 430, PH = 740, SW = PW - 28, RH = 80;
  const screenTitle = (i: number) => (i === 0 ? s.app || "" : path[i - 1]);
  const Screen: React.FC<{ i: number }> = ({ i }) => {
    const isFin = fin && i === path.length; const target = ROWAT[i % ROWAT.length]; const ring = i === cur ? t(local, tapAt, tapAt + 14) : 0;
    return <div style={{ position: "absolute", inset: 0 }}>
      <div style={abs(0, 0, { width: SW, height: 96, display: "flex", alignItems: "center", gap: 10, padding: "24px 22px 0", boxSizing: "border-box" })}>
        {i > 0 ? <Icon n="back" s={28} c={MUT} /> : null}
        <div style={{ ...enT(650), fontSize: i === 0 ? 34 : 24, color: INK, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>{screenTitle(i)}</div>
      </div>
      {!isFin ? Array.from({ length: 7 }, (_, r) => { const hit = r === target;
        return <div key={r} style={abs(14, 110 + r * RH, { width: SW - 28, height: RH - 10, borderRadius: 18, boxSizing: "border-box", padding: "0 18px", display: "flex", alignItems: "center", gap: 14,
          background: hit && i === cur && tapped ? "rgba(255,90,31,.18)" : hit ? "#1f1f24" : "transparent", border: hit ? `1.5px solid ${i === cur && tapped ? ACC : "#34343a"}` : "1px solid transparent" })}>
          <div style={{ width: 34, height: 34, borderRadius: 10, background: hit ? ACC : "#26262b", flexShrink: 0 }} />
          {hit ? <div style={{ ...enT(600), fontSize: path[i].length > 24 ? 20 : 24, lineHeight: 1.15, color: INK }}>{path[i]}</div>
            : <div style={{ height: 12, width: `${FILL[(r + i) % 7] * 100}%`, borderRadius: 6, background: "#2c2c31" }} />}
          {hit && ring > 0 && ring < 1 ? <div style={{ position: "absolute", left: "70%", top: "50%", width: 120 * ring, height: 120 * ring, marginLeft: -60 * ring, marginTop: -60 * ring, borderRadius: "50%", border: `3px solid ${ACC}`, opacity: 1 - ring }} /> : null}
        </div>; })
        : <FinalCtl s={s} active={i === cur} local={local} tapAt={tapAt} sw={SW} />}
    </div>;
  };
  return <>
    <Panel x={325} y={474} w={PW} h={PH} d={0} rx={4} ry={-8} style={{ borderRadius: 58, background: "linear-gradient(180deg,#1d1d21,#0d0d0f)" }}>
      <div style={{ position: "absolute", inset: 14, borderRadius: 46, overflow: "hidden", background: "#0B0B0D" }}>
        {cur > 0 ? <div style={{ position: "absolute", inset: 0, transform: `translateX(${-slide * 40}%)`, opacity: 1 - slide }}><Screen i={cur - 1} /></div> : null}
        <div style={{ position: "absolute", inset: 0, transform: `translateX(${(1 - slide) * 100}%)` }}><Screen i={cur} /></div>
      </div>
    </Panel>
    <div style={abs(86, 520, { display: "flex", flexDirection: "column", gap: 18 })}>
      {Array.from({ length: N }, (_, i) => <div key={i} style={{ width: 54, height: 54, borderRadius: 27, display: "grid", placeItems: "center", ...bnT(700), fontSize: 26,
        background: i < cur ? ACC : "transparent", color: i < cur ? "#120A06" : i === cur ? ACC : "#55534F", border: `2px solid ${i <= cur ? ACC : "#2e2e34"}` }}>{i < cur ? <Icon n="check" s={26} c="#120A06" w={3} /> : bn(i + 1)}</div>)}
    </div>
  </>;
};
const FinalCtl: React.FC<{ s: Scene; active: boolean; local: number; tapAt: number; sw: number }> = ({ s, active, local, tapAt, sw }) => {
  const fin = s.final!; const done = active && local > tapAt; const ring = active ? t(local, tapAt, tapAt + 14) : 0;
  const Ring = () => (ring > 0 && ring < 1 ? <div style={{ position: "absolute", left: "50%", top: "50%", width: 140 * ring, height: 140 * ring, marginLeft: -70 * ring, marginTop: -70 * ring, borderRadius: "50%", border: `3px solid ${ACC}`, opacity: 1 - ring }} /> : null);
  if (fin.kind === "button") return <>
    <div style={abs(22, 130, { width: sw - 44 })}>{[0.9, 0.7, 0.8, 0.5].map((w, i) => <div key={i} style={{ height: 12, width: `${w * 100}%`, borderRadius: 6, background: "#25252a", marginBottom: 16 }} />)}</div>
    <div style={abs(22, 330, { width: sw - 44, height: 86, borderRadius: 43, display: "grid", placeItems: "center", position: "absolute", background: done ? "#1f1f24" : ACC, border: done ? `1.5px solid ${ACC}` : "none",
      ...enT(700), fontSize: (fin.label || "").length > 18 ? 22 : 28, color: done ? ACC : "#120A06", transform: `scale(${active && Math.abs(local - tapAt) < 4 ? 0.94 : 1})` })}>
      {done ? <div style={{ display: "flex", alignItems: "center", gap: 10 }}><Icon n="check" s={28} c={ACC} w={3} />{fin.label}</div> : fin.label}<Ring /></div>
  </>;
  if (fin.kind === "toggle") { const on = done ? !!fin.to : !fin.to;
    return <div style={abs(14, 130, { width: sw - 28, height: 110, borderRadius: 20, boxSizing: "border-box", padding: "0 20px", display: "flex", alignItems: "center", gap: 14, background: "#1f1f24", border: `1.5px solid ${done ? ACC : "#34343a"}` })}>
      <div style={{ ...enT(600), fontSize: 22, lineHeight: 1.2, color: INK, flex: 1 }}>{fin.label}</div>
      <div style={{ width: 76, height: 44, borderRadius: 22, background: on ? ACC : "#3a3a40", position: "relative", flexShrink: 0 }}>
        <div style={{ position: "absolute", top: 5, left: on ? 37 : 5, width: 34, height: 34, borderRadius: 17, background: INK }} /><Ring /></div>
    </div>; }
  const sel = done ? fin.pick ?? 0 : fin.from ?? 0;
  return <div style={abs(14, 120, { width: sw - 28 })}>
    {(fin.options || []).map((o, i) => <div key={i} style={{ height: 92, marginBottom: 10, borderRadius: 18, boxSizing: "border-box", padding: "0 18px", display: "flex", alignItems: "center", gap: 16, position: "relative",
      background: i === sel ? "rgba(255,90,31,.14)" : "#17171a", border: `1.5px solid ${i === sel ? ACC : "#2a2a2f"}` }}>
      <div style={{ width: 30, height: 30, borderRadius: 15, border: `3px solid ${i === sel ? ACC : "#55534F"}`, display: "grid", placeItems: "center", flexShrink: 0 }}>{i === sel ? <div style={{ width: 14, height: 14, borderRadius: 7, background: ACC }} /> : null}</div>
      <div style={{ ...enT(600), fontSize: 21, lineHeight: 1.2, color: i === sel ? INK : MUT }}>{o}</div>
      {i === fin.pick ? <Ring /> : null}
    </div>)}
  </div>;
};

// checklist rows landing one by one
const ListArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame(); const it = (s.items || []) as string[][]; const gap = spread(s, it.length, 16, 50);
  const RH = it.length > 3 ? 150 : 180;
  return <Panel x={70} y={490} w={940} h={RH * it.length + 60} d={0} ry={-5}>
    {it.map(([ic, l], i) => { const d = 16 + i * gap; const p = t(f, d, d + 20); const done = f > d + gap * 0.7;
      return <div key={i} style={abs(36, 30 + i * RH, { width: 868, height: RH - 20, display: "flex", alignItems: "center", gap: 26, opacity: 0.15 + 0.85 * p, transform: `translateX(${(1 - p) * -40}px)`,
        borderBottom: i < it.length - 1 ? `1px solid ${LINE}` : "none" })}>
        <div style={{ width: 84, height: 84, borderRadius: 22, display: "grid", placeItems: "center", background: done ? ACC : "#232327", flexShrink: 0 }}><Icon n={ic} s={42} c={done ? "#120A06" : INK} /></div>
        <div style={{ ...bnT(650), fontSize: 40, lineHeight: 1.22, color: INK, flex: 1 }}>{l}</div>
        <div style={{ width: 52, height: 52, borderRadius: 26, border: `2.5px solid ${done ? ACC : "#34343a"}`, display: "grid", placeItems: "center", flexShrink: 0 }}>{done ? <Icon n="check" s={30} c={ACC} w={3} /> : null}</div>
      </div>; })}
  </Panel>;
};

// a centre with a ring of things around it; flag 1 = exposed/seen (orange), 0 = hidden (grey, locked)
const RadialArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame(); const ring = s.ring || []; const n = ring.length; const cx = 540, cy = 840, R = 300;
  const gap = spread(s, n, 24, 70); const pc = t(f, 0, 24);
  const pts = ring.map((_, i) => { const a = -Math.PI / 2 + (i * 2 * Math.PI) / n; return { x: cx + Math.cos(a) * R * 1.12, y: cy + Math.sin(a) * R }; });
  return <>
    <svg width="1080" height="1920" style={abs(0, 0)}>
      <circle cx={cx} cy={cy} r={R} fill="none" stroke="rgba(255,255,255,.06)" strokeWidth="2" strokeDasharray="4 10" />
      {pts.map((q, i) => { const d = 24 + i * gap; const p = t(f, d, d + 18); const on = ring[i][2] !== 0;
        return <line key={i} x1={cx} y1={cy} x2={cx + (q.x - cx) * p} y2={cy + (q.y - cy) * p} stroke={on ? "rgba(255,90,31,.55)" : "#2e2e34"} strokeWidth="2.5" strokeDasharray={on ? "none" : "6 8"} />; })}
    </svg>
    <div style={abs(cx - 150, cy - 150, { width: 300, height: 300, borderRadius: 150, display: "grid", placeItems: "center", textAlign: "center", padding: 30, boxSizing: "border-box",
      background: "radial-gradient(circle at 50% 35%, #2A150C, #120a07)", border: `2px solid ${ACC}`, boxShadow: `0 0 ${60 + Math.sin(f / 12) * 20}px rgba(255,90,31,.3)`, opacity: pc, transform: `scale(${0.8 + 0.2 * pc})`,
      ...bnT(700), fontSize: 40, lineHeight: 1.15, color: INK })}>{s.center}</div>
    {ring.map(([ic, l, flag], i) => { const d = 24 + i * gap; const p = t(f, d, d + 18); const on = flag !== 0; const q = pts[i];
      return <div key={i} style={abs(q.x - 150, q.y - 44, { width: 300, height: 88, display: "flex", justifyContent: "center", opacity: p, transform: `scale(${0.8 + 0.2 * p})` })}>
        <div style={{ display: "flex", alignItems: "center", gap: 12, padding: "0 22px", height: 88, borderRadius: 44, background: on ? "#1f1410" : "#17171a", border: `1.5px solid ${on ? ACC : "#2e2e34"}`, boxShadow: "0 20px 50px rgba(0,0,0,.6)" }}>
          <Icon n={on ? String(ic) : "lock"} s={32} c={on ? ACC : "#55534F"} />
          <div style={{ ...bnT(650), fontSize: 30, color: on ? INK : "#6a6863", whiteSpace: "nowrap", textDecoration: on ? "none" : "line-through" }}>{l}</div>
        </div>
      </div>; })}
  </>;
};

// stacked headline cards (news / options)
const CardsArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame(); const cs = s.cards || []; const gap = spread(s, cs.length, 12, 60); const H = cs.length > 2 ? 200 : 260;
  return <>{cs.map(([tag, txt], i) => { const d = 12 + i * gap;
    return <Panel key={i} x={80} y={490 + i * (H + 30)} w={920} h={H} d={d} ry={i % 2 ? 6 : -6} seed={i} accent={i === cs.length - 1}>
      <div style={abs(40, 30, { display: "flex", alignItems: "center", gap: 12 })}><div style={{ width: 10, height: 10, borderRadius: 5, background: ACC }} /><div style={{ ...bnT(650), fontSize: 26, color: ACC }}>{tag}</div></div>
      <div style={abs(40, 78, { right: 40, ...bnT(650), fontSize: H > 220 ? 46 : 40, lineHeight: 1.22, color: INK })}>{txt}</div>
    </Panel>; })}</>;
};

// a real photograph (Wikimedia Commons) in a tall card with a slow push-in, one big highlight and the credit
const PhotoArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame(); const k = t(f, 0, s.frames); const pb = t(f, 18, 40);
  return <Panel x={60} y={466} w={960} h={750} d={0} ry={-4} style={{ overflow: "hidden", padding: 0 }}>
    <Img src={staticFile(s.img || "")} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover", objectPosition: s.pos || "50% 50%",
      transform: `scale(${1.06 + 0.12 * k}) translate(${(k - 0.5) * -18}px, ${(k - 0.5) * -10}px)`, filter: "saturate(1.08) contrast(1.04)" }} />
    <div style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg, rgba(8,8,10,.15) 0%, rgba(8,8,10,0) 40%, rgba(8,8,10,.85) 100%)" }} />
    {s.big ? <div style={abs(40, 590, { right: 40, opacity: pb, transform: `translateY(${(1 - pb) * 30}px)` })}>
      <span style={{ ...bnT(700), fontSize: 64, lineHeight: 1.1, color: INK, background: ACC, padding: "6px 22px 10px", borderRadius: 16, boxDecorationBreak: "clone", WebkitBoxDecorationBreak: "clone" }}>{s.big}</span>
    </div> : null}
    {s.credit ? <div style={abs(24, 20, { right: 24, textAlign: "right", fontFamily: "InterV", fontWeight: 500, fontSize: 17, color: "rgba(255,255,255,.78)", textShadow: "0 1px 6px rgba(0,0,0,.8)" })}>{s.credit}</div> : null}
  </Panel>;
};

/* ---------- scene shell: zoom-through transition + slow camera push ---------- */
const Shell: React.FC<{ s: Scene; spec: Spec; idx: number }> = ({ s, spec, idx }) => {
  const f = useCurrentFrame();
  const inP = idx === 0 ? 1 : t(f, 0, 16); const out = t(f, s.frames - 10, s.frames);
  const push = interpolate(f, [0, s.frames], [1, 1.03]);
  return <AbsoluteFill>
    {s.n ? <div style={abs(0, 330, { width: 1040, textAlign: "right", ...enT(800), fontSize: 560, lineHeight: 1, color: "transparent", WebkitTextStroke: "2px rgba(255,255,255,.05)", letterSpacing: -20, opacity: inP * (1 - out) })}>{`0${s.n}`}</div> : null}
    <AbsoluteFill style={{ opacity: inP * (1 - out), transform: `scale(${(0.94 + 0.06 * inP) * push * (1 + 0.05 * out)})`, filter: `blur(${(1 - inP) * 14 + out * 12}px)`, transformOrigin: "50% 45%" }}>
      <Title s={s} />
      <Art s={s} spec={spec} />
    </AbsoluteFill>
    <Captions text={s.vo} frames={s.frames} />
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
  const gx = 70 + Math.sin(f / 160) * 12, gy = 30 + Math.cos(f / 200) * 8;
  return <AbsoluteFill style={{ background: BG, overflow: "hidden" }}>
    <AbsoluteFill style={{ background: `radial-gradient(55% 35% at ${gx}% ${gy}%, rgba(255,90,31,.16) 0%, transparent 70%), radial-gradient(60% 30% at 20% 75%, rgba(255,255,255,.04) 0%, transparent 70%)` }} />
    <AbsoluteFill style={{ backgroundImage: "radial-gradient(rgba(255,255,255,.05) 1.5px, transparent 1.5px)", backgroundSize: "40px 40px", WebkitMaskImage: "linear-gradient(180deg, transparent 5%, #000 30%, #000 60%, transparent 85%)" }} />
    <Loop durationInFrames={82 * 30}><Audio src={staticFile(`masumtech/${spec.id}/music.mp3`)} volume={0.022} /></Loop>
    {spec.scenes.map((s, i) => <Sequence key={i} from={starts[i]} durationInFrames={s.frames}>
      <Shell s={s} spec={spec} idx={i} />
      <Audio src={staticFile(s.src)} />
      {i > 0 ? <Audio src={staticFile(`masumtech/${spec.id}/whoosh.mp3`)} volume={0.1} /> : null}
    </Sequence>)}
    <Header spec={spec} cur={cur} prog={prog} />
    <AbsoluteFill style={{ backgroundImage: GRAIN, opacity: 0.05, mixBlendMode: "screen", pointerEvents: "none" }} />
    <AbsoluteFill style={{ background: BG, opacity: outro }} />
  </AbsoluteFill>;
};
