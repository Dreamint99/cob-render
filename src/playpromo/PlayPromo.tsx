// Shared Google Play promo engine (1920x1080). One composition, driven by a per-app props JSON
// (work/pp/props/<package>.json, made by work/pp/prep.py). Scenes: hook · 4 features · end card.
import React from "react";
import {
  AbsoluteFill, Audio, Img, Sequence, continueRender, delayRender, interpolate, spring, staticFile,
  useCurrentFrame, useVideoConfig, Easing, CalculateMetadataFunction,
} from "remotion";

type Shot = { src: string; ar: number };
type Feature = { title: string; sub: string; shots: Shot[]; chips: string[] };
type Seg = { vo: string; voSec: number; frames: number };
export type PromoProps = {
  id: string; title: string; sub: string; lang: "en" | "bn"; icon: string; music: string;
  theme: { bg: string; bg2: string; ink: string; accent: string; muted: string; dark: boolean; font: "serif" | "bangla" | "poster" | "sans" };
  hook: { title: string; sub: string; shots: Shot[] }; features: Feature[]; segs: Seg[]; phoneAr: number;
};

// ---------- fonts (local files in the slim public dir work/pppub/fonts) ----------
const FONTS: [string, string, string][] = [
  ["IS", "InstrumentSerif-Regular.ttf", "400"], ["PJ", "PlusJakartaSans-500.ttf", "500"], ["PJ", "PlusJakartaSans-700.ttf", "700"],
  ["PJ", "PlusJakartaSans-800.ttf", "800"], ["AN", "Anton-Regular.ttf", "400"], ["IN", "Inter.ttf", "100 900"],
  ["PO", "Poppins-SemiBold.ttf", "600"], ["PO", "Poppins-Bold.ttf", "700"], ["PO", "Poppins-ExtraBold.ttf", "800"],
  ["AB", "AnekBangla-500.ttf", "500"], ["AB", "AnekBangla-600.ttf", "600"], ["AB", "AnekBangla-700.ttf", "700"], ["AB", "AnekBangla-800.ttf", "800"],
];
if (typeof document !== "undefined") {
  const h = delayRender("fonts");
  Promise.all(FONTS.map(([n, f, w]) => new FontFace(n, `url(${staticFile("fonts/" + f)})`, { weight: w }).load().then((ff) => document.fonts.add(ff))))
    .then(() => continueRender(h)).catch((e) => { console.error(e); continueRender(h); });
}
const fontsFor = (f: PromoProps["theme"]["font"]) => ({
  serif: { head: "IS, serif", headW: 400, body: "PJ, sans-serif", bodyW: 600, upper: false, track: "-0.01em", headScale: 1.12 },
  bangla: { head: "AB, sans-serif", headW: 800, body: "AB, sans-serif", bodyW: 600, upper: false, track: "0", headScale: 1 },
  poster: { head: "AN, sans-serif", headW: 400, body: "IN, sans-serif", bodyW: 600, upper: true, track: "0.005em", headScale: 1.08 },
  sans: { head: "PO, sans-serif", headW: 800, body: "PO, sans-serif", bodyW: 600, upper: false, track: "-0.02em", headScale: 1 },
}[f]);

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const hexA = (hex: string, a: number) => {
  const n = parseInt(hex.slice(1), 16);
  return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a})`;
};

// ---------- building blocks ----------
const Background: React.FC<{ p: PromoProps }> = ({ p }) => {
  const f = useCurrentFrame();
  const t = p.theme;
  const a = t.dark ? 0.55 : 0.5;
  return (
    <AbsoluteFill style={{ background: `linear-gradient(135deg, ${t.bg} 0%, ${t.bg} 45%, ${t.bg2} 100%)` }}>
      <div style={{ position: "absolute", width: 1100, height: 1100, borderRadius: "50%", left: -300 + Math.sin(f / 90) * 80, top: -500 + Math.cos(f / 110) * 60,
        background: `radial-gradient(circle, ${hexA(t.accent, a * 0.55)} 0%, transparent 65%)` }} />
      <div style={{ position: "absolute", width: 1300, height: 1300, borderRadius: "50%", right: -450 + Math.cos(f / 100) * 90, bottom: -650 + Math.sin(f / 120) * 70,
        background: `radial-gradient(circle, ${hexA(t.dark ? "#FFFFFF" : t.accent, t.dark ? 0.1 : 0.35)} 0%, transparent 62%)` }} />
      <AbsoluteFill style={{ backgroundImage: `radial-gradient(${hexA(t.ink, t.dark ? 0.07 : 0.06)} 1.6px, transparent 1.8px)`, backgroundSize: "34px 34px",
        backgroundPosition: `${(f * 0.3) % 34}px 0`, maskImage: "linear-gradient(90deg, black, transparent 70%)", WebkitMaskImage: "linear-gradient(90deg, black, transparent 70%)" }} />
      <AbsoluteFill style={{ background: t.dark ? "radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,.35) 100%)" : "radial-gradient(ellipse at center, transparent 60%, rgba(0,0,0,.06) 100%)" }} />
    </AbsoluteFill>
  );
};

const Phone: React.FC<{ shot: Shot; h: number; ar: number; zoom?: number; dark: boolean }> = ({ shot, h, ar, zoom = 1, dark }) => {
  const bez = Math.round(h * 0.016);
  const w = Math.round((h - 2 * bez) * ar + 2 * bez);
  const r = Math.round(h * 0.062);
  return (
    <div style={{ width: w, height: h, borderRadius: r, background: "#0A0A0C", padding: bez, boxSizing: "border-box", position: "relative",
      boxShadow: `0 ${h * 0.05}px ${h * 0.09}px rgba(0,0,0,${dark ? 0.55 : 0.28}), 0 0 0 2px rgba(255,255,255,${dark ? 0.14 : 0.5}) inset` }}>
      <div style={{ width: "100%", height: "100%", borderRadius: r - bez, overflow: "hidden", position: "relative", background: "#fff" }}>
        <Img src={staticFile(shot.src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "top", transform: `scale(${zoom})`, transformOrigin: "50% 0%" }} />
        <div style={{ position: "absolute", inset: 0, background: "linear-gradient(115deg, rgba(255,255,255,.16) 0%, transparent 28%)" }} />
      </div>
    </div>
  );
};

const Chip: React.FC<{ text: string; p: PromoProps; f: number; at: number; style: React.CSSProperties }> = ({ text, p, f, at, style }) => {
  const { fps } = useVideoConfig();
  const s = spring({ frame: f - at, fps, config: { damping: 14, mass: 0.7 } });
  const fo = fontsFor(p.theme.font);
  const t = p.theme;
  return (
    <div style={{ position: "absolute", ...style, transform: `translateY(${(1 - s) * 30}px) scale(${0.7 + 0.3 * s})`, opacity: s,
      display: "flex", alignItems: "center", gap: 14, padding: "16px 28px 16px 20px", borderRadius: 999,
      background: t.dark ? "rgba(255,255,255,0.96)" : t.ink, color: t.dark ? "#111" : "#fff",
      fontFamily: fo.body, fontWeight: 700, fontSize: 32, whiteSpace: "nowrap", boxShadow: "0 18px 40px rgba(0,0,0,.28)" }}>
      <div style={{ width: 30, height: 30, borderRadius: "50%", background: t.accent, display: "flex", alignItems: "center", justifyContent: "center" }}>
        <svg width="18" height="18" viewBox="0 0 24 24"><path d="M5 12.5l4.2 4.2L19 7" stroke={t.dark && !isLight(t.accent) ? "#fff" : "#111"} strokeWidth="3.4" fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
      </div>
      {text}
    </div>
  );
};
const isLight = (hex: string) => {
  const n = parseInt(hex.slice(1), 16);
  return ((n >> 16) & 255) * 0.299 + ((n >> 8) & 255) * 0.587 + (n & 255) * 0.114 > 160;
};

const Rise: React.FC<{ f: number; at: number; children: React.ReactNode; dist?: number }> = ({ f, at, children, dist = 60 }) => {
  const { fps } = useVideoConfig();
  const s = spring({ frame: f - at, fps, config: { damping: 18, mass: 0.8 } });
  return <div style={{ transform: `translateY(${(1 - s) * dist}px)`, opacity: interpolate(s, [0, 0.6], [0, 1], clamp) }}>{children}</div>;
};

const Brand: React.FC<{ p: PromoProps; size?: number }> = ({ p, size = 84 }) => {
  const fo = fontsFor(p.theme.font);
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 22 }}>
      <Img src={staticFile(p.icon)} style={{ width: size, height: size, borderRadius: size * 0.23, boxShadow: "0 10px 26px rgba(0,0,0,.25)" }} />
      <div style={{ fontFamily: p.lang === "bn" ? "PO, sans-serif" : fo.body, fontWeight: 700, fontSize: size * 0.46, color: p.theme.ink, letterSpacing: "-0.01em" }}>{p.title}</div>
    </div>
  );
};

// Text block: kicker, big title, sub
const Caption: React.FC<{ p: PromoProps; f: number; kicker?: string; title: string; sub: string; size: number; width: number }> = ({ p, f, kicker, title, sub, size, width }) => {
  const fo = fontsFor(p.theme.font);
  const t = p.theme;
  const fs = size * fo.headScale;
  return (
    <div style={{ width }}>
      {kicker && (
        <Rise f={f} at={2}>
          <div style={{ display: "inline-block", fontFamily: "PO, sans-serif", fontWeight: 700, fontSize: 28, letterSpacing: "0.12em", color: t.dark ? t.accent : t.ink,
            background: t.dark ? hexA(t.accent, 0.14) : t.accent, padding: "8px 18px", borderRadius: 10, marginBottom: 30 }}>{kicker}</div>
        </Rise>
      )}
      <Rise f={f} at={kicker ? 5 : 0} dist={80}>
        <div style={{ fontFamily: fo.head, fontWeight: fo.headW, fontSize: fs, lineHeight: p.lang === "bn" ? 1.22 : fo.upper ? 0.98 : 1.04, color: t.ink,
          letterSpacing: fo.track, textTransform: fo.upper ? "uppercase" : "none" }}>{title}</div>
      </Rise>
      <Rise f={f} at={kicker ? 11 : 6}>
        <div style={{ marginTop: 34, display: "flex", gap: 18, alignItems: "flex-start" }}>
          <div style={{ width: 8, alignSelf: "stretch", borderRadius: 4, background: t.accent, flexShrink: 0 }} />
          <div style={{ fontFamily: fo.body, fontWeight: fo.bodyW, fontSize: size * 0.4, lineHeight: 1.35, color: t.muted }}>{sub}</div>
        </div>
      </Rise>
    </div>
  );
};

// Exit: everything eases out in the last frames of a scene
const useExit = (len: number) => {
  const f = useCurrentFrame();
  const e = interpolate(f, [len - 9, len], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  return { opacity: 1 - e, transform: `scale(${1 - e * 0.04})` };
};

const PhonePair: React.FC<{ p: PromoProps; shots: Shot[]; f: number; side: "left" | "right"; h: number; from: number }> = ({ p, shots, f, side, h, from }) => {
  const { fps } = useVideoConfig();
  const s1 = spring({ frame: f - 0, fps, config: { damping: 16, mass: 0.9 } });
  const s2 = spring({ frame: f - 6, fps, config: { damping: 18, mass: 1 } });
  const dir = side === "right" ? 1 : -1;
  const float = Math.sin((f + from) / 26) * 8;
  const zoom = interpolate(f, [0, 220], [1, 1.05], clamp);
  return (
    <>
      {shots[1] && (
        <div style={{ position: "absolute", left: "50%", top: "50%", transform: `translate(-50%,-50%) translateX(${dir * (h * 0.28) + (1 - s2) * dir * 500}px) translateY(${30 - float * 0.6}px) rotate(${dir * 7 * s2}deg) scale(0.84)`, opacity: s2 * 0.95 }}>
          <Phone shot={shots[1]} h={h} ar={p.phoneAr} dark={p.theme.dark} />
        </div>
      )}
      <div style={{ position: "absolute", left: "50%", top: "50%", transform: `translate(-50%,-50%) translateX(${(1 - s1) * dir * 700}px) translateY(${float}px) rotate(${(1 - s1) * dir * 12}deg)` }}>
        <Phone shot={shots[0]} h={h} ar={p.phoneAr} zoom={zoom} dark={p.theme.dark} />
      </div>
    </>
  );
};

// ---------- scenes ----------
const Hook: React.FC<{ p: PromoProps; len: number }> = ({ p, len }) => {
  const f = useCurrentFrame();
  const ex = useExit(len);
  return (
    <AbsoluteFill style={ex}>
      <div style={{ position: "absolute", left: 130, top: 110 }}><Rise f={f} at={0} dist={30}><Brand p={p} /></Rise></div>
      <div style={{ position: "absolute", left: 130, top: 0, bottom: 0, display: "flex", alignItems: "center" }}>
        <Caption p={p} f={f} title={p.hook.title} sub={p.hook.sub} size={p.lang === "bn" ? 112 : 124} width={940} />
      </div>
      <div style={{ position: "absolute", left: 1080, top: 0, width: 760, height: 1080 }}>
        <PhonePair p={p} shots={p.hook.shots} f={f} side="right" h={920} from={0} />
      </div>
    </AbsoluteFill>
  );
};

const FeatureScene: React.FC<{ p: PromoProps; i: number; len: number }> = ({ p, i, len }) => {
  const f = useCurrentFrame();
  const ft = p.features[i];
  const ex = useExit(len);
  const textLeft = i % 2 === 0;
  const kicker = `0${i + 1} / 0${p.features.length}`;
  const phoneX = textLeft ? 1060 : 120;
  const textX = textLeft ? 130 : 1000;
  return (
    <AbsoluteFill style={ex}>
      <div style={{ position: "absolute", left: textX, top: 0, bottom: 0, display: "flex", alignItems: "center" }}>
        <Caption p={p} f={f} kicker={kicker} title={ft.title} sub={ft.sub} size={p.lang === "bn" ? 104 : 108} width={800} />
      </div>
      <div style={{ position: "absolute", left: phoneX, top: 0, width: 760, height: 1080 }}>
        <PhonePair p={p} shots={ft.shots} f={f} side={textLeft ? "right" : "left"} h={900} from={i * 40} />
        {ft.chips.slice(0, 3).map((c, k) => (
          <Chip key={k} text={c} p={p} f={f} at={16 + k * 9}
            style={textLeft ? { left: -40 - (k % 2) * 30, top: 250 + k * 150 } : { right: -40 - (k % 2) * 30, top: 250 + k * 150 }} />
        ))}
      </div>
      {/* progress dots */}
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 46, display: "flex", justifyContent: "center", gap: 12 }}>
        {p.features.map((_, k) => (
          <div key={k} style={{ width: k === i ? 44 : 12, height: 12, borderRadius: 6, background: k === i ? p.theme.accent : hexA(p.theme.ink, 0.25) }} />
        ))}
      </div>
    </AbsoluteFill>
  );
};

const PlayLogo: React.FC<{ s: number }> = ({ s }) => (
  <svg width={s} height={s * 1.1} viewBox="0 0 40 44">
    <path d="M2 2 L24 22 L2 42 Q0 41 0 38 V6 Q0 3 2 2Z" fill="#00D7FE" />
    <path d="M2 2 Q4 1 6 2 L31 16 L24 22Z" fill="#00F076" />
    <path d="M2 42 L24 22 L31 28 L6 42 Q4 43 2 42Z" fill="#FF3A44" />
    <path d="M31 16 L38 20 Q40 22 38 24 L31 28 L24 22Z" fill="#FFD400" />
  </svg>
);

const EndCard: React.FC<{ p: PromoProps }> = ({ p }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = p.theme;
  const fo = fontsFor(t.font);
  const si = spring({ frame: f, fps, config: { damping: 12, mass: 0.8 } });
  const sb = spring({ frame: f - 16, fps, config: { damping: 14 } });
  const glow = 0.5 + 0.5 * Math.sin(f / 10);
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
      <div style={{ position: "absolute", width: 900, height: 900, borderRadius: "50%", background: `radial-gradient(circle, ${hexA(t.accent, 0.35)} 0%, transparent 60%)`, transform: `scale(${0.8 + si * 0.3})` }} />
      <Img src={staticFile(p.icon)} style={{ width: 250, height: 250, borderRadius: 58, transform: `scale(${si}) rotate(${(1 - si) * -10}deg)`, boxShadow: "0 30px 70px rgba(0,0,0,.35)" }} />
      <Rise f={f} at={6}>
        <div style={{ marginTop: 46, fontFamily: p.lang === "bn" ? "PO, sans-serif" : fo.head, fontWeight: p.lang === "bn" ? 800 : fo.headW, fontSize: 118 * (p.lang === "bn" ? 1 : fo.headScale),
          color: t.ink, letterSpacing: fo.track, textTransform: fo.upper ? "uppercase" : "none", lineHeight: 1 }}>{p.title}</div>
      </Rise>
      <Rise f={f} at={10}>
        <div style={{ marginTop: 18, fontFamily: p.lang === "bn" ? "PO, sans-serif" : fo.body, fontWeight: 600, fontSize: 46, color: t.muted }}>{p.sub}</div>
      </Rise>
      <div style={{ marginTop: 56, transform: `translateY(${(1 - sb) * 40}px) scale(${0.9 + 0.1 * sb})`, opacity: sb,
        display: "flex", alignItems: "center", gap: 26, background: "#000", border: "3px solid #A6A6A6", borderRadius: 26, padding: "22px 48px 22px 38px",
        boxShadow: `0 0 ${30 + glow * 30}px ${hexA(t.accent, 0.45)}` }}>
        <PlayLogo s={70} />
        <div style={{ color: "#fff", fontFamily: "PO, sans-serif", lineHeight: 1 }}>
          <div style={{ fontSize: 26, fontWeight: 600, letterSpacing: "0.04em" }}>GET IT ON</div>
          <div style={{ fontSize: 60, fontWeight: 600, marginTop: 6, letterSpacing: "-0.01em" }}>Google Play</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// diagonal accent sweep that hides each cut
const Sweep: React.FC<{ p: PromoProps }> = ({ p }) => {
  const f = useCurrentFrame();
  const x = interpolate(f, [0, 16], [-1400, 2600], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", top: -300, height: 1700, width: 520, left: x, transform: "skewX(-18deg)", background: p.theme.accent, opacity: 0.95 }} />
      <div style={{ position: "absolute", top: -300, height: 1700, width: 140, left: x - 220, transform: "skewX(-18deg)", background: p.theme.accent, opacity: 0.4 }} />
    </AbsoluteFill>
  );
};

export const PlayPromo: React.FC<PromoProps> = (p) => {
  const { durationInFrames } = useVideoConfig();
  const f = useCurrentFrame();
  const starts: number[] = [];
  p.segs.reduce((a, s) => (starts.push(a), a + s.frames), 0);
  const endStart = starts[5];
  // music: under VO, lifts on the end card after its line, fades out
  const vol = interpolate(f, [0, 12, endStart + 20, endStart + 40, durationInFrames - 30, durationInFrames - 2], [0, 0.2, 0.2, 0.42, 0.42, 0], clamp);
  return (
    <AbsoluteFill>
      <Background p={p} />
      <Audio src={staticFile(p.music)} volume={vol} loop />
      {p.segs.map((s, i) => (
        <Sequence key={i} from={starts[i]} durationInFrames={s.frames}>
          {i === 0 ? <Hook p={p} len={s.frames} /> : i === 5 ? <EndCard p={p} /> : <FeatureScene p={p} i={i - 1} len={s.frames} />}
          <Sequence from={i === 0 ? 4 : 8}><Audio src={staticFile(s.vo)} volume={1} /></Sequence>
        </Sequence>
      ))}
      {starts.slice(1).map((st, i) => (
        <Sequence key={"w" + i} from={st - 8} durationInFrames={18}>
          <Sweep p={p} />
          <Audio src={staticFile("sfx/whoosh.mp3")} volume={0.35} />
        </Sequence>
      ))}
      <Sequence from={endStart + 14} durationInFrames={40}><Audio src={staticFile("sfx/shimmer.mp3")} volume={0.35} /></Sequence>
    </AbsoluteFill>
  );
};

export const calcMeta: CalculateMetadataFunction<PromoProps> = ({ props }) => ({
  durationInFrames: props.segs.reduce((a, s) => a + s.frames, 0),
});
