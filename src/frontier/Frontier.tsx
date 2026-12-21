// "The Frontier Connectors" — Bangladesh Finance PLC town hall film (1920x1080, 30 fps), cut to the team's song
// (public/frontier/song.mp3, 96 BPM). Scene cuts land on beats (src/frontier/beats.json); 3D lyric lines from
// src/frontier/lyrics.json sit in a bottom strip that never covers a photo. Brand colours from the logo:
// blue #0167B1, red #E61348, green #01B47A; the logo's three "sails" are the hero motif and the scene transition.
// Photos are never cropped: every card shows the whole photo (contain) over a blurred fill of itself.
import React from "react";
import {
  AbsoluteFill, Audio, Img, Sequence, continueRender, delayRender, interpolate, random, staticFile,
  useCurrentFrame, useVideoConfig, Easing, CalculateMetadataFunction,
} from "remotion";
import META from "./meta.json";
import BEATS from "./beats.json";
import LYRICS from "./lyrics.json";

export type FrontierProps = { music: string | null };

// ---------------- fonts ----------------
const FONTS: [string, string, string][] = [
  ["BB", "BebasNeue-Regular.ttf", "400"], ["MO", "Montserrat.ttf", "100 900"], ["ST", "STIXTwoText.ttf", "400 700"],
  ["AB", "AnekBangla-700.ttf", "700"], ["AB", "AnekBangla-800.ttf", "800"],
];
if (typeof document !== "undefined") {
  const h = delayRender("fonts");
  Promise.all(FONTS.map(([n, f, w]) => new FontFace(n, `url(${staticFile("fonts/" + f)})`, { weight: w }).load().then((ff) => document.fonts.add(ff))))
    .then(() => continueRender(h)).catch((e) => { console.error(e); continueRender(h); });
}

// ---------------- brand palette / helpers ----------------
const C = {
  bg: "#030A18", navy: "#07224A", blue: "#0167B1", blueHi: "#4FA8F0", ice: "#E4F2FF",
  red: "#E61348", green: "#01B47A", white: "#F7FAFF", rose: "#F7A8BC", roseHi: "#FFE1E9",
};
const BRAND_TEXT: React.CSSProperties = {
  background: `linear-gradient(180deg, #FFFFFF 0%, ${C.ice} 40%, ${C.blueHi} 100%)`,
  WebkitBackgroundClip: "text", backgroundClip: "text", color: "transparent",
};
const blueA = (a: number) => `rgba(79,168,240,${a})`;
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const io = Easing.bezier(0.65, 0, 0.35, 1);
const back = Easing.bezier(0.34, 1.56, 0.64, 1);
const rise = (f: number, at: number, len = 24) => ease(interpolate(f, [at, at + len], [0, 1], cl));
const img = (k: string) => staticFile(`frontier/img/${k}.jpg`);
const blur = (k: string) => staticFile(`frontier/blur/${k}.jpg`);
const AR = META as Record<string, number>;
const BEAT_F = (BEATS as { beats: number[] }).beats.map((t) => Math.round(t * 30));
const snapBeat = (fr: number) => BEAT_F.reduce((a, b) => (Math.abs(b - fr) < Math.abs(a - fr) ? b : a), BEAT_F[0]);
const pulseAt = (fr: number) => {
  let last = -999; for (const b of BEAT_F) { if (b <= fr) last = b; else break; }
  return Math.exp(-(fr - last) / 6);
};

const MEMBERS_A = ["m02", "m03", "m07", "m09", "m10", "m11", "m12", "m13", "m14"];
const MEMBERS_B = ["m15", "m16", "m17", "m18", "m19", "m20", "m21", "m22"];
const ALL = ["masud1", "m02", "m03", "m07", "m09", "masud2", "m10", "m11", "m12", "champ1", "m13", "m14",
  "samsia", "m15", "masud3", "m16", "m17", "champ2", "m18", "m19", "masud4", "m20", "m21", "m22"];

// scene cuts (s), snapped to beats: verse1 15.4 · boss verse 62.6 · chorus2 85.5 · bridge 110.2 · call 118.3 · final 130.7
const SONG_END = 164.6;
const CUTS: [string, number][] = [
  ["intro", 0], ["title", 10.008], ["teamA", 19.9], ["leader", 62.601], ["teamB", 85.473], ["samsia", 110.248],
  ["call", 118.306], ["champs", 130.659], ["finale", 140.55],
];
const plan = () => CUTS.map(([id, t], i) => {
  const at = Math.round(t * 30); const end = Math.round((i + 1 < CUTS.length ? CUTS[i + 1][1] : SONG_END) * 30);
  return { id, at, len: end - at };
});
export const calcFrontier: CalculateMetadataFunction<FrontierProps> = () => ({ durationInFrames: Math.round(SONG_END * 30) });

// ---------------- building blocks ----------------
const Photo: React.FC<{ k: string; w: number; h: number; radius?: number; border?: string; glow?: string; reflect?: boolean }> = ({ k, w, h, radius = 22, border = "rgba(228,242,255,0.8)", glow = blueA(0.35), reflect }) => (
  <div style={{
    width: w, height: h, borderRadius: radius, overflow: "hidden", position: "relative",
    border: `2px solid ${border}`, boxShadow: `0 30px 80px rgba(0,0,0,0.55), 0 0 60px ${glow}`, background: "#0b1530",
    ...(reflect ? { WebkitBoxReflect: "below 14px linear-gradient(transparent 80%, rgba(255,255,255,0.2))" } : {}),
  } as React.CSSProperties}>
    <Img src={blur(k)} style={{ position: "absolute", inset: -30, width: w + 60, height: h + 60, objectFit: "cover", opacity: 0.85 }} />
    <div style={{ position: "absolute", inset: 0, background: "rgba(3,10,24,0.28)" }} />
    <Img src={img(k)} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "contain" }} />
    <div style={{ position: "absolute", inset: 0, background: "linear-gradient(135deg, rgba(255,255,255,0.14) 0%, rgba(255,255,255,0) 38%)" }} />
  </div>
);
const fit = (k: string, maxW: number, maxH: number) => {
  const ar = AR[k] || 0.75; let h = maxH, w = h * ar; if (w > maxW) { w = maxW; h = w / ar; }
  return { w: Math.round(w), h: Math.round(h) };
};
const Logo: React.FC<{ w: number; style?: React.CSSProperties }> = ({ w, style }) => (
  <div style={{ background: "rgba(255,255,255,0.97)", borderRadius: Math.round(w * 0.06), padding: `${Math.round(w * 0.045)}px ${Math.round(w * 0.07)}px`, boxShadow: `0 12px 40px rgba(0,0,0,0.45), 0 0 50px ${blueA(0.35)}`, display: "inline-block", ...style }}>
    <Img src={staticFile("frontier/logo.png")} style={{ width: w, height: w * 94 / 300, display: "block" }} />
  </div>
);
const Sails: React.FC<{ h: number; style?: React.CSSProperties }> = ({ h, style }) => (
  <svg width={h * 0.66} height={h} viewBox="0 0 66 100" style={style}>
    <polygon points="0,100 26,60 20,100" fill={C.red} /><polygon points="24,100 46,26 42,100" fill={C.blue} /><polygon points="46,100 66,0 64,100" fill={C.green} />
  </svg>
);
const TriLine: React.FC<{ w: number; style?: React.CSSProperties }> = ({ w, style }) => (
  <div style={{ display: "flex", width: w, height: 4, borderRadius: 2, overflow: "hidden", boxShadow: `0 0 18px ${blueA(0.6)}`, ...style }}>
    <div style={{ flex: 1, background: C.red }} /><div style={{ flex: 1.4, background: C.blue }} /><div style={{ flex: 1, background: C.green }} />
  </div>
);
const Kicker: React.FC<{ text: string; color?: string; size?: number; style?: React.CSSProperties }> = ({ text, color = C.blueHi, size = 26, style }) => (
  <div style={{ fontFamily: "MO", fontWeight: 700, fontSize: size, letterSpacing: "0.42em", color, textTransform: "uppercase", ...style }}>{text}</div>
);
const FlipWord: React.FC<{ text: string; at: number; size: number; stagger?: number; sweepAt?: number }> = ({ text, at, size, stagger = 2, sweepAt }) => {
  const f = useCurrentFrame();
  const sw = sweepAt ?? at + 40;
  return (
    <div style={{ display: "flex", justifyContent: "center", perspective: 900, fontFamily: "BB", fontSize: size, lineHeight: 0.92, letterSpacing: "0.04em" }}>
      {text.split("").map((ch, i) => {
        const p = rise(f, at + i * stagger, 22);
        const sweep = Math.max(0, 1 - Math.abs(f - (sw + i * 2.2)) / 7);
        return (
          <span key={i} style={{
            display: "inline-block", whiteSpace: "pre", transformOrigin: "50% 100%",
            transform: `rotateX(${(1 - p) * 95}deg) translateY(${(1 - p) * 40}px) translateZ(${(1 - p) * -200}px)`, opacity: p,
            filter: `brightness(${1 + sweep * 0.8}) drop-shadow(0 0 ${18 + sweep * 34}px ${blueA(0.45 + sweep * 0.45)})`,
            ...BRAND_TEXT,
          }}>{ch}</span>
        );
      })}
    </div>
  );
};
const Halo: React.FC<{ cx: number; cy: number; r: number; color: string; f: number }> = ({ cx, cy, r, color, f }) => (
  <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
    <circle cx={cx} cy={cy} r={r} fill="none" stroke={color} strokeOpacity={0.55} strokeWidth={2} strokeDasharray="4 14" transform={`rotate(${f * 0.4} ${cx} ${cy})`} />
    <circle cx={cx} cy={cy} r={r * 0.86} fill="none" stroke={color} strokeOpacity={0.35} strokeWidth={1.4} strokeDasharray="60 24" transform={`rotate(${-f * 0.6} ${cx} ${cy})`} />
    <circle cx={cx} cy={cy} r={r * 1.1} fill="none" stroke={color} strokeOpacity={0.18} strokeWidth={1} />
  </svg>
);

// light rays + flash + horizontal lens streak, all from one point
const Burst: React.FC<{ f: number; at: number; cx?: number; cy?: number }> = ({ f, at, cx = 960, cy = 540 }) => {
  const t = f - at;
  const flash = t < 0 ? 0 : Math.exp(-t / 9);
  const rays = interpolate(t, [0, 12, 200], [0, 1, 0.45], cl);
  const streak = t < 0 ? 0 : Math.exp(-t / 16);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{
        position: "absolute", left: cx - 1300, top: cy - 1300, width: 2600, height: 2600, borderRadius: "50%", opacity: rays,
        background: `repeating-conic-gradient(from ${f * 0.35}deg, ${blueA(0.16)} 0deg 5deg, transparent 5deg 15deg, rgba(1,180,122,0.08) 15deg 19deg, transparent 19deg 30deg)`,
        WebkitMaskImage: "radial-gradient(circle, black 0%, transparent 55%)", maskImage: "radial-gradient(circle, black 0%, transparent 55%)",
      } as React.CSSProperties} />
      <AbsoluteFill style={{ background: `radial-gradient(circle ${200 + (1 - flash) * 600}px at ${cx}px ${cy}px, rgba(255,255,255,${0.85 * flash}), rgba(79,168,240,${0.4 * flash}) 40%, transparent 70%)` }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: cy - 3, height: 6, opacity: streak, background: `linear-gradient(90deg, transparent, ${C.ice} 35%, #fff 50%, ${C.ice} 65%, transparent)`, boxShadow: `0 0 40px ${C.blueHi}`, transform: `scaleX(${0.4 + (1 - streak) * 0.8})` }} />
    </AbsoluteFill>
  );
};

// the logo's three sails fly in from deep space and lock together (centre cx,cy; height H)
const HeroSails: React.FC<{ f: number; at: number; H: number; cx?: number; cy?: number; exit?: number }> = ({ f, at, H, cx = 960, cy = 540, exit = 1e9 }) => {
  const W = H * 0.66;
  const polys = [
    { pts: "0,100 26,60 20,100", c: C.red, from: [-900, 300, -2200, -70] },
    { pts: "24,100 46,26 42,100", c: C.blue, from: [0, -700, -2600, 90] },
    { pts: "46,100 66,0 64,100", c: C.green, from: [900, 200, -2200, 70] },
  ];
  const x = interpolate(f, [exit, exit + 26], [0, 1], { ...cl, easing: io });
  return (
    <div style={{ position: "absolute", left: cx - W / 2, top: cy - H / 2, width: W, height: H, perspective: 1600, opacity: 1 - x, transform: `scale(${1 + x * 0.6})` }}>
      {polys.map((p, i) => {
        const q = interpolate(f, [at + i * 7, at + 34 + i * 7], [0, 1], { ...cl, easing: back });
        const [fx, fy, fz, fr] = p.from;
        return (
          <svg key={i} width={W} height={H} viewBox="0 0 66 100" style={{
            position: "absolute", left: 0, top: 0, opacity: Math.min(1, q * 1.6), overflow: "visible",
            transform: `translate3d(${(1 - q) * fx}px, ${(1 - q) * fy}px, ${(1 - q) * fz}px) rotateY(${(1 - q) * fr}deg) rotateZ(${(1 - q) * fr * 0.5}deg)`,
            filter: `drop-shadow(0 0 ${30 + (1 - q) * 30}px ${p.c})`,
          }}><polygon points={p.pts} fill={p.c} /></svg>
        );
      })}
    </div>
  );
};

// ---------------- background: living constellation (pulses on the beat) ----------------
const NODES = Array.from({ length: 74 }, (_, i) => ({
  x: random(`x${i}`) * 2080 - 80, y: random(`y${i}`) * 1240 - 80, r: 1.2 + random(`r${i}`) * 2.6,
  sx: 0.004 + random(`sx${i}`) * 0.01, sy: 0.004 + random(`sy${i}`) * 0.01, ph: random(`p${i}`) * 6.28, c: random(`g${i}`),
}));
const DUST = Array.from({ length: 60 }, (_, i) => ({ x: random(`dx${i}`) * 1920, y: random(`dy${i}`) * 1080, s: 0.3 + random(`ds${i}`) * 0.9, r: 0.6 + random(`dr${i}`) * 1.6 }));
const Constellation: React.FC = () => {
  const f = useCurrentFrame();
  const pulse = pulseAt(f);
  const pts = NODES.map((n) => ({ ...n, X: n.x + Math.sin(f * n.sx + n.ph) * 60, Y: n.y + Math.cos(f * n.sy + n.ph) * 40 }));
  const lines: JSX.Element[] = [];
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
    const dx = pts[i].X - pts[j].X, dy = pts[i].Y - pts[j].Y, d = Math.hypot(dx, dy);
    if (d < 230) lines.push(<line key={`${i}-${j}`} x1={pts[i].X} y1={pts[i].Y} x2={pts[j].X} y2={pts[j].Y} stroke={C.blueHi} strokeOpacity={(1 - d / 230) * (0.26 + pulse * 0.22)} strokeWidth={1} />);
  }
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse 90% 70% at 50% 45%, ${C.navy} 0%, ${C.bg} 70%)` }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle 700px at ${30 + Math.sin(f / 140) * 12}% ${35 + Math.cos(f / 170) * 10}%, rgba(1,103,177,0.30), transparent 70%)` }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle 620px at ${72 + Math.cos(f / 150) * 10}% ${68 + Math.sin(f / 120) * 8}%, rgba(1,180,122,0.13), transparent 70%)` }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle 520px at ${80 + Math.sin(f / 110) * 6}% ${20 + Math.cos(f / 130) * 6}%, rgba(230,19,72,0.09), transparent 70%)` }} />
      <svg width={1920} height={1080} style={{ position: "absolute" }}>
        {lines}
        {pts.map((p, i) => {
          const tw = 0.55 + 0.45 * Math.sin(f / 18 + p.ph * 3);
          const col = p.c > 0.86 ? C.red : p.c > 0.7 ? C.green : "#BFE2FF";
          return <circle key={i} cx={p.X} cy={p.Y} r={p.r * (1 + pulse * 0.35)} fill={col} opacity={tw * 0.9} />;
        })}
        {DUST.map((d, i) => {
          const y = ((d.y - f * d.s) % 1080 + 1080) % 1080;
          return <circle key={`d${i}`} cx={d.x + Math.sin(f / 50 + i) * 12} cy={y} r={d.r} fill={C.ice} opacity={0.22} />;
        })}
      </svg>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 75% 75% at 50% 50%, transparent 55%, rgba(0,0,0,0.65) 100%)" }} />
    </AbsoluteFill>
  );
};

const SceneFade: React.FC<{ len: number; children: React.ReactNode }> = ({ len, children }) => {
  const f = useCurrentFrame();
  const o = Math.min(interpolate(f, [0, 10], [0, 1], cl), interpolate(f, [len - 10, len], [1, 0], cl));
  const s = interpolate(f, [len - 12, len], [1, 1.05], cl) * interpolate(f, [0, 16], [0.96, 1], { ...cl, easing: ease });
  return <AbsoluteFill style={{ opacity: o, transform: `scale(${s})` }}>{children}</AbsoluteFill>;
};

// brand transition: three sails (red · blue · green) sweep across the cut
const SailWipe: React.FC = () => {
  const f = useCurrentFrame(); // 0..30, cut at 15
  const cols = [C.red, C.blue, C.green];
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {cols.map((c, i) => {
        const p = interpolate(f, [i * 2, 15 + i * 2], [0, 1], { ...cl, easing: io });
        const q = interpolate(f, [15 + i * 2, 30], [0, 1], { ...cl, easing: io });
        const x = interpolate(p, [0, 1], [-2600, -300]) + q * 2600;
        return <div key={c} style={{ position: "absolute", top: -200, left: x + i * 160, width: 2100, height: 1480, background: c, transform: "skewX(-24deg)", opacity: 0.96, boxShadow: "0 0 80px rgba(0,0,0,0.5)" }} />;
      })}
    </AbsoluteFill>
  );
};

// ---------------- scenes ----------------
// title card: sails assemble → flash + rays → logo, title flips in, shine sweeps
const Intro: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const lock = 64; // sails locked
  const up = interpolate(f, [92, 122], [0, 1], { ...cl, easing: io });
  return (
    <SceneFade len={len}>
      <Burst f={f} at={lock} />
      <div style={{ position: "absolute", inset: 0, transform: `translateY(${up * -250}px) scale(${1 - up * 0.72})`, opacity: 1 - up * 0.85 }}>
        <HeroSails f={f} at={8} H={520} />
      </div>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", paddingTop: 40 }}>
        <Logo w={300} style={{ opacity: rise(f, 112, 26), transform: `translateY(${(1 - rise(f, 112, 26)) * 30}px) scale(${0.9 + rise(f, 112, 26) * 0.1})`, marginBottom: 30 }} />
        <Kicker text="Town Hall" style={{ opacity: rise(f, 124, 26), marginBottom: 30 }} />
        <FlipWord text="THE FRONTIER" at={134} size={196} sweepAt={210} />
        <FlipWord text="CONNECTORS" at={150} size={236} sweepAt={222} />
        <TriLine w={rise(f, 190, 30) * 760} style={{ marginTop: 36 }} />
      </AbsoluteFill>
    </SceneFade>
  );
};

const Title: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const words = ["Our", "Network", "of", "Minds"];
  const tilt = interpolate(f, [0, len], [-7, 7]);
  const sub = rise(f, 52, 30);
  return (
    <SceneFade len={len}>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", perspective: 1600, paddingBottom: 90 }}>
        <div style={{ transform: `rotateY(${tilt}deg)`, textAlign: "center" }}>
          <div style={{ display: "flex", gap: 34, justifyContent: "center", fontFamily: "ST", fontSize: 158, color: C.white, lineHeight: 1 }}>
            {words.map((w, i) => {
              const p = rise(f, 8 + i * 9, 26);
              return <span key={w} style={{ opacity: p, filter: `blur(${(1 - p) * 14}px)`, transform: `translateY(${(1 - p) * 50}px)`, display: "inline-block", textShadow: `0 0 40px ${blueA(0.4)}`, ...(w === "Minds" ? { color: C.blueHi } : {}) }}>{w}</span>;
            })}
          </div>
          <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: 30, marginTop: 50, opacity: sub }}>
            <TriLine w={160 * sub} />
            <Kicker text="A Journey of Excellence" color={C.ice} size={40} />
            <TriLine w={160 * sub} />
          </div>
        </div>
      </AbsoluteFill>
    </SceneFade>
  );
};

const Carousel: React.FC<{ len: number; at: number; keys: string[]; heading: string }> = ({ len, at, keys, heading }) => {
  const f = useCurrentFrame();
  const n = keys.length, step = 360 / n, W = 510, H = 670, T = 16;
  const R = (W + 70) / (2 * Math.tan(Math.PI / n));
  const intro = 40, D = (len - intro - 10) / n;
  const ends = Array.from({ length: n - 1 }, (_, i) => snapBeat(at + intro + (i + 1) * D) - at);
  let pos = 0;
  ends.forEach((e) => { pos += io(interpolate(f, [e - T, e], [0, 1], cl)); });
  const spin = (1 - ease(interpolate(f, [0, intro + 10], [0, 1], cl))) * -300;
  const angle = pos * step + spin;
  const glowPulse = pulseAt(at + f);
  return (
    <SceneFade len={len}>
      <Kicker text={heading} color={C.ice} size={32} style={{ position: "absolute", top: 62, width: "100%", textAlign: "center", opacity: rise(f, 4, 26) }} />
      <AbsoluteFill style={{ background: `radial-gradient(ellipse 560px 120px at 50% 850px, ${blueA(0.3 + glowPulse * 0.15)}, transparent 70%)` }} />
      <div style={{ position: "absolute", left: 960, top: 500, perspective: 2000, perspectiveOrigin: "50% 40%" }}>
        <div style={{ transformStyle: "preserve-3d", transform: `rotateX(-5deg) translateZ(${-R}px) rotateY(${-angle}deg)` }}>
          {keys.map((key, i) => {
            const a = ((i * step - angle) % 360 + 540) % 360 - 180;
            const near = Math.max(0, 1 - Math.abs(a) / step);
            return (
              <div key={key} style={{
                position: "absolute", left: -W / 2, top: -H / 2, width: W, height: H,
                transform: `rotateY(${i * step}deg) translateZ(${R}px) scale(${1 + near * (0.07 + glowPulse * 0.012)})`,
                backfaceVisibility: "hidden", opacity: Math.abs(a) > 110 ? 0 : 1,
                filter: `brightness(${0.42 + near * 0.58}) saturate(${0.7 + near * 0.3})`,
              }}>
                <Photo k={key} w={W} h={H} reflect glow={blueA(0.15 + near * 0.45)} />
              </div>
            );
          })}
        </div>
      </div>
    </SceneFade>
  );
};

const LeaderCard: React.FC<{ f: number; at: number; kicker: string; style?: React.CSSProperties }> = ({ f, at, kicker, style }) => {
  const panel = rise(f, at, 30);
  return (
    <div style={{
      position: "absolute", width: 830, padding: "56px 56px 60px", boxSizing: "border-box",
      background: "linear-gradient(135deg, rgba(7,34,74,0.88), rgba(3,10,24,0.82))", borderRadius: "0 18px 18px 0",
      boxShadow: "0 30px 80px rgba(0,0,0,0.5)", opacity: panel, transform: `translateX(${(1 - panel) * 80}px)`, overflow: "hidden", ...style,
    }}>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 6, display: "flex", flexDirection: "column" }}>
        <div style={{ flex: 1, background: C.red }} /><div style={{ flex: 1.4, background: C.blue }} /><div style={{ flex: 1, background: C.green }} />
      </div>
      <Sails h={90} style={{ position: "absolute", right: 46, top: 40, opacity: 0.9 }} />
      <Kicker text={kicker} size={24} style={{ opacity: rise(f, at + 12, 24) }} />
      <div style={{ fontFamily: "BB", fontSize: 104, color: C.white, lineHeight: 1, marginTop: 26, letterSpacing: "0.03em", opacity: rise(f, at + 20, 24), transform: `translateY(${(1 - rise(f, at + 20, 24)) * 24}px)` }}>MOHAMMAD</div>
      <div style={{ fontFamily: "BB", fontSize: 164, lineHeight: 0.95, letterSpacing: "0.03em", opacity: rise(f, at + 28, 24), transform: `translateY(${(1 - rise(f, at + 28, 24)) * 24}px)`, filter: `drop-shadow(0 0 26px ${blueA(0.5)})`, ...BRAND_TEXT }}>MASUD RANA</div>
      <TriLine w={520 * rise(f, at + 40, 30)} style={{ margin: "22px 0 26px" }} />
      <div style={{ fontFamily: "MO", fontWeight: 600, fontSize: 48, color: C.white, opacity: rise(f, at + 48, 24) }}>Head of SME &amp; Retail</div>
      <div style={{ fontFamily: "MO", fontWeight: 500, fontSize: 28, color: "rgba(247,250,255,0.66)", marginTop: 12, letterSpacing: "0.08em", opacity: rise(f, at + 56, 24) }}>Bangladesh Finance PLC</div>
    </div>
  );
};

const Leader: React.FC<{ len: number; at: number }> = ({ len, at }) => {
  const f = useCurrentFrame();
  const shots = ["masud1", "masud3", "masud2", "masud4"];
  const seg = len / shots.length;
  const swaps = [1, 2, 3].map((i) => snapBeat(at + i * seg) - at);
  const si = swaps.filter((s) => f >= s).length;
  const lf = si === 0 ? f : f - swaps[si - 1];
  const next = si < swaps.length ? swaps[si] : 1e9;
  const flipIn = si === 0 ? ease(interpolate(f, [6, 40], [0, 1], cl)) : ease(interpolate(lf, [0, 12], [0, 1], cl));
  const flipOut = io(interpolate(f, [next - 12, next], [0, 1], cl));
  const rotY = (1 - flipIn) * -90 + flipOut * 90 + Math.sin(f / 45) * 5;
  const { w, h } = fit(shots[si], 760, 780);
  return (
    <SceneFade len={len}>
      <Halo cx={560} cy={530} r={470} color={C.blueHi} f={f} />
      <div style={{ position: "absolute", left: 560 - w / 2, top: 520 - h / 2 + Math.sin(f / 30) * 8, perspective: 1800 }}>
        <div style={{ transform: `rotateY(${rotY}deg)` }}><Photo k={shots[si]} w={w} h={h} radius={26} /></div>
      </div>
      <LeaderCard f={f} at={18} kicker="Leading the Frontier" style={{ left: 1000, top: 210 }} />
    </SceneFade>
  );
};

const Call: React.FC<{ len: number; at: number }> = ({ len, at }) => {
  const f = useCurrentFrame();
  const shots = ["masud2", "masud3", "masud1", "masud4"];
  const xs = [-690, -235, 235, 690], ry = [24, 9, -9, -24];
  const hit = snapBeat(Math.round(125.4 * 30)) - at; // "মাসুদ রানা স্যার!" in the song
  const zoom = interpolate(f, [hit, hit + 6, hit + 20], [1, 1.06, 1], cl);
  return (
    <SceneFade len={len}>
      <Burst f={f} at={hit} cx={960} cy={220} />
      <div style={{ position: "absolute", top: 70, width: "100%", textAlign: "center" }}>
        <Kicker text="The Reason Behind Our Success" size={28} style={{ opacity: rise(f, hit - 72, 24) }} />
        <div style={{ fontFamily: "BB", fontSize: 190, lineHeight: 1, marginTop: 18, letterSpacing: "0.04em", opacity: rise(f, hit - 6, 14), transform: `scale(${(0.7 + 0.3 * rise(f, hit - 6, 14)) * zoom})`, filter: `drop-shadow(0 0 40px ${blueA(0.6)})`, ...BRAND_TEXT }}>MASUD RANA SIR</div>
      </div>
      <div style={{ position: "absolute", left: 960, top: 640, perspective: 1800 }}>
        {shots.map((k, i) => {
          const { w, h } = fit(k, 400, 450);
          const p = ease(interpolate(f, [8 + i * 5, 40 + i * 5], [0, 1], cl));
          return (
            <div key={k} style={{ position: "absolute", left: xs[i] - w / 2, top: -h / 2 + Math.sin(f / 26 + i) * 6, opacity: p, transform: `translateY(${(1 - p) * 260}px) rotateY(${ry[i] + (1 - p) * 40}deg)` }}>
              <Photo k={k} w={w} h={h} radius={20} />
            </div>
          );
        })}
      </div>
    </SceneFade>
  );
};

const Samsia: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const { w, h } = fit("samsia", 700, 800);
  const p = ease(interpolate(f, [4, 46], [0, 1], cl));
  const petals = Array.from({ length: 34 }, (_, i) => ({ x: random(`px${i}`) * 1920, sp: 0.6 + random(`ps${i}`) * 1.4, r: 3 + random(`pr${i}`) * 7, ph: random(`pp${i}`) * 6 }));
  return (
    <SceneFade len={len}>
      <AbsoluteFill style={{ background: "radial-gradient(circle 760px at 50% 48%, rgba(247,168,188,0.22), transparent 70%)" }} />
      <svg width={1920} height={1080} style={{ position: "absolute" }}>
        {petals.map((q, i) => { const y = ((f * q.sp * 1.6 + q.ph * 200) % 1200) - 60; return <ellipse key={i} cx={q.x + Math.sin(f / 30 + q.ph) * 40} cy={y} rx={q.r} ry={q.r * 0.6} fill={C.rose} opacity={0.35} transform={`rotate(${f * 2 + i * 20} ${q.x} ${y})`} />; })}
      </svg>
      <Halo cx={960} cy={510} r={500} color={C.rose} f={f} />
      <div style={{ position: "absolute", left: 960 - w / 2, top: 510 - h / 2 + Math.sin(f / 32) * 8, perspective: 1800, opacity: p }}>
        <div style={{ transform: `rotateY(${(1 - p) * 55 + Math.sin(f / 50) * 5}deg) scale(${0.8 + p * 0.2})` }}>
          <Photo k="samsia" w={w} h={h} radius={28} border="rgba(255,225,233,0.9)" glow="rgba(247,168,188,0.55)" />
        </div>
      </div>
    </SceneFade>
  );
};

const Champs: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const a = fit("champ1", 470, 590), b = fit("champ2", 470, 590);
  const pa = ease(interpolate(f, [8, 44], [0, 1], cl)), pb = ease(interpolate(f, [16, 52], [0, 1], cl));
  const cols = [C.red, C.blue, C.green, C.white];
  const conf = Array.from({ length: 90 }, (_, i) => ({ x: random(`cx${i}`) * 1920, sp: 2 + random(`cs${i}`) * 4, w: 6 + random(`cw${i}`) * 8, rot: random(`cr${i}`) * 360, d: random(`cd${i}`) * 40, c: cols[Math.floor(random(`cg${i}`) * 4)] }));
  return (
    <SceneFade len={len}>
      <div style={{ position: "absolute", top: 46, width: "100%" }}><FlipWord text="CHAMPIONS" at={2} size={170} stagger={3} /></div>
      <div style={{ position: "absolute", left: 960 - 300 - a.w / 2, top: 280, perspective: 1600, opacity: pa }}>
        <div style={{ transform: `translateX(${(1 - pa) * -300}px) rotateY(${14 + (1 - pa) * 40}deg)` }}><Photo k="champ1" w={a.w} h={a.h} /></div>
      </div>
      <div style={{ position: "absolute", left: 960 + 300 - b.w / 2, top: 280, perspective: 1600, opacity: pb }}>
        <div style={{ transform: `translateX(${(1 - pb) * 300}px) rotateY(${-14 - (1 - pb) * 40}deg)` }}><Photo k="champ2" w={b.w} h={b.h} /></div>
      </div>
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        {conf.map((c, i) => { const y = (f - c.d) * c.sp * 3 - 40; if (y < -40) return null; return <rect key={i} x={c.x + Math.sin(f / 12 + i) * 30} y={y % 1140} width={c.w} height={c.w * 0.45} fill={c.c} opacity={0.85} transform={`rotate(${c.rot + f * 6} ${c.x} ${y % 1140})`} />; })}
      </svg>
    </SceneFade>
  );
};

// ending card: every face flies into one wall → the network draws → the wall bursts toward camera →
// sails lock with a flash → logo + title + credit
const Finale: React.FC<{ len: number; at: number }> = ({ len, at }) => {
  const f = useCurrentFrame();
  const cols = 6, cw = 296, ch = 248, gap = 14;
  const gw = cols * cw + (cols - 1) * gap, gh = 4 * ch + 3 * gap;
  const flat = ease(interpolate(f, [50, 190], [0, 1], cl));
  const boom = snapBeat(at + 255) - at;     // wall bursts on a beat
  const lock = boom + 40;                     // sails lock
  const centers = ALL.map((_, i) => ({ x: (i % cols) * (cw + gap) + cw / 2, y: Math.floor(i / cols) * (ch + gap) + ch / 2 }));
  const draw = interpolate(f, [110, 220], [0, 1], cl);
  const lineCols = [C.red, C.blueHi, C.green];
  const up = interpolate(f, [lock + 30, lock + 60], [0, 1], { ...cl, easing: io });
  const tAt = lock + 52;
  const out = interpolate(f, [len - 45, len], [1, 0], cl);
  return (
    <SceneFade len={len}>
      <AbsoluteFill style={{ opacity: out }}>
        {/* face wall */}
        <div style={{ position: "absolute", left: 960, top: 540, perspective: 2400 }}>
          <div style={{ position: "absolute", left: -gw / 2, top: -gh / 2, width: gw, height: gh, transformStyle: "preserve-3d", transform: `rotateX(${(1 - flat) * 28}deg) rotateZ(${(1 - flat) * -5}deg) scale(${0.86 + flat * 0.14})` }}>
            {ALL.map((k, i) => {
              const c = centers[i]; const dist = Math.hypot(c.x - gw / 2, c.y - gh / 2) / 1000;
              const p = ease(interpolate(f, [4 + dist * 60 + (i % 3) * 4, 46 + dist * 60 + (i % 3) * 4], [0, 1], cl));
              const b = interpolate(f, [boom + (i % 5) * 1.5, boom + 26 + (i % 5) * 1.5], [0, 1], { ...cl, easing: Easing.in(Easing.cubic) });
              const dx = (c.x - gw / 2) / (gw / 2), dy = (c.y - gh / 2) / (gh / 2);
              if (b >= 1) return null;
              return (
                <div key={k} style={{
                  position: "absolute", left: c.x - cw / 2, top: c.y - ch / 2, opacity: p * (1 - b),
                  transform: `translate3d(${dx * b * 900}px, ${dy * b * 700}px, ${(1 - p) * -1600 + b * 1900}px) rotateY(${(1 - p) * 60 + b * dx * 50}deg) rotateX(${-b * dy * 40}deg)`,
                }}>
                  <Photo k={k} w={cw} h={ch} radius={14} border="rgba(228,242,255,0.6)" glow={blueA(0.2)} />
                </div>
              );
            })}
            <svg width={gw} height={gh} style={{ position: "absolute", left: 0, top: 0, overflow: "visible", opacity: interpolate(f, [boom - 6, boom + 6], [1, 0], cl) }}>
              {centers.slice(1).map((c, i) => {
                const a = centers[i]; const seg = interpolate(draw, [i / centers.length, (i + 1) / centers.length], [0, 1], cl);
                return <line key={i} x1={a.x} y1={a.y} x2={a.x + (c.x - a.x) * seg} y2={a.y + (c.y - a.y) * seg} stroke={lineCols[i % 3]} strokeWidth={2.6} strokeOpacity={0.85} />;
              })}
              {centers.map((c, i) => <circle key={i} cx={c.x} cy={c.y} r={6} fill={C.ice} opacity={draw > i / centers.length ? 0.95 : 0} />)}
            </svg>
          </div>
        </div>
        {/* the burst */}
        <Burst f={f} at={lock} />
        <div style={{ position: "absolute", inset: 0, transform: `translateY(${up * -290}px) scale(${1 - up * 0.74})`, opacity: f < boom ? 0 : 1 - up * 0.8 }}>
          <HeroSails f={f} at={boom + 4} H={560} />
        </div>
        {/* title */}
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", paddingTop: 60 }}>
          <Logo w={280} style={{ opacity: rise(f, tAt, 24), transform: `scale(${0.85 + rise(f, tAt, 24) * 0.15})`, marginBottom: 30 }} />
          <FlipWord text="THE FRONTIER" at={tAt + 10} size={178} sweepAt={tAt + 80} />
          <FlipWord text="CONNECTORS" at={tAt + 24} size={214} sweepAt={tAt + 92} />
          <TriLine w={900 * rise(f, tAt + 56, 30)} style={{ margin: "30px 0 26px" }} />
          <div style={{ fontFamily: "ST", fontSize: 54, color: C.white, opacity: rise(f, tAt + 66, 30), transform: `translateY(${(1 - rise(f, tAt + 66, 30)) * 20}px)` }}>Our Network of Minds  ·  A Journey of Excellence</div>
        </AbsoluteFill>
        <div style={{ position: "absolute", bottom: 46, width: "100%", textAlign: "center", opacity: rise(f, tAt + 120, 30) }}>
          <span style={{ fontFamily: "MO", fontWeight: 500, fontSize: 26, letterSpacing: "0.3em", color: "rgba(247,250,255,0.72)" }}>VIDEO MADE BY </span>
          <span style={{ fontFamily: "MO", fontWeight: 700, fontSize: 26, letterSpacing: "0.3em", color: C.rose }}>SAMSIA KHAN</span>
        </div>
      </AbsoluteFill>
    </SceneFade>
  );
};

// ---------------- 3D lyrics strip (bottom band; never over a photo) ----------------
type Lyric = { s: number; e: number; t: string };
const EXTRUDE = Array.from({ length: 7 }, (_, i) => `0px ${i + 1}px 0 ${i < 3 ? "#0167B1" : "#04305c"}`).join(", ") + ", 0 14px 26px rgba(0,0,0,0.65)";
const Lyrics: React.FC<{ hide: [number, number][] }> = ({ hide }) => {
  const f = useCurrentFrame();
  const L = LYRICS as Lyric[];
  const cur = L.find((l) => f >= l.s * 30 - 6 && f < l.e * 30 + 8);
  if (!cur || hide.some(([a, b]) => f >= a && f < b)) return null;
  const s = cur.s * 30, e = cur.e * 30;
  const words = cur.t.split(" ");
  const per = Math.max(3, Math.min(10, (e - s) * 0.55 / words.length));
  const out = interpolate(f, [e, e + 8], [0, 1], cl);
  const isBn = /[\u0980-\u09FF]/.test(cur.t);
  return (
    <div style={{ position: "absolute", left: 0, right: 0, bottom: 30, height: 96, display: "flex", justifyContent: "center", alignItems: "center", perspective: 900 }}>
      <div style={{ display: "flex", gap: isBn ? 18 : 16, transform: `rotateX(${14 + out * 70}deg)`, transformOrigin: "50% 100%", opacity: 1 - out }}>
        {words.map((w, i) => {
          const p = ease(interpolate(f, [s - 6 + i * per, s + 4 + i * per], [0, 1], cl));
          return (
            <span key={i} style={{
              display: "inline-block", fontFamily: isBn ? "AB" : "MO", fontWeight: 800, fontSize: isBn ? 56 : 50, color: C.white,
              textShadow: EXTRUDE, opacity: p, transform: `translateY(${(1 - p) * 28}px) translateZ(${(1 - p) * -120}px) scale(${0.85 + p * 0.15})`,
              letterSpacing: isBn ? 0 : "0.02em",
            }}>{w}</span>
          );
        })}
      </div>
    </div>
  );
};

const CornerLogo: React.FC<{ intro: number; hideAt: number }> = ({ intro, hideAt }) => {
  const f = useCurrentFrame();
  const o = Math.min(interpolate(f, [intro, intro + 20], [0, 1], cl), interpolate(f, [hideAt, hideAt + 20], [1, 0], cl));
  return <div style={{ position: "absolute", right: 40, top: 32, opacity: o * 0.95 }}><Logo w={170} /></div>;
};

// ---------------- main ----------------
export const Frontier: React.FC<FrontierProps> = ({ music }) => {
  const { durationInFrames } = useVideoConfig();
  const p = plan();
  const fin = p[p.length - 1];
  const S: Record<string, (len: number, at: number) => JSX.Element> = {
    intro: (l) => <Intro len={l} />, title: (l) => <Title len={l} />,
    teamA: (l, a) => <Carousel len={l} at={a} keys={MEMBERS_A} heading="The Minds Behind the Mission" />,
    leader: (l, a) => <Leader len={l} at={a} />,
    teamB: (l, a) => <Carousel len={l} at={a} keys={MEMBERS_B} heading="Every Mind, A Connection" />,
    samsia: (l) => <Samsia len={l} />, call: (l, a) => <Call len={l} at={a} />,
    champs: (l) => <Champs len={l} />, finale: (l, a) => <Finale len={l} at={a} />,
  };
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <Constellation />
      {p.map((s) => <Sequence key={s.id} from={s.at} durationInFrames={s.len}>{S[s.id](s.len, s.at)}</Sequence>)}
      <Lyrics hide={[[0, p[0].len], [fin.at + 240, durationInFrames]]} />
      <CornerLogo intro={p[0].len} hideAt={fin.at - 20} />
      {p.slice(1).map((s) => <Sequence key={`w${s.id}`} from={s.at - 15} durationInFrames={30}><SailWipe /></Sequence>)}
      {music ? <Audio src={staticFile(music)} volume={(fr) => interpolate(fr, [durationInFrames - 45, durationInFrames], [1, 0], cl)} /> : null}
    </AbsoluteFill>
  );
};
