// AI University — 2-minute cinematic brand TVC "শেখার দরজা সবার জন্য খোলা" (script: ai-university/educator/work/_site/tvc-grok.md).
// One engine, three outputs: AIU-TVC-120 (16:9, 17 shots), AIU-TVC-60 (16:9, 12 shots), AIU-TVC-Reel (9:16, the 60 s cut).
// Each shot uses the owner's Grok 3D shot public/aiutvc/grok/sNN.mp4 when work/tvc/prep.py found it (avail.json), otherwise a
// fallback: an existing Grok b-roll clip (public/aiutvc/broll) or a pure motion-graphics scene (gate, golden door, map).
// Audio: ElevenLabs — VO Maksud eleven_v3 (public/aiutvc/vo), music_v1 score per cut, sound effects. No prices anywhere.
import React from "react";
import { AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing, continueRender, delayRender } from "remotion";
import MAP from "../aiu3/bdmap.json";
import DOTS from "./dots.json";
import AVAIL from "./avail.json";
import VOD from "./vodur.json";

export const FPS = 30;
const A = (p: string) => staticFile("aiutvc/" + p);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.bezier(0.16, 1, 0.3, 1);
const inOut = Easing.bezier(0.65, 0, 0.35, 1);
const BN = "Anek", EN = "Montserrat";
const C = { navy: "#011835", deep: "#020B1E", blue: "#0050ED", sky: "#5B9BFF", ice: "#CFE0FF", gold: "#F5B942", gold2: "#FFD978", warm: "#FFB35C" };
const avail = AVAIL as { grok: Record<string, number>; broll: Record<string, number> };
const vod = VOD as Record<string, number>;

// ---------- fonts (render waits for them) ----------
const FONTS: [string, string][] = [["Anek", "fonts/AnekBangla.ttf"], ["Montserrat", "fonts/Montserrat.ttf"], ["NotoKR", "fonts/NotoSansKR.ttf"], ["NotoJP", "fonts/NotoSansJP.ttf"], ["NotoAR", "fonts/NotoNaskhArabic.ttf"]];
const useFonts = () => {
  const [h] = React.useState(() => delayRender("fonts"));
  React.useEffect(() => {
    Promise.all(FONTS.map(([n, u]) => new FontFace(n, `url(${staticFile(u)})`, { weight: "100 900" }).load().then((f) => { document.fonts.add(f); }).catch(() => {}))).then(() => continueRender(h));
  }, [h]);
};

// ---------- cuts ----------
type Tin = "cut" | "fade" | "zoom" | "flash" | "black";
type ShotDef = { id: string; len: number; vo?: [string, number][]; tin?: Tin; k?: number };
export const CUTS: Record<string, ShotDef[]> = {
  "120": [
    { id: "s01", len: 7.5, vo: [["s01", 2.2]], tin: "black" },
    { id: "s02", len: 5.5, vo: [["s02", 0.4]], tin: "fade" },
    { id: "s03", len: 6.5, vo: [["s03", 0.8]], tin: "fade" },
    { id: "s04", len: 6, vo: [["s04", 1.4]], tin: "cut" },
    { id: "s05", len: 6.5, vo: [["s05", 1.6]], tin: "black" },
    { id: "s06", len: 9, vo: [["s06", 4.6]], tin: "flash", k: 1 },
    { id: "s07", len: 6, vo: [["s07", 0.6]], tin: "zoom" },
    { id: "s08", len: 8, vo: [["s08", 0.5]], tin: "zoom" },
    { id: "s09", len: 5, vo: [["s09", 0.4]], tin: "cut" },
    { id: "s10", len: 7, vo: [["s10", 0.5]], tin: "zoom" },
    { id: "s11", len: 9.5, vo: [["s11", 0.6]], tin: "zoom" },
    { id: "s12", len: 7.5, vo: [["s12", 0.6]], tin: "fade" },
    { id: "s13", len: 8, vo: [["s13", 1.0]], tin: "zoom" },
    { id: "s14", len: 5, vo: [["s14", 1.2]], tin: "flash" },
    { id: "s15", len: 5, vo: [["s15", 0.4]], tin: "fade" },
    { id: "s16", len: 8, vo: [["s16", 1.6]], tin: "fade" },
    { id: "s17", len: 10, vo: [["s17", 4.2]], tin: "fade", k: 1 },
  ],
  "60": [
    { id: "s01", len: 5.5, vo: [["s01", 1.4]], tin: "black" },
    { id: "s02", len: 3.5, vo: [["s02", 0.2]], tin: "fade" },
    { id: "s04", len: 4.5, vo: [["s04", 0.6]], tin: "cut" },
    { id: "s05", len: 4, vo: [["s05", 0.6]], tin: "black" },
    { id: "s06", len: 6.5, vo: [["s06", 2.9]], tin: "flash", k: 0.62 },
    { id: "s07", len: 3.5, vo: [["s07", 0.25]], tin: "zoom" },
    { id: "s08", len: 6.5, vo: [["s08", 0.3]], tin: "zoom" },
    { id: "s10", len: 6, vo: [["s10", 0.3]], tin: "zoom" },
    { id: "s11", len: 6.5, vo: [["s11", 0.3]], tin: "zoom" },
    { id: "s14", len: 4.5, vo: [["s14", 0.3], ["s15", 2.1]], tin: "flash" },
    { id: "s16", len: 3.5, vo: [["s16", 0.4]], tin: "fade" },
    { id: "s17", len: 5.5, vo: [["s17", 2.1]], tin: "fade", k: 0.55 },
  ],
};
const MUSIC: Record<string, string> = { "120": "music/tvc120.mp3", "60": "music/tvc60.mp3" };
export const totalFrames = (cut: string) => Math.round(CUTS[cut].reduce((a, s) => a + s.len, 0) * FPS);
const timeline = (cut: string) => {
  let t = 0;
  return CUTS[cut].map((s, i) => { const from = Math.round(t * FPS); t += s.len; return { ...s, from, frames: Math.round(t * FPS) - from, next: CUTS[cut][i + 1]?.tin }; });
};

// ---------- helpers ----------
const ent = (f: number, d = 0, dur = 18) => interpolate(f, [d, d + dur], [0, 1], { ...clamp, easing: ease });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
type V = { v: boolean; W: number; H: number };
const useV = (): V => { const { width, height } = useVideoConfig(); return { v: height > width, W: width, H: height }; };

const Words: React.FC<{ f: number; d: number; text: string; gap?: number; style?: React.CSSProperties; color?: string }> = ({ f, d, text, gap = 4, style, color }) => (
  <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", columnGap: "0.27em", ...style }}>
    {text.split(" ").map((w, i) => {
      const p = ent(f, d + i * gap, 16);
      return <span key={i} style={{ display: "inline-block", opacity: p, transform: `translateY(${(1 - p) * 0.45}em)`, filter: `blur(${(1 - p) * 8}px)`, color }}>{w}</span>;
    })}
  </div>
);

// caption: elegant kinetic Bangla line, low centre
const Cap: React.FC<{ f: number; d: number; text: string; end: number; size?: number; lift?: number }> = ({ f, d, text, end, size, lift = 0 }) => {
  const { v, H } = useV();
  if (f < d - 2) return null;
  const out = interpolate(f, [end - 10, end], [1, 0], clamp);
  const line = ent(f, d + 6, 24);
  return (
    <div style={{ position: "absolute", left: v ? 50 : 160, right: v ? 50 : 160, bottom: (v ? 250 : 168) + lift, opacity: out, textAlign: "center" }}>
      <Words f={f} d={d} text={text} style={{ fontFamily: BN, fontWeight: 600, fontSize: size ?? (v ? 64 : 58), color: "#fff", lineHeight: 1.25, textShadow: "0 3px 24px rgba(0,0,0,.75), 0 1px 3px rgba(0,0,0,.6)" }} />
      <div style={{ margin: `${v ? 18 : 14}px auto 0`, height: 3, width: 140 * line, background: `linear-gradient(90deg, transparent, ${C.gold}, transparent)`, borderRadius: 3 }} />
    </div>
  );
};
// big statement in the middle
const Big: React.FC<{ f: number; d: number; lines: string[]; end: number; gold?: number; at?: "mid" | "top" | "low" }> = ({ f, d, lines, end, gold = -1, at = "mid" }) => {
  const { v } = useV();
  const out = interpolate(f, [end - 12, end], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ justifyContent: at === "mid" ? "center" : at === "top" ? "flex-start" : "flex-end", alignItems: "center", opacity: out, padding: v ? 60 : 160, paddingTop: at === "top" ? (v ? 300 : 120) : undefined, paddingBottom: at === "low" ? (v ? 300 : 150) : undefined }}>
      {lines.map((l, i) => (
        <Words key={i} f={f} d={d + i * 16} gap={5} text={l} color={i === gold ? C.gold2 : "#fff"} style={{ fontFamily: BN, fontWeight: 800, fontSize: v ? 112 : 128, lineHeight: 1.18, textShadow: "0 6px 40px rgba(0,0,0,.7)" }} />
      ))}
    </AbsoluteFill>
  );
};
// category label (কিডস / একাডেমি / ...)
const Badge: React.FC<{ f: number; d: number; text: string; sub?: string; end: number }> = ({ f, d, text, sub, end }) => {
  const { v } = useV();
  const p = spring({ frame: f - d, fps: FPS, config: { damping: 15, mass: 0.7 } });
  const out = interpolate(f, [end - 10, end], [1, 0], clamp);
  const s = v ? 1.15 : 1;
  return (
    <div style={{ position: "absolute", left: v ? 0 : 110, right: v ? 0 : undefined, top: v ? 170 : 104, display: "flex", flexDirection: "column", alignItems: v ? "center" : "flex-start", opacity: Math.min(1, p * 1.4) * out }}>
      <div style={{ display: "flex", alignItems: "center", gap: 16 * s, padding: `${12 * s}px ${30 * s}px ${12 * s}px ${22 * s}px`, borderRadius: 999, background: "rgba(1,24,53,.62)", border: `1.5px solid ${C.gold}88`, boxShadow: "0 10px 40px rgba(0,0,0,.35)", transform: `translateX(${(1 - p) * (v ? 0 : -60)}px) scale(${0.9 + 0.1 * p})` }}>
        <div style={{ width: 14 * s, height: 14 * s, borderRadius: 99, background: C.gold, boxShadow: `0 0 18px ${C.gold}` }} />
        <div style={{ fontFamily: BN, fontWeight: 700, fontSize: 46 * s, color: "#fff", lineHeight: 1.1 }}>{text}</div>
      </div>
      {sub && <div style={{ marginTop: 14, padding: `${8 * s}px ${22 * s}px`, borderRadius: 999, background: `${C.gold}`, color: C.navy, fontFamily: BN, fontWeight: 700, fontSize: 32 * s, opacity: ent(f, d + 50, 16), transform: `translateY(${(1 - ent(f, d + 50, 16)) * 16}px)` }}>{sub}</div>}
    </div>
  );
};

// ---------- film look ----------
const Grade: React.FC<{ night?: boolean }> = ({ night }) => (
  <>
    <AbsoluteFill style={{ background: night ? "linear-gradient(180deg, rgba(10,30,80,.35), rgba(0,10,30,.25))" : "linear-gradient(180deg, rgba(20,60,90,.16), rgba(255,150,60,.12))", mixBlendMode: "soft-light" }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, transparent 52%, rgba(0,0,0,.55) 100%)" }} />
  </>
);
const Grain: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ backgroundImage: `url(${A("grain.png")})`, backgroundPosition: `${Math.floor(rnd(f) * 256)}px ${Math.floor(rnd(f + 9) * 256)}px`, opacity: 0.06, mixBlendMode: "overlay" }} />;
};
const Leak: React.FC<{ f: number; at: number; dur?: number; color?: string }> = ({ f, at, dur = 28, color = C.warm }) => {
  const p = interpolate(f, [at, at + dur], [0, 1], clamp);
  if (p <= 0 || p >= 1) return null;
  const o = Math.sin(p * Math.PI);
  return <AbsoluteFill style={{ background: `radial-gradient(ellipse 60% 90% at ${-20 + p * 140}% 40%, ${color}cc, transparent 70%)`, mixBlendMode: "screen", opacity: o * 0.8 }} />;
};

// ---------- media ----------
const FALLBACK: Record<string, { clip?: string; from?: number; to?: number; pos?: string; night?: boolean }> = {
  s01: { clip: "v-farming", from: 0 }, s02: { clip: "v-hero-loop", from: 0, to: 2.95, pos: "35% 50%" }, s03: { clip: "v-govtjobs", from: 0, to: 3.9, night: true },
  s04: { clip: "v-admission", from: 1 }, s05: { clip: "v-hero-loop", from: 3.15, to: 5.0, pos: "30% 50%" }, s07: { clip: "v-kids", from: 0 },
  s08: { clip: "v-academy-loop", from: 0 }, s09: { clip: "v-admission", from: 3 }, s10: { clip: "v-english", from: 0 }, s11: { clip: "v-gds", from: 0 },
  s12: { clip: "v-cooking", from: 0 }, s14: { clip: "v-govtjobs", from: 4.15 }, s15: { clip: "v-reel-admission", from: 3.3 }, s16: { clip: "v-ielts", from: 0 },
};
const GPOS: Record<string, string> = { s02: "68% 50%", s04: "50% 50%", s05: "58% 50%", s07: "42% 50%", s08: "38% 50%", s09: "45% 50%", s10: "32% 50%", s11: "30% 50%", s12: "45% 50%", s14: "48% 50%", s15: "40% 50%" };
let GFROM: Record<string, number> = {};
const srcOf = (id: string): { src: string; dur: number; from: number; grok: boolean; pos?: string; night?: boolean } | null => {
  if (avail.grok[id]) return { src: `grok/${id}.mp4`, dur: avail.grok[id], from: GFROM[id] ?? 0, grok: true, pos: GPOS[id] };
  const fb = FALLBACK[id];
  if (!fb?.clip) return null;
  return { src: `broll/${fb.clip}.mp4`, dur: fb.to ?? avail.broll[fb.clip] ?? 8, from: fb.from ?? 0, grok: false, pos: fb.pos, night: fb.night };
};
// the shot's video, slowed down when the clip is shorter than the shot (cinematic slow motion), slow camera push
const Clip: React.FC<{ id: string; frames: number; f: number; push?: [number, number]; blur?: number; dim?: number }> = ({ id, frames, f, push = [1.0, 1.07], blur = 0, dim = 0 }) => {
  const { v, W, H } = useV();
  const s = srcOf(id);
  if (!s) return null;
  const avail = s.dur - s.from - 0.1;
  const rate = Math.max(0.28, Math.min(1, avail / (frames / FPS)));
  const sc = interpolate(f, [0, frames], push, { ...clamp, easing: inOut });
  const vert = s.src.includes("reel");
  const vid = (style: React.CSSProperties, extra = "") => (
    <OffthreadVideo src={A(s.src)} muted startFrom={Math.round(s.from * FPS)} playbackRate={rate} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: s.pos ?? "center", filter: `contrast(1.07) saturate(1.1) ${s.night ? "brightness(.75) saturate(.8) hue-rotate(-8deg)" : ""} ${extra}`, ...style }} />
  );
  // reel: blurred full-bleed copy + sharp 4:5 window; 16:9 with a vertical clip: same idea sideways
  if (v || vert) {
    const box = v ? { w: W, h: Math.round(W * 1.3) } : { w: Math.round(H * 0.5625), h: H };
    return (
      <AbsoluteFill style={{ overflow: "hidden" }}>
        <AbsoluteFill style={{ transform: `scale(${1.25})` }}>{vid({}, "blur(38px) brightness(.55)")}</AbsoluteFill>
        <div style={{ position: "absolute", left: (W - box.w) / 2, top: (H - box.h) / 2 - (v ? 60 : 0), width: box.w, height: box.h, overflow: "hidden", boxShadow: "0 30px 90px rgba(0,0,0,.6)", filter: blur ? `blur(${blur}px)` : undefined, opacity: 1 - dim }}>
          <AbsoluteFill style={{ transform: `scale(${sc})` }}>{vid({})}</AbsoluteFill>
          <Grade night={s.night} />
        </div>
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ transform: `scale(${sc})`, filter: blur ? `blur(${blur}px)` : undefined, opacity: 1 - dim }}>
      {vid({})}
      <Grade night={s.night} />
    </AbsoluteFill>
  );
};

// phone with a real screen (tall screenshot scrolls inside)
const Phone: React.FC<{ w: number; shot: string; scroll?: number; f: number; frames: number; glow?: string; style?: React.CSSProperties; imgH?: number }> = ({ w, shot, scroll = 0, f, frames, glow = C.sky, style, imgH }) => {
  const h = w * 2.12, b = w * 0.035;
  const sy = interpolate(f, [frames * 0.25, frames * 0.95], [0, scroll], { ...clamp, easing: inOut });
  return (
    <div style={{ width: w, height: h, padding: b, background: "linear-gradient(140deg, #2A3348, #0A0E18)", borderRadius: w * 0.14, boxShadow: `0 ${w * 0.08}px ${w * 0.2}px rgba(0,0,0,.6), 0 0 ${w * 0.35}px ${glow}55, 0 0 0 2px #ffffff22 inset`, position: "relative", ...style }}>
      <div style={{ width: "100%", height: "100%", borderRadius: w * 0.11, overflow: "hidden", position: "relative", background: "#0b1220" }}>
        <Img src={A(`shots/${shot}.jpg`)} style={{ width: "100%", height: imgH, objectFit: imgH ? "cover" : undefined, objectPosition: "top", display: "block", transform: `translateY(${-sy}px)` }} />
      </div>
      <div style={{ position: "absolute", top: b + w * 0.028, left: "50%", width: w * 0.26, height: w * 0.07, marginLeft: -w * 0.13, borderRadius: 99, background: "#000" }} />
    </div>
  );
};
const enterUp = (f: number, d: number) => { const p = spring({ frame: f - d, fps: FPS, config: { damping: 16, mass: 0.9 } }); return { opacity: Math.min(1, p * 1.5), transform: `translateY(${(1 - p) * 260}px) rotate(${(1 - p) * 6}deg)` }; };

// particles (fireflies / dust of light)
const Motes: React.FC<{ f: number; n?: number; color?: string; o?: number; cx?: number; cy?: number; spread?: number }> = ({ f, n = 40, color = C.gold2, o = 1, cx = 0.5, cy = 0.8, spread = 0.5 }) => {
  const { W, H } = useV();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {Array.from({ length: n }).map((_, i) => {
        const life = 90 + rnd(i) * 90, t = ((f + rnd(i + 3) * life) % life) / life;
        const x = (cx + (rnd(i + 7) - 0.5) * spread * 2) * W + Math.sin((f + i * 20) / 30) * 20;
        const y = cy * H - t * H * (0.4 + rnd(i + 11) * 0.5);
        const s = 3 + rnd(i + 5) * 7;
        return <div key={i} style={{ position: "absolute", left: x, top: y, width: s, height: s, borderRadius: 99, background: color, boxShadow: `0 0 ${s * 3}px ${color}`, opacity: Math.sin(t * Math.PI) * o }} />;
      })}
    </AbsoluteFill>
  );
};

// ---------- motion-graphics scenes ----------
// closed iron gate in the rain (s04 fallback / overlay)
const Gate: React.FC<{ f: number; frames: number }> = ({ f, frames }) => {
  const { W, H, v } = useV();
  const close = interpolate(f, [8, 30], [0, 1], { ...clamp, easing: Easing.bezier(0.5, 0, 0.9, 0.6) });
  const bump = f > 30 ? Math.sin((f - 30) * 0.9) * Math.exp(-(f - 30) / 6) * 14 : 0;
  const leafW = W / 2;
  const bars = v ? 6 : 9;
  const leaf = (side: 1 | -1) => (
    <div style={{ position: "absolute", top: 0, bottom: 0, width: leafW, left: side === -1 ? -leafW * (1 - close) + bump : W / 2 + leafW * (1 - close) - bump }}>
      {Array.from({ length: bars }).map((_, i) => (
        <div key={i} style={{ position: "absolute", top: 0, bottom: 0, left: (i + 0.5) * (leafW / bars) - 9, width: 18, background: "linear-gradient(90deg,#0b0e14,#4a5363 40%,#1a1f29)", boxShadow: "6px 0 18px rgba(0,0,0,.6)" }}>
          <div style={{ position: "absolute", top: -6, left: -6, width: 30, height: 40, background: "linear-gradient(#5a6373,#1a1f29)", clipPath: "polygon(50% 0,100% 60%,100% 100%,0 100%,0 60%)" }} />
        </div>
      ))}
      {[0.2, 0.78].map((y) => <div key={y} style={{ position: "absolute", left: 0, right: 0, top: y * H, height: 22, background: "linear-gradient(#4a5363,#141821)", boxShadow: "0 8px 20px rgba(0,0,0,.5)" }} />)}
    </div>
  );
  return (
    <AbsoluteFill>
      {leaf(-1)}{leaf(1)}
      <AbsoluteFill style={{ backgroundImage: "repeating-linear-gradient(100deg, rgba(200,220,255,.0) 0 18px, rgba(200,220,255,.16) 18px 19px, rgba(200,220,255,0) 19px 46px)", backgroundSize: "300px 300px", backgroundPosition: `${f * 6}px ${f * 38}px`, opacity: 0.8 }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(5,15,40,.35), rgba(5,15,40,.55))" }} />
    </AbsoluteFill>
  );
};

// golden doorway: closed → opens → camera flies through → logo (s06), or calm push-in → end card (s17)
const Door: React.FC<{ f: number; frames: number; k: number; mode: "reveal" | "end"; bgClip?: boolean }> = ({ f, frames, k, mode, bgClip }) => {
  const { W, H, v } = useV();
  const T = (s: number) => s * FPS * k;
  const open = interpolate(f, [T(0.7), T(2.4)], [0, 1], { ...clamp, easing: inOut });
  const fly = mode === "reveal" ? interpolate(f, [T(2.3), T(3.4)], [0, 1], { ...clamp, easing: Easing.bezier(0.7, 0, 0.9, 0.5) }) : interpolate(f, [0, frames], [0, 0.35], { ...clamp, easing: inOut });
  const dw = v ? 380 : 330, dh = dw * 1.75;
  const scale = 1 + fly * (mode === "reveal" ? 9 : 0.6);
  const rays = f * 0.25;
  const glow = mode === "end" ? 1 : 0.25 + 0.75 * open;
  return (
    <AbsoluteFill style={{ background: bgClip ? "transparent" : `radial-gradient(ellipse at 50% 55%, #0a2550 0%, ${C.deep} 70%)`, overflow: "hidden" }}>
      {!bgClip && <AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 62%, rgba(40,70,20,.35))" }} />}
      <AbsoluteFill style={{ transform: `scale(${scale})`, transformOrigin: "50% 52%" }}>
        {/* rays */}
        <AbsoluteFill style={{ opacity: glow, background: `conic-gradient(from ${rays}deg at 50% 52%, transparent 0deg, ${C.gold}22 8deg, transparent 18deg, ${C.gold2}1c 30deg, transparent 44deg, ${C.gold}22 60deg, transparent 75deg, ${C.gold2}18 95deg, transparent 110deg, ${C.gold}22 130deg, transparent 150deg, ${C.gold2}18 175deg, transparent 190deg, ${C.gold}22 215deg, transparent 230deg, ${C.gold2}1c 260deg, transparent 280deg, ${C.gold}22 305deg, transparent 325deg, ${C.gold2}18 345deg, transparent 360deg)`, maskImage: "radial-gradient(circle at 50% 52%, black 10%, transparent 60%)", WebkitMaskImage: "radial-gradient(circle at 50% 52%, black 10%, transparent 60%)" }} />
        <div style={{ position: "absolute", left: W / 2 - dw * 1.6, top: H * 0.52 - dh * 0.9, width: dw * 3.2, height: dh * 1.8, borderRadius: "50%", background: `radial-gradient(ellipse, ${C.gold}${mode === "end" ? "66" : "55"}, transparent 65%)`, opacity: glow }} />
        {/* doorway */}
        <div style={{ position: "absolute", left: W / 2 - dw / 2, top: H * 0.52 - dh / 2, width: dw, height: dh, perspective: 1400 }}>
          <div style={{ position: "absolute", inset: -18, borderRadius: `${dw / 2 + 18}px ${dw / 2 + 18}px 10px 10px`, border: `10px solid ${C.gold}`, boxShadow: `0 0 60px ${C.gold}, inset 0 0 40px ${C.gold}88` }} />
          <div style={{ position: "absolute", inset: 0, borderRadius: `${dw / 2}px ${dw / 2}px 4px 4px`, overflow: "hidden", background: `radial-gradient(ellipse at 50% 60%, #fff 0%, ${C.gold2} 35%, ${C.warm} 75%)` }}>
            {mode === "reveal" && [-1, 1].map((sd) => (
              <div key={sd} style={{ position: "absolute", top: 0, bottom: 0, width: "50%", left: sd === -1 ? 0 : "50%", transformOrigin: sd === -1 ? "left center" : "right center", transform: `rotateY(${sd * -open * 100}deg)`, background: "linear-gradient(90deg, #4a2c0c, #7a4a14 50%, #4a2c0c)", boxShadow: "inset 0 0 40px rgba(0,0,0,.6)", border: `3px solid ${C.gold}77` }}>
                <div style={{ position: "absolute", top: "50%", [sd === -1 ? "right" : "left"]: 18, width: 14, height: 14, borderRadius: 99, background: C.gold2 }} />
              </div>
            ))}
          </div>
        </div>
      </AbsoluteFill>
      <Motes f={f} n={50} o={0.4 + 0.6 * glow} cy={0.85} spread={0.35} />
    </AbsoluteFill>
  );
};
const Logo: React.FC<{ f: number; d: number; w: number; y?: number }> = ({ f, d, w, y = 0 }) => {
  const p = ent(f, d, 26);
  const sweep = interpolate(f, [d + 10, d + 40], [-30, 130], clamp);
  return (
    <div style={{ position: "relative", width: w, height: (w * 332) / 640, opacity: p, transform: `translateY(${y}px) scale(${0.88 + 0.12 * p})`, filter: `blur(${(1 - p) * 10}px) drop-shadow(0 0 30px rgba(91,155,255,.35))` }}>
      <Img src={A("logo-dark.png")} style={{ width: "100%", height: "100%" }} />
      <div style={{ position: "absolute", inset: 0, background: `linear-gradient(105deg, transparent ${sweep - 12}%, rgba(255,255,255,.75) ${sweep}%, transparent ${sweep + 12}%)`, mixBlendMode: "overlay", WebkitMaskImage: `url(${A("logo-dark.png")})`, WebkitMaskSize: "100% 100%", maskImage: `url(${A("logo-dark.png")})`, maskSize: "100% 100%" }} />
    </div>
  );
};

// Bangladesh map: villages and cities light up and connect to one app
const MapScene: React.FC<{ f: number; frames: number; voAt: number }> = ({ f, frames, voAt }) => {
  const { v, W, H } = useV();
  const draw = interpolate(f, [0, 40], [0, 1], { ...clamp, easing: inOut });
  const mh = v ? 900 : 880, mw = (mh * 740) / 898;
  const left = v ? (W - mw) / 2 : 250, top = v ? 760 : 110;
  const hub = { x: 330, y: -40 };
  const dots = DOTS as [number, number][];
  const pin = (x: number, y: number, name: string, d: number, l: boolean) => {
    const p = spring({ frame: f - d, fps: FPS, config: { damping: 11 } });
    return (
      <g transform={`translate(${x} ${y})`} opacity={Math.min(1, p * 2)}>
        <circle r={16 + 20 * ((f % 40) / 40)} fill="none" stroke={C.gold} strokeWidth={3} opacity={1 - (f % 40) / 40} />
        <circle r={11 * p} fill={C.gold} />
        <text x={l ? -24 : 24} y={14} textAnchor={l ? "end" : "start"} fontFamily={BN} fontWeight={800} fontSize={44} fill="#fff">{name}</text>
      </g>
    );
  };
  const t1 = voAt, t2 = voAt + Math.round(0.42 * vod.s13 * FPS), t3 = voAt + Math.round(0.72 * vod.s13 * FPS);
  const phoneP = spring({ frame: f - (t3 - 10), fps: FPS, config: { damping: 14 } });
  return (
    <AbsoluteFill>
      <svg viewBox="-40 -260 740 1160" style={{ position: "absolute", width: mw, height: (mh * 1160) / 898, left, top: top - (mh * 240) / 898, overflow: "visible" }}>
        <defs><linearGradient id="tvm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#5d8fff" /><stop offset="1" stopColor="#1d4fd0" /></linearGradient></defs>
        <path d={(MAP as any).d} pathLength={1} fill="url(#tvm)" fillOpacity={0.28 * draw} stroke="#9CC2FF" strokeWidth={2.5} strokeDasharray="1 1" strokeDashoffset={1 - draw} />
        {dots.map(([x, y], i) => {
          const d = 18 + i * 1.6;
          const p = ent(f, d, 12);
          const beam = interpolate(f, [t3 - 16 + i * 0.5, t3 + 14 + i * 0.5], [0, 1], { ...clamp, easing: inOut });
          return (
            <g key={i}>
              {beam > 0 && <line x1={x} y1={y} x2={x + (hub.x - x) * beam} y2={y + (hub.y - y) * beam} stroke={C.gold2} strokeWidth={1.6} strokeOpacity={0.45} />}
              <circle cx={x} cy={y} r={14 * p} fill={C.gold} opacity={0.18 * p} />
              <circle cx={x} cy={y} r={4.5 * p} fill="#FFE7A8" />
            </g>
          );
        })}
        {pin(44, 30, "তেঁতুলিয়া", t1 + 18, false)}
        {pin(543, 805, "টেকনাফ", t1 + 2, true)}
        <g transform={`translate(${hub.x} ${hub.y}) scale(${phoneP})`} opacity={Math.min(1, phoneP * 2)}>
          <circle r={120} fill={C.gold} opacity={0.12} />
          <rect x={-46} y={-86} width={92} height={172} rx={16} fill="#0b1220" stroke={C.gold2} strokeWidth={5} />
          <rect x={-36} y={-70} width={72} height={140} rx={8} fill={C.blue} opacity={0.85} />
          <text x={0} y={14} textAnchor="middle" fontFamily={EN} fontWeight={800} fontSize={40} fill="#fff">ai|</text>
        </g>
      </svg>
      <div style={{ position: "absolute", left: v ? 60 : 1040, right: v ? 60 : 100, top: v ? 190 : 330, textAlign: v ? "center" : "left" }}>
        <Words f={f} d={t1} text="টেকনাফ থেকে তেঁতুলিয়া" style={{ fontFamily: BN, fontWeight: 700, fontSize: v ? 60 : 58, color: C.gold2, justifyContent: v ? "center" : "flex-start" }} />
        <Words f={f} d={t2} text="গ্রাম থেকে শহর" style={{ fontFamily: BN, fontWeight: 600, fontSize: v ? 52 : 50, color: C.ice, marginTop: 14, justifyContent: v ? "center" : "flex-start" }} />
        <Words f={f} d={t3} gap={6} text="সবাই এক অ্যাপে" style={{ fontFamily: BN, fontWeight: 800, fontSize: v ? 120 : 112, color: "#fff", marginTop: 18, lineHeight: 1.15, justifyContent: v ? "center" : "flex-start" }} />
      </div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{ f: number; d: number; soft?: boolean }> = ({ f, d, soft }) => {
  const { v } = useV();
  const p2 = ent(f, d + 26, 20), p3 = spring({ frame: f - d - 44, fps: FPS, config: { damping: 14 } });
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", flexDirection: "column" }}>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 50%, rgba(1,24,53,.55), rgba(2,11,30,.92) 70%)`, opacity: ent(f, d - 10, 24) * (soft ? 0.7 : 1) }} />
      <Logo f={f} d={d} w={v ? 620 : 600} y={v ? -60 : -40} />
      <div style={{ fontFamily: EN, fontWeight: 600, fontSize: v ? 54 : 50, color: "#fff", marginTop: v ? 10 : 16, opacity: p2, transform: `translateY(${(1 - p2) * 20}px)` }}>aiuniversitybd.com</div>
      <div style={{ marginTop: v ? 40 : 30, display: "flex", flexDirection: "column", alignItems: "center", gap: v ? 26 : 20, opacity: Math.min(1, p3 * 1.5) }}>
        <div style={{ fontFamily: BN, fontWeight: 700, fontSize: v ? 46 : 40, color: "#fff", transform: `translateY(${(1 - Math.min(1, p3)) * 16}px)` }}>Google Play ও App Store থেকে অ্যাপ নামান</div>
        {/* official store badges, unchanged artwork, same height */}
        <div style={{ display: "flex", alignItems: "center", gap: v ? 26 : 30, opacity: ent(f, d + 56, 14) }}>
          <Img src={A("badges/google-play.png")} style={{ height: v ? 92 : 80, width: "auto" }} />
          <Img src={A("badges/app-store.svg")} style={{ height: v ? 92 : 80, width: "auto" }} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- one shot ----------
const ShotView: React.FC<{ s: ReturnType<typeof timeline>[number]; cut: string }> = ({ s, cut }) => {
  GFROM = cut === "60" ? { s06: 1.8, s16: 2.5, s17: 3.0 } : {};
  const f = useCurrentFrame();
  const { v, W, H } = useV();
  const L = s.frames;
  const vo = (s.vo ?? []).map(([k, t]) => ({ k, at: Math.round(t * FPS), len: Math.round((vod[k] ?? 2) * FPS) }));
  const v0 = vo[0]?.at ?? 0;
  const grok = !!avail.grok[s.id];
  const short = cut === "60";
  // transitions: speed-ramp punch (zoom), dissolves, flashes
  const inZ = s.tin === "zoom" ? 1 - ent(f, 0, 8) : 0;
  const outZ = s.next === "zoom" ? interpolate(f, [L - 7, L], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) }) : 0;
  const scale = 1 + 0.14 * inZ + 0.16 * outZ;
  const blur = 7 * Math.max(inZ, outZ);
  const fadeIn = s.tin === "fade" ? ent(f, 0, 14) : s.tin === "black" ? interpolate(f, [0, 22], [0, 1], clamp) : 1;
  const flash = s.tin === "flash" ? interpolate(f, [0, 10], [1, 0], clamp) : 0;
  const story = ["s01", "s02", "s03", "s04", "s05"].includes(s.id);
  const lb = v ? 0 : s.id === "s06" ? interpolate(f, [Math.round(2.3 * FPS * (s.k ?? 1)), Math.round(3.4 * FPS * (s.k ?? 1))], [1, 0], clamp) : story ? 1 : 0;

  let body: React.ReactNode = null;
  switch (s.id) {
    case "s01":
      body = <><Clip id="s01" frames={L} f={f} push={[1.12, 1.0]} /><Leak f={f} at={30} dur={60} /><Cap f={f} d={v0} end={L} text="প্রতিটা ঘরে একটা স্বপ্ন" /></>;
      break;
    case "s02":
      body = <><Clip id="s02" frames={L} f={f} push={[1.0, 1.1]} /><Motes f={f} n={18} o={0.5} cy={0.5} spread={0.5} /><Cap f={f} d={v0} end={L} text="বড় কিছু শেখার স্বপ্ন" /></>;
      break;
    case "s03": {
      const lak = v0 + Math.round(vod.s03 * 0.62 * FPS);
      body = <><Clip id="s03" frames={L} f={f} push={[1.04, 1.12]} dim={grok ? 0 : interpolate(f, [lak - 10, lak + 10], [0, 0.35], clamp)} />{!grok && <Leak f={f} at={0} dur={80} color="#ffae4a" />}<Big f={f} d={lak} end={L} lines={["লক্ষ লক্ষ টাকা…"]} at={grok ? "low" : "mid"} /></>;
      break;
    }
    case "s04":
      body = <><Clip id="s04" frames={L} f={f} push={[1.05, 1.0]} blur={grok ? 0 : 6} />{!grok && <Gate f={f} frames={L} />}<Cap f={f} d={v0} end={L} text="দরজাটা বন্ধই থেকে যায়" /></>;
      break;
    case "s05": {
      const pw = v ? 300 : 340;
      body = (
        <>
          <Clip id="s05" frames={L} f={f} push={[1.0, 1.08]} dim={grok ? 0 : 0.35} />
          <AbsoluteFill style={{ background: `radial-gradient(circle at ${v ? "78% 62%" : grok ? "20% 50%" : "72% 50%"}, ${C.sky}44, transparent 45%)`, opacity: ent(f, 14, 30) }} />
          <div style={{ position: "absolute", left: v ? W - pw - 60 : (grok ? W * 0.2 : W * 0.72) - pw / 2, top: v ? 780 : 150, ...enterUp(f, grok ? 40 : 10) }}>
            <Phone w={pw} shot="m-home" f={f} frames={L} scroll={pw * 0.4} glow={C.sky} />
          </div>
          <Motes f={f} n={36} color="#BFE0FF" cx={v ? 0.78 : grok ? 0.2 : 0.72} cy={0.85} spread={0.18} />
          <Cap f={f} d={v0} end={L} text="এখন সেই দরজা খুলে গেছে" lift={v ? 0 : 0} />
        </>
      );
      break;
    }
    case "s06": {
      const k = s.k ?? 1;
      const logoAt = grok ? v0 - 4 : Math.round(3.55 * FPS * k);
      const white = interpolate(f, [Math.round(3.1 * FPS * k), Math.round(3.4 * FPS * k), Math.round(3.4 * FPS * k) + 14], [0, 1, 0], clamp);
      body = (
        <>
          {grok ? <><Clip id="s06" frames={L} f={f} push={[1, 1.05]} dim={interpolate(f, [logoAt - 10, logoAt + 10], [0, 0.15], clamp)} /></> : (f < Math.round(3.4 * FPS * k) && <Door f={f} frames={L} k={k} mode="reveal" />)}
          {f >= Math.round(3.4 * FPS * k) && !grok && (
            <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 45%, #163a7a 0%, ${C.navy} 55%, ${C.deep} 100%)` }}>
              <Motes f={f} n={60} o={0.7} cy={1.0} spread={0.6} />
              <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 40%, ${C.gold}33, transparent 40%)` }} />
            </AbsoluteFill>
          )}
          {grok && <AbsoluteFill style={{ background: `radial-gradient(ellipse 46% 52% at 50% ${v ? "44%" : "50%"}, rgba(1,24,53,.86), rgba(1,24,53,.55) 55%, transparent 100%)`, opacity: ent(f, logoAt - 8, 18) }} />}
          <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", flexDirection: "column" }}>
            <Logo f={f} d={logoAt} w={v ? 640 : 620} y={v ? -80 : -50} />
          </AbsoluteFill>
          <Cap f={f} d={v0 + Math.round(1.2 * FPS)} end={L + 20} text="বাংলাদেশের সবার বিশ্ববিদ্যালয়" size={v ? 66 : 64} lift={v ? 380 : 120} />
          {!grok && <AbsoluteFill style={{ background: "#FFF6DF", opacity: white }} />}
        </>
      );
      break;
    }
    case "s07": {
      const pw = v ? 330 : 300;
      body = (
        <>
          <Clip id="s07" frames={L} f={f} />
          <div style={{ position: "absolute", left: v ? W - pw - 50 : W - pw - 150, top: v ? 700 : 190, ...enterUp(f, 12) }}><Phone w={pw} shot="m-kids" f={f} frames={L} scroll={pw * 0.9} glow={C.gold} /></div>
          <Badge f={f} d={6} end={L} text="কিডস" />
          <Cap f={f} d={v0} end={L} text="খেলতে খেলতে শেখা" />
        </>
      );
      break;
    }
    case "s08": {
      const pw = v ? 330 : 300;
      body = (
        <>
          <Clip id="s08" frames={L} f={f} />
          {!grok && <div style={{ position: "absolute", left: v ? W - pw - 50 : W - pw - 150, top: v ? 700 : 190, ...enterUp(f, 14) }}><Phone w={pw} shot="m-academy" f={f} frames={L} scroll={pw * 2.2} glow="#3ddc97" /></div>}
          <Badge f={f} d={6} end={L} text="একাডেমি" sub="এসএসসি প্রস্তুতি · একদম ফ্রি" />
          <Cap f={f} d={v0} end={L} text="চোখে দেখে বোঝা বিজ্ঞান" />
        </>
      );
      break;
    }
    case "s09":
      body = <><Clip id="s09" frames={L} f={f} push={[1.02, 1.1]} /><Badge f={f} d={4} end={L} text="ভর্তি প্রস্তুতি" /><Cap f={f} d={v0} end={L} text="ভর্তি পরীক্ষার কৌশলও" /></>;
      break;
    case "s10": {
      const langs: [string, string, string, number][] = [["কোরিয়ান", "안녕하세요", "NotoKR", 0.5], ["জাপানি", "こんにちは", "NotoJP", 0.66], ["আরবি", "مرحبا", "NotoAR", 0.82]];
      body = (
        <>
          <Clip id="s10" frames={L} f={f} />
          <Badge f={f} d={6} end={L} text="ভাষা" />
          <div style={{ position: "absolute", left: 0, right: 0, top: v ? 1290 : 735, display: "flex", flexDirection: "row", flexWrap: "wrap", justifyContent: "center", gap: v ? 16 : 22, alignItems: "center" }}>
            {langs.map(([bn, nat, font, at], i) => {
              const d = v0 + Math.round(at * vod.s10 * FPS) - 4;
              const p = spring({ frame: f - d, fps: FPS, config: { damping: 13, mass: 0.6 } });
              return (
                <div key={i} style={{ display: "flex", alignItems: "center", gap: 18, padding: v ? "12px 24px" : "14px 30px", borderRadius: 22, background: "rgba(1,24,53,.66)", border: `1.5px solid ${C.sky}88`, opacity: Math.min(1, p * 1.4), transform: `translateY(${(1 - p) * 30}px) scale(${0.8 + 0.2 * p})` }}>
                  <span style={{ fontFamily: font, fontWeight: 700, fontSize: v ? 40 : 46, color: C.gold2 }}>{nat}</span>
                  <span style={{ fontFamily: BN, fontWeight: 700, fontSize: v ? 38 : 44, color: "#fff" }}>{bn}</span>
                </div>
              );
            })}
          </div>
          <Cap f={f} d={v0} end={L} text="বিদেশের ভাষা, নিজের ভাষায় শেখা" />
        </>
      );
      break;
    }
    case "s11": {
      const pw = v ? 250 : 280;
      const lab = (t: string, d: number) => <div style={{ marginTop: 18, textAlign: "center", fontFamily: BN, fontWeight: 700, fontSize: v ? 36 : 34, color: C.gold2, opacity: ent(f, d + 14, 14) }}>{t}</div>;
      const capAt = v0 + Math.round(vod.s11 * 0.45 * FPS);
      body = (
        <>
          <Clip id="s11" frames={L} f={f} dim={interpolate(f, [L * 0.35, L * 0.45], [0, 0.15], clamp)} />
          <div style={{ position: "absolute", right: v ? undefined : 120, left: v ? (W - (pw * 2 + 40)) / 2 : undefined, top: v ? 960 : 150, display: "flex", gap: 40 }}>
            <div style={enterUp(f, grok ? Math.round(L * 0.4) : 12)}><Phone w={pw} shot="m-gds" f={f} frames={L} scroll={pw * 0.5} glow="#2BD99F" />{lab("টিকেটিং ল্যাব", grok ? Math.round(L * 0.4) : 12)}</div>
            <div style={enterUp(f, grok ? Math.round(L * 0.4) + 18 : 30)}><Phone w={pw} shot="m-excel" f={f} frames={L} scroll={pw * 0.4} glow="#3ddc97" />{lab("এক্সেল ল্যাব", grok ? Math.round(L * 0.4) + 18 : 30)}</div>
          </div>
          <Badge f={f} d={6} end={L} text="হাতে-কলমে" />
          <Cap f={f} d={capAt} end={L} text="শুধু পড়া নয়, নিজে করে দেখা" />
        </>
      );
      break;
    }
    case "s12":
      body = <><Clip id="s12" frames={L} f={f} /><Leak f={f} at={60} dur={70} /><Cap f={f} d={v0} end={L} text="শেখার কোনো বয়স নেই" /></>;
      break;
    case "s13":
      body = (
        <>
          {grok ? <Clip id="s13" frames={L} f={f} dim={interpolate(f, [0, 30], [0.15, 0.55], clamp)} /> : <AbsoluteFill style={{ background: `radial-gradient(ellipse at 40% 50%, #0d2a5c, ${C.deep} 75%)` }}><Motes f={f} n={30} color="#9CC2FF" o={0.35} cy={1} spread={0.6} /></AbsoluteFill>}
          <MapScene f={f} frames={L} voAt={v0} />
        </>
      );
      break;
    case "s14": {
      const second = vo[1];
      body = (
        <>
          <Clip id="s14" frames={L} f={f} push={[1.0, 1.08]} />
          <Leak f={f} at={0} dur={40} />
          <Cap f={f} d={v0} end={second ? second.at - 2 : L} text="যে দরজা একদিন বন্ধ ছিল…" />
          {second && <Cap f={f} d={second.at} end={L} text="আজ সেটা খোলা, সবার জন্য" />}
        </>
      );
      break;
    }
    case "s15":
      body = <><Clip id="s15" frames={L} f={f} push={[1.0, 1.06]} /><Cap f={f} d={v0} end={L} text="আজ সেটা খোলা, সবার জন্য" /></>;
      break;
    case "s16":
      body = <><Clip id="s16" frames={L} f={f} push={[1.0, 1.12]} dim={grok ? 0 : 0.18} /><Leak f={f} at={10} dur={90} /><Big f={f} d={v0} end={L + 30} lines={["শুধু শেখা নয়,", "বদলে যাওয়া"]} gold={1} at={grok ? "top" : "mid"} /></>;
      break;
    case "s17": {
      const k = s.k ?? 1;
      const endAt = Math.round((short ? 1.6 : 3.4) * FPS);
      body = (
        <>
          {grok ? <Clip id="s17" frames={L} f={f} push={[1, 1.1]} /> : <Door f={f} frames={L} k={k} mode="end" />}
          <EndCard f={f} d={endAt} soft={grok} />
        </>
      );
      break;
    }
  }
  const fadeOut = s.next === undefined ? interpolate(f, [L - 18, L], [1, 0], clamp) : 1;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <AbsoluteFill style={{ transform: `scale(${scale})`, filter: blur ? `blur(${blur}px)` : undefined, opacity: fadeIn * fadeOut }}>{body}</AbsoluteFill>
      {lb > 0 && <>
        <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 132 * lb, background: "#000" }} />
        <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 132 * lb, background: "#000" }} />
      </>}
      {flash > 0 && <AbsoluteFill style={{ background: "#FFF4D6", opacity: flash * 0.9 }} />}
    </AbsoluteFill>
  );
};

// ---------- sound ----------
type Sfx = [string, number, number]; // file, at (sec within the shot), volume
const SFX: Record<string, Sfx[]> = {
  s01: [["birds", 0, 0.45]], s03: [["whoosh", 0, 0.25]], s04: [["gate", 0.85, 0.7], ["rain", 0, 0.35]], s05: [["sparkle", 0.4, 0.5], ["tap", 0.9, 0.5]],
  s06: [["door", 0.6, 0.75], ["rise", 0.6, 0.4], ["hit", 3.35, 0.6], ["chime", 3.55, 0.55]], s07: [["whoosh", 0, 0.35], ["tap", 0.8, 0.4]], s08: [["whoosh", 0, 0.35]],
  s10: [["whoosh", 0, 0.35]], s11: [["whoosh", 0, 0.35], ["keys", 0.6, 0.35]], s13: [["whoosh2", 0, 0.45], ["sparkle", 1.4, 0.35]], s14: [["hit", 0, 0.45]],
  s16: [["whoosh2", 0, 0.35]], s17: [["chime", 3.4, 0.6]],
};
const Sound: React.FC<{ cut: string }> = ({ cut }) => {
  const tl = timeline(cut);
  const total = totalFrames(cut);
  const voWin = tl.flatMap((s) => (s.vo ?? []).map(([k, t]) => [s.from + Math.round(t * FPS), s.from + Math.round((t + (vod[k] ?? 2)) * FPS)] as [number, number]));
  const duck = (fr: number) => {
    let d = 0;
    for (const [a, b] of voWin) d = Math.max(d, interpolate(fr, [a - 8, a, b, b + 14], [0, 1, 1, 0], clamp));
    const end = interpolate(fr, [total - 40, total], [1, 0], clamp);
    return (0.62 - 0.32 * d) * end;
  };
  return (
    <>
      <Audio src={A(MUSIC[cut])} volume={duck} />
      {tl.map((s) => (
        <React.Fragment key={s.id}>
          {(s.vo ?? []).map(([k, t]) => <Sequence key={k} from={s.from + Math.round(t * FPS)} durationInFrames={Math.round(((vod[k] ?? 2) + 0.5) * FPS)}><Audio src={A(`vo/${k}.mp3`)} volume={1} /></Sequence>)}
          {(SFX[s.id] ?? []).map(([n, t, vol], i) => {
            const k = s.id === "s06" || s.id === "s17" ? (s.k ?? 1) : 1;
            const at = s.from + Math.round(t * FPS * (s.id === "s17" ? (cut === "60" ? 1.6 / 3.4 : 1) : k));
            return <Sequence key={n + i} from={Math.max(0, at)} durationInFrames={Math.min(Math.round(8 * FPS), total - at)}><Audio src={A(`sfx/${n}.mp3`)} volume={(fr) => vol * interpolate(fr, [Math.min(s.frames, 240) - 20, Math.min(s.frames, 240)], [1, n === "birds" || n === "rain" ? 0 : 1], clamp)} /></Sequence>;
          })}
        </React.Fragment>
      ))}
    </>
  );
};

// ---------- composition ----------
export const Tvc: React.FC<{ cut: string }> = ({ cut }) => {
  useFonts();
  const tl = timeline(cut);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {tl.map((s) => (
        <Sequence key={s.id} from={s.from} durationInFrames={s.frames}>
          <ShotView s={s} cut={cut} />
        </Sequence>
      ))}
      <Grain />
      <Sound cut={cut} />
    </AbsoluteFill>
  );
};
