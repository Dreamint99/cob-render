// Kashimuddin Masum — vertical reel engine (1080x1920), "bold print" style:
// flat colour fields per scene, thick ink outlines, hard offset shadows, sticker cards, halftone + grain,
// kinetic Bangla type and one live diagram per scene. No avatar. Spec/VO: public/masumtech/<id>/props.json.
// NOTE: never call hooks inside conditional JSX — every diagram is its own component.
import React from "react";
import { AbsoluteFill, Audio, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing, delayRender, continueRender, Loop } from "remotion";

export type Scene = { kind: string; label: string; icon: string; title: string; vo: string; n?: number; big?: string; kick?: string; chips?: string[]; stat?: string[]; steps?: string[][]; src: string; frames: number };
export type Spec = { id: string; title: string; topic?: string; scenes: Scene[] };
export const reelTotal = (s: Spec) => s.scenes.reduce((a, x) => a + x.frames, 0);

const INK = "#111111", WH = "#ffffff";
const BG: Record<string, string> = { hook: "#FFD60A", why: "#2D5BFF", video: "#FF5A36", data: "#3DDC97", code: "#B79CFF", mega: "#FF7AB6", agent: "#FFD60A", plan: "#2D5BFF", cta: "#FF5A36" };
const H = "Hind", D = "Montserrat";
const fh = typeof document !== "undefined" ? delayRender("fonts") : 0;
if (typeof document !== "undefined") {
  Promise.all(([["Hind", "fonts/HindSiliguri-Bold.ttf", "700"], ["Hind", "fonts/HindSiliguri-SemiBold.ttf", "600"], ["Montserrat", "fonts/Montserrat.ttf", "100 900"]] as const).map(([n, f, w]) => {
    const ff = new FontFace(n, `url(${staticFile(f)})`, { weight: w });
    return ff.load().then(() => document.fonts.add(ff)).catch(() => {});
  })).then(() => continueRender(fh));
}
const bn = (s: number | string) => String(s).replace(/\d/g, (d) => "০১২৩৪৫৬৭৮৯"[+d]);
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.bezier(0.22, 1, 0.36, 1);
// hand-made "boil": every 3 frames each sticker shifts a hair, like stop-motion paper cut-outs
const rnd = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const boil = (f: number, seed: number) => { const k = Math.floor(f / 3) + seed * 17; return `translate(${(rnd(k) - 0.5) * 4}px, ${(rnd(k + 5) - 0.5) * 4}px) rotate(${(rnd(k + 9) - 0.5) * 0.8}deg)`; };
let SEED = 0;
const keyOf = (s: Scene) => (s.kind === "cta" ? "cta" : s.icon);

const useSp = (delay = 0, damping = 12, mass = 0.6) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  return spring({ frame: f - delay, fps, config: { damping, mass } });
};
const lin = (f: number, a: number, b: number, from = 0, to = 1) => interpolate(f, [a, b], [from, to], { ...cl, easing: ease });

// sticker card: ink border + hard shadow, pops in with a little rotation
const Card: React.FC<{ d?: number; rot?: number; bg?: string; style?: React.CSSProperties; children?: React.ReactNode; shadow?: number }> = ({ d = 0, rot = 0, bg = WH, style, children, shadow = 14 }) => {
  const p = useSp(d); const f = useCurrentFrame(); const seed = React.useMemo(() => ++SEED, []);
  return <div style={{ position: "absolute", background: bg, border: `7px solid ${INK}`, borderRadius: 30, boxShadow: `${shadow}px ${shadow}px 0 ${INK}`,
    transform: `scale(${0.4 + 0.6 * p}) rotate(${rot + (1 - p) * -10}deg) ${boil(f, seed)}`, opacity: Math.min(1, p * 1.6), ...style }}>{children}</div>;
};
const Chip: React.FC<{ d: number; t: string; bg?: string; rot?: number; style?: React.CSSProperties }> = ({ d, t, bg = WH, rot = 0, style }) => {
  const p = useSp(d, 10); const f = useCurrentFrame();
  return <div style={{ display: "inline-block", padding: "14px 30px", background: bg, border: `6px solid ${INK}`, borderRadius: 999, boxShadow: `7px 7px 0 ${INK}`,
    fontFamily: /[a-z]/i.test(t) ? D : H, fontWeight: 800, fontSize: 46, color: INK, transform: `translateY(${(1 - p) * 60}px) rotate(${rot}deg) ${boil(f, d + t.length)}`, opacity: p, ...style }}>{t}</div>;
};
const Count: React.FC<{ from: number; to: number; a: number; b: number; suffix?: string; dec?: number }> = ({ from, to, a, b, suffix = "", dec = 0 }) => {
  const f = useCurrentFrame(); const v = interpolate(f, [a, b], [from, to], { ...cl, easing: Easing.out(Easing.cubic) });
  return <>{bn(v.toFixed(dec))}{suffix}</>;
};
// big Bangla headline with ink outline + hard shadow, words drop in one by one
const Kinetic: React.FC<{ text: string; d?: number; size?: number; color?: string; top: number; left?: number; align?: "left" | "center" }> = ({ text, d = 0, size = 92, color = WH, top, left = 70, align = "left" }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  return <div style={{ position: "absolute", left, right: 70, top, textAlign: align, fontFamily: H, fontWeight: 700, fontSize: size, lineHeight: 1.12, color }}>
    {text.split(" ").map((w, i) => { const p = spring({ frame: f - d - i * 3, fps, config: { damping: 11, mass: 0.5 } });
      return <span key={i} style={{ display: "inline-block", marginRight: "0.25em", transform: `translateY(${(1 - p) * 70}px) rotate(${(1 - p) * 8}deg)`, opacity: Math.min(1, p * 2),
        WebkitTextStroke: color === WH ? `3px ${INK}` : undefined, textShadow: color === WH ? `6px 6px 0 ${INK}` : undefined }}>{w}</span>; })}
  </div>;
};

/* ---------- header: name lockup + "today we discuss" topic, always on ---------- */
const Header: React.FC<{ topic: string; cur: number; n: number; prog: number[] }> = ({ topic, cur, n, prog }) => {
  const f = useCurrentFrame();
  const inP = lin(f, 0, 14);
  return <>
    <div style={{ position: "absolute", left: 40, right: 40, top: 34, display: "flex", gap: 10 }}>
      {Array.from({ length: n }, (_, i) => <div key={i} style={{ flex: 1, height: 12, borderRadius: 6, background: "#11111133", border: `3px solid ${INK}`, overflow: "hidden" }}>
        <div style={{ height: "100%", width: `${(i < cur ? 1 : i === cur ? prog[i] : 0) * 100}%`, background: INK }} /></div>)}
    </div>
    <div style={{ position: "absolute", left: 40, top: 82, display: "flex", alignItems: "center", gap: 22, transform: `translateY(${(1 - inP) * -120}px)` }}>
      <div style={{ width: 118, height: 118, borderRadius: 30, background: INK, color: "#FFD60A", display: "grid", placeItems: "center", fontFamily: D, fontWeight: 900, fontSize: 52, border: `6px solid ${INK}`, boxShadow: `8px 8px 0 ${WH}` }}>KM</div>
      <div>
        <div style={{ fontFamily: D, fontWeight: 900, fontSize: 40, letterSpacing: 3, color: INK, lineHeight: 1 }}>KASHIMUDDIN MASUM</div>
        <div style={{ fontFamily: H, fontWeight: 700, fontSize: 58, color: INK, lineHeight: 1.15 }}>কাশিমুদ্দিন মাসুম</div>
      </div>
    </div>
    <div style={{ position: "absolute", left: 40, right: 40, top: 236, background: WH, border: `6px solid ${INK}`, borderRadius: 24, boxShadow: `9px 9px 0 ${INK}`, padding: "14px 26px",
      transform: `translateX(${(1 - lin(f, 6, 22)) * -1100}px)` }}>
      <div style={{ fontFamily: H, fontWeight: 600, fontSize: 32, color: "#555", lineHeight: 1.2 }}>আজকে আমরা আলোচনা করবো</div>
      <div style={{ fontFamily: H, fontWeight: 700, fontSize: 44, color: INK, lineHeight: 1.2 }}>{topic}</div>
    </div>
  </>;
};

/* ---------- captions: sticker box, current word on a yellow marker ---------- */
const Captions: React.FC<{ text: string; frames: number }> = ({ text, frames }) => {
  const f = useCurrentFrame();
  const w = text.split(/\s+/); const speak = Math.max(1, frames - 14);
  const wt = w.map((x) => x.length + 2); const tot = wt.reduce((a, b) => a + b, 0);
  let acc = 0; const at = wt.map((x) => { const s = acc; acc += x; return (s / tot) * speak; });
  let n = at.findIndex((_, i) => f < (at[i + 1] ?? Infinity)); if (n < 0) n = w.length - 1;
  const per = 4; const c0 = Math.floor(n / per) * per;
  const pop = spring({ frame: f - at[c0], fps: 30, config: { damping: 12, mass: 0.4 } });
  return <div style={{ position: "absolute", left: 60, right: 60, top: 1440, display: "flex", justifyContent: "center" }}>
    <div style={{ background: WH, border: `7px solid ${INK}`, borderRadius: 28, boxShadow: `12px 12px 0 ${INK}`, padding: "18px 30px", textAlign: "center",
      fontFamily: H, fontWeight: 700, fontSize: 66, lineHeight: 1.3, color: INK, transform: `scale(${0.92 + 0.08 * pop})` }}>
      {w.slice(c0, c0 + per).map((x, j) => { const i = c0 + j;
        return <span key={i} style={{ display: "inline-block", margin: "0 8px", padding: "0 10px", borderRadius: 12, background: i === n ? "#FFD60A" : "transparent", opacity: i <= n ? 1 : 0.35 }}>{x}</span>; })}
    </div>
  </div>;
};

/* ---------- scene title: big number slam or kicker, then the title sticker ---------- */
const Title: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame();
  const slam = s.n ? lin(f, 0, 16) : 1;
  const big = 1 + (1 - slam) * 1.8;
  const lineW = lin(f, 26, 44);
  return <>
    {s.n ? <div style={{ position: "absolute", left: 60, top: 420, width: 170, height: 170, borderRadius: 36, background: INK, color: "#FFD60A", display: "grid", placeItems: "center",
      fontFamily: H, fontWeight: 700, fontSize: 140, lineHeight: 1, transform: `translate(${(1 - slam) * 380}px, ${(1 - slam) * 380}px) scale(${big}) rotate(${(1 - slam) * -14}deg) ${boil(f, 3)}`, boxShadow: `10px 10px 0 ${WH}`, zIndex: 3 }}>
      <span style={{ marginTop: 16 }}>{bn(s.n)}</span></div> : null}
    <div style={{ position: "absolute", left: s.n ? 260 : 70, right: 60, top: 404, fontFamily: H, fontWeight: 700, fontSize: 34, color: INK, opacity: lin(f, 8, 18) }}>
      {s.n ? "নম্বর স্কিল" : s.kick}</div>
    <Kinetic text={s.title} d={s.n ? 14 : 4} left={s.n ? 260 : 70} size={s.n ? 64 : s.title.length > 26 ? 76 : 88} top={s.n ? 470 : 466} />
    <svg width="1080" height="120" style={{ position: "absolute", left: 0, top: s.n ? 612 : 640 }}>
      <path d={`M${s.n ? 262 : 72} 40 C 380 18, 560 58, 760 30 S 980 34, 1000 38`} fill="none" stroke={INK} strokeWidth="10" strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - lineW} />
    </svg>
  </>;
};

/* ---------- one diagram per scene ---------- */
const HookArt: React.FC = () => {
  const f = useCurrentFrame();
  const yr = Math.round(interpolate(f, [4, 34], [2024, 2027], cl));
  return <>
    <div style={{ position: "absolute", left: 0, right: 0, top: 640, textAlign: "center", fontFamily: H, fontWeight: 700, fontSize: 330, lineHeight: 1, color: WH, WebkitTextStroke: `8px ${INK}`, textShadow: `16px 16px 0 ${INK}`,
      transform: `scale(${1 + Math.sin(f / 9) * 0.01})` }}>{bn(yr)}</div>
    <div style={{ position: "absolute", left: 70, right: 70, top: 1040, display: "flex", justifyContent: "space-between" }}>
      {[5, 4, 3, 2, 1].map((k, i) => { const p = spring({ frame: f - 30 - i * 5, fps: 30, config: { damping: 10, mass: 0.5 } });
        return <div key={k} style={{ width: 160, height: 160, borderRadius: 30, background: [BG.video, BG.data, BG.code, BG.mega, WH][i], border: `7px solid ${INK}`, boxShadow: `9px 9px 0 ${INK}`,
          display: "grid", placeItems: "center", fontFamily: D, fontWeight: 900, fontSize: 90, color: INK, transform: `translateY(${(1 - p) * 200}px) rotate(${(i - 2) * 4 * p}deg)`, opacity: p }}>?</div>; })}
    </div>
    <Card d={50} rot={-8} bg={INK} style={{ right: 70, top: 600, padding: "14px 30px", zIndex: 2 }}><div style={{ fontFamily: H, fontWeight: 700, fontSize: 60, color: "#FFD60A" }}>৫টি স্কিল</div></Card>
  </>;
};

const WhyArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame();
  const a = lin(f, 20, 50), b = lin(f, 30, 75);
  return <>
    <Card d={10} style={{ left: 70, right: 70, top: 700, height: 520 }}>
      <div style={{ position: "absolute", left: 60, right: 60, bottom: 70, height: 360, display: "flex", alignItems: "flex-end", gap: 70 }}>
        {[["সাধারণ চাকরি", 0.58 * a, "#dddddd"], ["AI স্কিল চাওয়া চাকরি", 0.94 * b, BG.video]].map(([t, h, c], i) =>
          <div key={i} style={{ flex: 1, display: "flex", flexDirection: "column", alignItems: "center", height: "100%", justifyContent: "flex-end" }}>
            <div style={{ width: "100%", height: `${(h as number) * 100}%`, background: c as string, border: `6px solid ${INK}`, borderRadius: "18px 18px 0 0" }} />
          </div>)}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, bottom: 14, display: "flex", gap: 70, fontFamily: H, fontWeight: 700, fontSize: 32, color: INK, textAlign: "center" }}>
        <div style={{ flex: 1 }}>সাধারণ চাকরি</div><div style={{ flex: 1 }}>AI স্কিল চাওয়া চাকরি</div></div>
    </Card>
    <Card d={60} rot={6} bg="#FFD60A" style={{ right: 90, top: 650, padding: "10px 34px", zIndex: 2 }}>
      <div style={{ fontFamily: D, fontWeight: 900, fontSize: 110, color: INK, lineHeight: 1.05 }}>+<Count from={0} to={62} a={60} b={95} />%</div>
      <div style={{ fontFamily: H, fontWeight: 600, fontSize: 28, color: INK }}>বেশি বেতন অফার (PwC ২০২৬)</div>
    </Card>
  </>;
};

const VideoArt: React.FC = () => {
  const f = useCurrentFrame();
  const head = lin(f, 30, 200);
  const clips = [[0, 0.22, "#FFD60A"], [0.22, 0.4, "#2D5BFF"], [0.4, 0.62, "#3DDC97"], [0.62, 0.8, "#FF7AB6"], [0.8, 1, "#B79CFF"]] as const;
  const feed = (f * 4) % 560;
  return <>
    <Card d={8} rot={-4} bg={INK} style={{ left: 90, top: 690, width: 340, height: 560, borderRadius: 50, overflow: "hidden" }}>
      <div style={{ position: "absolute", inset: 16, borderRadius: 36, overflow: "hidden", background: "#222" }}>
        {[0, 1, 2].map((k) => <div key={k} style={{ position: "absolute", left: 0, right: 0, height: 560, top: k * 560 - feed, background: ["#FFD60A", "#2D5BFF", "#3DDC97"][k] }}>
          <div style={{ position: "absolute", left: 30, bottom: 90, width: 180, height: 22, borderRadius: 11, background: INK }} />
          <div style={{ position: "absolute", left: 30, bottom: 54, width: 120, height: 22, borderRadius: 11, background: "#1118" }} />
          <svg viewBox="0 0 24 24" width="70" height="70" style={{ position: "absolute", right: 24, bottom: 160, transform: `scale(${1 + Math.max(0, Math.sin(f / 6)) * 0.25})` }}><path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z" fill={WH} stroke={INK} strokeWidth="2" /></svg>
        </div>)}
      </div>
    </Card>
    <Card d={18} rot={2} style={{ left: 470, right: 70, top: 760, height: 330, padding: 26 }}>
      <div style={{ fontFamily: H, fontWeight: 700, fontSize: 34, color: INK, marginBottom: 16 }}>টাইমলাইন</div>
      {[0, 1].map((row) => <div key={row} style={{ position: "relative", height: 80, marginBottom: 18, background: "#eee", borderRadius: 14, border: `4px solid ${INK}` }}>
        {clips.map(([a, b, c], i) => { const p = lin(f, 26 + i * 8 + row * 20, 40 + i * 8 + row * 20);
          return <div key={i} style={{ position: "absolute", top: 6, bottom: 6, left: `${a * 100}%`, width: `${(b - a) * 100 - 1}%`, background: row ? "#ffffff" : c, border: `3px solid ${INK}`, borderRadius: 8, transform: `translateY(${(1 - p) * -90}px)`, opacity: p,
            backgroundImage: row ? "repeating-linear-gradient(90deg,#111 0 3px,transparent 3px 10px)" : undefined }} />; })}
      </div>)}
      <div style={{ position: "absolute", top: 70, bottom: 20, left: `calc(26px + ${head} * (100% - 52px))`, width: 6, background: "#FF5A36", boxShadow: `0 0 0 3px ${INK}` }} />
    </Card>
    <div style={{ position: "absolute", left: 470, right: 40, top: 1130, display: "flex", flexWrap: "wrap", gap: 16 }}>
      {["CapCut", "Premiere Pro", "Descript"].map((t, i) => <Chip key={t} d={60 + i * 8} t={t} rot={(i - 1) * 3} style={{ fontSize: 36, padding: "10px 22px" }} />)}
    </div>
  </>;
};

const DataArt: React.FC = () => {
  const f = useCurrentFrame();
  const vals = [42, 67, 38, 85, 59];
  return <>
    <Card d={8} rot={-2} style={{ left: 70, top: 700, width: 520, height: 420, padding: 20 }}>
      <div style={{ display: "grid", gridTemplateColumns: "repeat(4,1fr)", gap: 0, border: `4px solid ${INK}`, borderRadius: 10, overflow: "hidden" }}>
        {Array.from({ length: 24 }, (_, i) => { const r = Math.floor(i / 4), c = i % 4; const on = f > 20 + i * 3;
          return <div key={i} style={{ height: 60, borderRight: c < 3 ? `3px solid ${INK}` : "none", borderBottom: r < 5 ? `3px solid ${INK}` : "none", background: r === 0 ? "#3DDC97" : on ? "#fff" : "#f2f2f2",
            fontFamily: D, fontWeight: 800, fontSize: 26, display: "grid", placeItems: "center", color: INK }}>{r === 0 ? ["মাস", "সেল", "লাভ", "%"][c] : on ? bn((r * 37 + c * 13) % 90 + 10) : ""}</div>; })}
      </div>
    </Card>
    <Card d={30} rot={3} style={{ left: 560, right: 60, top: 760, height: 380, padding: 24 }}>
      <div style={{ position: "absolute", left: 24, right: 24, bottom: 24, top: 24, display: "flex", alignItems: "flex-end", gap: 14 }}>
        {vals.map((v, i) => <div key={i} style={{ flex: 1, height: `${v * lin(f, 60 + i * 6, 90 + i * 6)}%`, background: i === 3 ? "#FF5A36" : "#2D5BFF", border: `4px solid ${INK}`, borderRadius: "10px 10px 0 0" }} />)}
      </div>
    </Card>
    <Card d={100} rot={-5} bg="#FFD60A" style={{ left: 120, top: 1150, padding: "6px 30px", zIndex: 2 }}>
      <div style={{ fontFamily: H, fontWeight: 700, fontSize: 54, color: INK }}>
        <span style={{ position: "relative" }}>১ দিন<span style={{ position: "absolute", left: -6, right: -6, top: "52%", height: 8, background: "#FF5A36", transform: `scaleX(${lin(f, 115, 130)})`, transformOrigin: "left" }} /></span> → ১০ মিনিট</div>
    </Card>
  </>;
};

const CODE = ["<header>Masum Tech</header>", "<h1>আমার প্রথম সাইট</h1>", "<button>শুরু করুন</button>", "const ai = new Agent()", "ai.build('landing page')"];
const CodeArt: React.FC<{ s: Scene }> = () => {
  const f = useCurrentFrame();
  const chars = Math.floor(Math.max(0, f - 14) * 1.6);
  let left = chars;
  const site = useSp(150, 11);
  return <>
    <Card d={8} rot={-2} bg={INK} style={{ left: 70, right: 230, top: 690, height: 400, padding: 28 }}>
      <div style={{ display: "flex", gap: 12, marginBottom: 20 }}>{["#FF5A36", "#FFD60A", "#3DDC97"].map((c) => <div key={c} style={{ width: 26, height: 26, borderRadius: 13, background: c }} />)}</div>
      {CODE.map((l, i) => { const t = l.slice(0, Math.max(0, left)); left -= l.length;
        return <div key={i} style={{ fontFamily: "JetBrains Mono, Consolas, monospace", fontSize: 30, lineHeight: 1.6, color: i < 3 ? "#B79CFF" : "#3DDC97", whiteSpace: "pre" }}>{t}{left < 0 && left > -l.length - 1 && Math.floor(f / 8) % 2 ? "▌" : ""}</div>; })}
    </Card>
    <div style={{ position: "absolute", left: 420, right: 60, top: 930, height: 330, background: WH, border: `7px solid ${INK}`, borderRadius: 26, boxShadow: `14px 14px 0 ${INK}`,
      transform: `scale(${0.3 + 0.7 * site}) rotate(${4 - 4 * site}deg)`, opacity: site, overflow: "hidden", zIndex: 2 }}>
      <div style={{ height: 50, background: "#FFD60A", borderBottom: `5px solid ${INK}`, fontFamily: D, fontWeight: 900, fontSize: 24, padding: "10px 20px", color: INK }}>Masum Tech</div>
      <div style={{ padding: 22, fontFamily: H, fontWeight: 700, fontSize: 44, color: INK }}>আমার প্রথম সাইট</div>
      <div style={{ marginLeft: 22, display: "inline-block", background: "#FF5A36", border: `5px solid ${INK}`, borderRadius: 16, padding: "8px 26px", fontFamily: H, fontWeight: 700, fontSize: 34, color: WH, boxShadow: `6px 6px 0 ${INK}` }}>শুরু করুন</div>
    </div>
    <Card d={175} rot={-6} bg="#FFD60A" style={{ left: 80, top: 1120, padding: "6px 26px", zIndex: 3 }}>
      <div style={{ fontFamily: D, fontWeight: 900, fontSize: 84, color: INK, lineHeight: 1.05 }}><Count from={0} to={178} a={175} b={215} />%</div>
      <div style={{ fontFamily: H, fontWeight: 600, fontSize: 26, color: INK }}>বৃদ্ধি, AI ইন্টিগ্রেশন (Upwork)</div>
    </Card>
  </>;
};

const MegaArt: React.FC = () => {
  const f = useCurrentFrame();
  const likes = interpolate(f, [30, 220], [0, 12.4], cl);
  return <>
    <Card d={8} rot={-3} style={{ left: 90, top: 700, width: 520, height: 540, overflow: "hidden" }}>
      <div style={{ display: "flex", alignItems: "center", gap: 16, padding: 20 }}>
        <div style={{ width: 70, height: 70, borderRadius: 35, background: INK, color: "#FFD60A", display: "grid", placeItems: "center", fontFamily: D, fontWeight: 900, fontSize: 28 }}>KM</div>
        <div style={{ fontFamily: H, fontWeight: 700, fontSize: 34, color: INK }}>কাশিমুদ্দিন মাসুম</div></div>
      <div style={{ height: 290, margin: "0 20px", borderRadius: 18, border: `5px solid ${INK}`, background: "#FFD60A", display: "grid", placeItems: "center", fontFamily: H, fontWeight: 700, fontSize: 64, color: INK }}>নতুন ভিডিও</div>
      <div style={{ padding: "18px 24px", fontFamily: D, fontWeight: 900, fontSize: 44, color: INK }}>♥ {bn(likes.toFixed(1))}K</div>
    </Card>
    {Array.from({ length: 8 }, (_, i) => { const st = 40 + i * 22; const t = (f - st) / 50; if (t < 0 || t > 1) return null;
      return <svg key={i} viewBox="0 0 24 24" width="80" height="80" style={{ position: "absolute", left: 520 + (i % 3) * 60 + Math.sin(t * 6 + i) * 30, top: 1150 - t * 420, opacity: 1 - t, transform: `scale(${0.6 + t})` }}>
        <path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z" fill="#FF5A36" stroke={INK} strokeWidth="2" /></svg>; })}
    <Card d={40} rot={4} style={{ left: 640, right: 60, top: 740, height: 300, padding: 18 }}>
      <svg viewBox="0 0 300 220" style={{ width: "100%", height: "100%" }}>
        <path d="M10 200 L70 170 L120 180 L170 120 L220 100 L290 20" fill="none" stroke={INK} strokeWidth="12" strokeLinecap="round" strokeLinejoin="round" strokeDasharray="500" strokeDashoffset={500 * (1 - lin(f, 50, 120))} />
        <path d="M10 200 L70 170 L120 180 L170 120 L220 100 L290 20" fill="none" stroke="#FF7AB6" strokeWidth="5" strokeLinecap="round" strokeLinejoin="round" strokeDasharray="500" strokeDashoffset={500 * (1 - lin(f, 50, 120))} />
      </svg>
    </Card>
    <div style={{ position: "absolute", left: 640, right: 40, top: 1080, display: "flex", flexWrap: "wrap", gap: 14 }}>
      {["SEO", "কপিরাইটিং", "ব্র্যান্ড"].map((t, i) => <Chip key={t} d={80 + i * 8} t={t} rot={(i - 1) * 3} style={{ fontSize: 34, padding: "8px 20px" }} />)}
    </div>
  </>;
};

const NODES = [[180, 760, "ট্রিগার", "#FFD60A"], [540, 900, "AI", "#FF5A36"], [180, 1110, "ইমেইল", "#3DDC97"], [900, 760, "ক্লায়েন্ট", "#B79CFF"], [900, 1110, "রিপোর্ট", "#2D5BFF"]] as const;
const EDGES = [[0, 1], [1, 2], [1, 3], [1, 4]];
const AgentArt: React.FC = () => {
  const f = useCurrentFrame();
  return <>
    <svg width="1080" height="1920" style={{ position: "absolute", inset: 0 }}>
      {EDGES.map(([a, b], i) => { const p = lin(f, 20 + i * 10, 40 + i * 10); const [x1, y1] = NODES[a], [x2, y2] = NODES[b];
        return <line key={i} x1={x1} y1={y1} x2={x1 + (x2 - x1) * p} y2={y1 + (y2 - y1) * p} stroke={INK} strokeWidth="12" strokeLinecap="round" />; })}
      {EDGES.map(([a, b], i) => { const t = ((f - 60 - i * 9) / 36) % 1; if (f < 60 + i * 9) return null; const [x1, y1] = NODES[a], [x2, y2] = NODES[b];
        return <circle key={"d" + i} cx={x1 + (x2 - x1) * t} cy={y1 + (y2 - y1) * t} r="18" fill={WH} stroke={INK} strokeWidth="6" />; })}
    </svg>
    {NODES.map(([x, y, t, c], i) => { const p = spring({ frame: f - 10 - i * 7, fps: 30, config: { damping: 10, mass: 0.5 } }); const done = i > 1 && f > 110 + i * 12;
      return <div key={i} style={{ position: "absolute", left: x - (i === 1 ? 120 : 140), top: y - (i === 1 ? 120 : 62), width: i === 1 ? 240 : 280, height: i === 1 ? 240 : 124, borderRadius: i === 1 ? 120 : 28,
        background: c, border: `7px solid ${INK}`, boxShadow: `10px 10px 0 ${INK}`, display: "grid", placeItems: "center", fontFamily: i === 1 ? D : H, fontWeight: 900, fontSize: i === 1 ? 92 : 46, color: INK,
        transform: `scale(${p * (i === 1 ? 1 + Math.sin(f / 7) * 0.03 : 1)})` }}>{t}
        {done ? <div style={{ position: "absolute", right: -22, top: -22, width: 60, height: 60, borderRadius: 30, background: WH, border: `5px solid ${INK}`, display: "grid", placeItems: "center", fontSize: 36, fontFamily: D }}>✓</div> : null}
      </div>; })}
    <div style={{ position: "absolute", left: 60, right: 60, top: 1220, display: "flex", justifyContent: "center", gap: 16 }}>
      {["n8n", "Make", "Zapier"].map((t, i) => <Chip key={t} d={70 + i * 8} t={t} rot={(i - 1) * 3} style={{ fontSize: 34, padding: "6px 22px" }} />)}
    </div>
  </>;
};

const PlanArt: React.FC<{ s: Scene }> = ({ s }) => {
  const f = useCurrentFrame();
  const p = lin(f, 10, 120); const R = 150, Cc = 2 * Math.PI * R;
  return <>
    <Card d={4} style={{ left: 70, top: 700, width: 420, height: 420, borderRadius: 210 }}>
      <svg viewBox="0 0 400 400" style={{ position: "absolute", inset: 0 }}>
        <circle cx="200" cy="200" r={R} fill="none" stroke="#e6e6e6" strokeWidth="44" />
        <circle cx="200" cy="200" r={R} fill="none" stroke="#FF5A36" strokeWidth="44" strokeDasharray={Cc} strokeDashoffset={Cc * (1 - p)} transform="rotate(-90 200 200)" />
      </svg>
      <div style={{ position: "absolute", inset: 0, display: "grid", placeItems: "center", textAlign: "center", fontFamily: H, fontWeight: 700, color: INK }}>
        <div><div style={{ fontSize: 120, lineHeight: 1 }}><Count from={0} to={90} a={10} b={120} /></div><div style={{ fontSize: 40 }}>দিন</div></div></div>
    </Card>
    {(s.steps || []).map((x, i) => <Card key={i} d={30 + i * 22} rot={(i - 1) * 3} bg={["#FFD60A", WH, "#3DDC97"][i]} style={{ left: 530, right: 60, top: 700 + i * 150, padding: "16px 24px" }}>
      <div style={{ fontFamily: H, fontWeight: 700, fontSize: 44, color: INK, lineHeight: 1.1 }}>{bn(x[0])}</div>
      <div style={{ fontFamily: H, fontWeight: 600, fontSize: 32, color: INK, lineHeight: 1.2 }}>{x[1]}</div></Card>)}
  </>;
};

const CtaArt: React.FC = () => {
  const f = useCurrentFrame();
  const press = f > 150 && f < 162 ? 0.9 : 1;
  const followed = f >= 156;
  return <>
    <Card d={6} rot={-3} style={{ left: 80, right: 80, top: 720, padding: "26px 34px" }}>
      <div style={{ fontFamily: H, fontWeight: 700, fontSize: 46, color: INK }}>কমেন্টে লিখুন</div>
      <div style={{ display: "flex", gap: 18, marginTop: 18 }}>
        {[5, 4, 3, 2, 1].map((k, i) => { const p = spring({ frame: f - 30 - i * 10, fps: 30, config: { damping: 9, mass: 0.5 } });
          return <div key={k} style={{ flex: 1, height: 130, borderRadius: 24, background: [BG.video, BG.data, BG.code, BG.mega, "#FFD60A"][i], border: `6px solid ${INK}`, boxShadow: `7px 7px 0 ${INK}`,
            display: "grid", placeItems: "center", fontFamily: H, fontWeight: 700, fontSize: 90, color: INK, transform: `scale(${p})` }}><span style={{ marginTop: 12 }}>{bn(k)}</span></div>; })}
      </div>
    </Card>
    <div style={{ position: "absolute", left: 0, right: 0, top: 1110, display: "flex", justifyContent: "center", opacity: lin(f, 90, 105) }}>
      <div style={{ background: followed ? INK : "#FFD60A", color: followed ? "#FFD60A" : INK, border: `7px solid ${INK}`, borderRadius: 999, boxShadow: `10px 10px 0 ${INK}`, padding: "18px 60px",
        fontFamily: H, fontWeight: 700, fontSize: 60, transform: `scale(${press})` }}>{followed ? "✓ ফলো করা হয়েছে" : "+ ফলো করুন"}</div>
    </div>
  </>;
};

const Art: React.FC<{ s: Scene }> = ({ s }) => {
  const k = keyOf(s);
  if (k === "hook") return <HookArt />;
  if (k === "why") return <WhyArt s={s} />;
  if (k === "video") return <VideoArt />;
  if (k === "data") return <DataArt />;
  if (k === "code") return <CodeArt s={s} />;
  if (k === "mega") return <MegaArt />;
  if (k === "agent") return <AgentArt />;
  if (k === "plan") return <PlanArt s={s} />;
  return <CtaArt />;
};

/* ---------- background: colour field, halftone, grain; hard colour wipe between scenes ---------- */
const GRAIN = `url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")`;
const Field: React.FC<{ s: Scene; idx: number }> = ({ s, idx }) => {
  const f = useCurrentFrame();
  const wipe = idx === 0 ? 1 : lin(f, 0, 12);
  const c = BG[keyOf(s)];
  return <AbsoluteFill style={{ clipPath: `polygon(0 0, ${wipe * 140}% 0, ${wipe * 140 - 40}% 100%, 0 100%)` }}>
    <AbsoluteFill style={{ background: c }} />
    <AbsoluteFill style={{ backgroundImage: "radial-gradient(#00000030 3px, transparent 3.6px)", backgroundSize: "26px 26px", backgroundPosition: `${f * 0.4}px ${f * 0.4}px`,
      WebkitMaskImage: "radial-gradient(130% 70% at 100% 100%, #000 0%, transparent 60%)" }} />
    <div style={{ position: "absolute", right: -140, top: 560, width: 520, height: 520, borderRadius: 260, border: `7px solid ${INK}`, opacity: 0.18, transform: `rotate(${f}deg)` }} />
    <AbsoluteFill style={{ backgroundImage: GRAIN, opacity: 0.22, mixBlendMode: "multiply" }} />
  </AbsoluteFill>;
};

export const Reel: React.FC<{ spec: Spec }> = ({ spec }) => {
  const f = useCurrentFrame(); const { durationInFrames } = useVideoConfig();
  const starts: number[] = []; let acc = 0; for (const s of spec.scenes) { starts.push(acc); acc += s.frames; }
  const cur = Math.max(0, starts.findIndex((st, i) => f < st + spec.scenes[i].frames));
  const prog = spec.scenes.map((s, i) => Math.min(1, Math.max(0, (f - starts[i]) / s.frames)));
  const outro = lin(f, durationInFrames - 18, durationInFrames - 1);
  return <AbsoluteFill style={{ background: INK, overflow: "hidden" }}>
    <Loop durationInFrames={82 * 30}><Audio src={staticFile(`masumtech/${spec.id}/music.mp3`)} volume={0.08} /></Loop>
    {spec.scenes.map((s, i) => <Sequence key={i} from={starts[i]} durationInFrames={s.frames + (i < spec.scenes.length - 1 ? 12 : 0)} layout="none">
      <Sequence durationInFrames={s.frames + (i < spec.scenes.length - 1 ? 12 : 0)}><Field s={s} idx={i} /></Sequence>
    </Sequence>)}
    {spec.scenes.map((s, i) => <Sequence key={"c" + i} from={starts[i]} durationInFrames={s.frames}>
      <Title s={s} />
      <AbsoluteFill style={{ transform: "translateY(70px)" }}><Art s={s} /></AbsoluteFill>
      <Captions text={s.vo} frames={s.frames} />
      <Audio src={staticFile(s.src)} />
      {i > 0 ? <Audio src={staticFile(`masumtech/${spec.id}/whoosh.mp3`)} volume={0.3} /> : null}
    </Sequence>)}
    <Header topic={spec.topic || spec.title} cur={cur} n={spec.scenes.length} prog={prog} />
    <AbsoluteFill style={{ background: INK, opacity: outro }} />
  </AbsoluteFill>;
};
