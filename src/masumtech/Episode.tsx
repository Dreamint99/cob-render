// Masum Tech episode engine: illustrated host + countdown scenes + word captions, 16:9 and 9:16 from one spec.
// Spec + VO lengths come from public/masumtech/<id>/props.json (scripts/masumtech_make.py).
// NOTE: never call hooks inside conditional JSX.
import React from "react";
import { AbsoluteFill, Audio, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing, delayRender, continueRender, Loop } from "remotion";
import { useAudioData, visualizeAudio } from "@remotion/media-utils";

export type Scene = { kind: string; label: string; icon: string; title: string; vo: string; n?: number; big?: string; kick?: string; chips?: string[]; stat?: string[]; steps?: string[][]; src: string; frames: number };
export type Spec = { id: string; title: string; scenes: Scene[] };
export const epTotal = (s: Spec) => s.scenes.reduce((a, x) => a + x.frames, 0);

const C = { bg: "#0b1433", bg2: "#121d45", ink: "#f4f6ff", mut: "#aab3d6", cor: "#e8452c", yel: "#f7e463", tea: "#4fc1c6", dark: "#8f2716" };
const H = "Hind", D = "Montserrat";
const fontHandle = typeof document !== "undefined" ? delayRender("fonts") : 0;
if (typeof document !== "undefined") {
  Promise.all(([["Hind", "fonts/HindSiliguri-Bold.ttf", "700"], ["Hind", "fonts/HindSiliguri-SemiBold.ttf", "600"], ["Montserrat", "fonts/Montserrat.ttf", "100 900"]] as const).map(([n, f, w]) => {
    const ff = new FontFace(n, `url(${staticFile(f)})`, { weight: w });
    return ff.load().then(() => document.fonts.add(ff)).catch(() => {});
  })).then(() => continueRender(fontHandle));
}
const bn = (s: number | string) => String(s).replace(/\d/g, (d) => "০১২৩৪৫৬৭৮৯"[+d]);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const Ctx = React.createContext({ u: 19.2, v: false });

const useIn = (delay = 0) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  return spring({ frame: f - delay, fps, config: { damping: 16, mass: 0.7 } });
};
const Rise: React.FC<{ d?: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ d = 0, children, style }) => {
  const p = useIn(d); const { u } = React.useContext(Ctx);
  return <div style={{ opacity: p, transform: `translateY(${(1 - p) * 3 * u}px)`, ...style }}>{children}</div>;
};

const ICONS: Record<string, React.ReactNode> = {
  hook: <><rect x="8" y="22" width="84" height="60" rx="12" fill={C.cor} /><path d="M42 38 L64 52 L42 66Z" fill="#fff" /><rect x="20" y="86" width="60" height="6" rx="3" fill={C.yel} /></>,
  why: <><rect x="12" y="60" width="16" height="28" rx="3" fill={C.tea} /><rect x="36" y="44" width="16" height="44" rx="3" fill={C.tea} /><rect x="60" y="22" width="16" height="66" rx="3" fill={C.cor} /><path d="M14 46 L44 30 L60 36 L86 12" stroke={C.yel} strokeWidth="5" fill="none" strokeLinecap="round" /></>,
  video: <><rect x="28" y="6" width="44" height="88" rx="10" fill={C.ink} /><rect x="33" y="16" width="34" height="62" rx="4" fill={C.bg} /><path d="M44 36 L60 47 L44 58Z" fill={C.cor} /><rect x="33" y="70" width="34" height="4" fill={C.yel} /></>,
  data: <><circle cx="50" cy="50" r="40" fill={C.bg2} stroke={C.tea} strokeWidth="6" /><path d="M50 50 L50 10 A40 40 0 0 1 88 62Z" fill={C.cor} /><path d="M50 50 L88 62 A40 40 0 0 1 30 85Z" fill={C.yel} /></>,
  code: <><rect x="6" y="14" width="88" height="72" rx="10" fill={C.ink} /><rect x="6" y="14" width="88" height="14" rx="7" fill={C.cor} /><path d="M36 44 L24 56 L36 68 M64 44 L76 56 L64 68 M56 40 L44 72" stroke={C.bg} strokeWidth="6" fill="none" strokeLinecap="round" strokeLinejoin="round" /></>,
  mega: <><path d="M14 40 L54 22 L54 78 L14 60Z" fill={C.cor} /><rect x="8" y="38" width="12" height="24" rx="3" fill={C.ink} /><path d="M22 60 L30 86 L40 86 L34 62" fill={C.ink} /><path d="M66 34 C76 42 76 58 66 66 M76 24 C92 38 92 62 76 76" stroke={C.yel} strokeWidth="5" fill="none" strokeLinecap="round" /></>,
  agent: <><path d="M24 26 L50 50 L76 26 M50 50 L50 82 M24 26 L76 26" stroke={C.tea} strokeWidth="4" /><circle cx="24" cy="26" r="12" fill={C.yel} /><circle cx="76" cy="26" r="12" fill={C.yel} /><circle cx="50" cy="82" r="12" fill={C.yel} /><rect x="34" y="36" width="32" height="28" rx="8" fill={C.cor} /><circle cx="43" cy="50" r="4" fill="#fff" /><circle cx="57" cy="50" r="4" fill="#fff" /></>,
  plan: <><rect x="10" y="16" width="80" height="74" rx="10" fill={C.ink} /><rect x="10" y="16" width="80" height="18" rx="9" fill={C.cor} /><text x="50" y="76" textAnchor="middle" fontFamily={D} fontWeight={900} fontSize="36" fill={C.bg}>90</text></>,
};

// animated icon: pops in, then floats; the agent graph pulses its nodes
const Icon: React.FC<{ name: string; size: number }> = ({ name, size }) => {
  const f = useCurrentFrame(); const p = useIn(6);
  const float = Math.sin(f / 18) * size * 0.03;
  return <svg viewBox="0 0 100 100" width={size} height={size} style={{ transform: `translateY(${float}px) scale(${0.6 + 0.4 * p}) rotate(${(1 - p) * -12}deg)`, opacity: p }}>{ICONS[name] || ICONS.hook}</svg>;
};

const Host: React.FC<{ src: string; frames: number }> = ({ src }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const audio = useAudioData(staticFile(src));
  let open = 0;
  if (audio) {
    const vis = visualizeAudio({ fps, frame: f, audioData: audio, numberOfSamples: 16 });
    open = Math.min(1, (vis.slice(1, 6).reduce((a, b) => a + b, 0) / 5) * 9);
  }
  const blink = f % 140 > 134 ? 1 : 0;
  const bob = Math.sin(f / 22) * 1.2;
  return (
    <svg viewBox="0 0 400 520" style={{ width: "100%", height: "100%" }}>
      <defs>
        <linearGradient id="hood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#f0563d" /><stop offset="1" stopColor="#b8321e" /></linearGradient>
        <linearGradient id="skin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#c98b62" /><stop offset="1" stopColor="#a8704c" /></linearGradient>
        <radialGradient id="halo" cx="0.5" cy="0.4" r="0.6"><stop offset="0" stopColor={C.cor} stopOpacity="0.45" /><stop offset="1" stopColor={C.cor} stopOpacity="0" /></radialGradient>
      </defs>
      <ellipse cx="200" cy="260" rx="200" ry="260" fill="url(#halo)" />
      <path d="M40 520 C50 400 110 350 200 345 C290 350 350 400 360 520Z" fill="url(#hood)" />
      <path d="M150 352 L200 420 L250 352 C232 346 168 346 150 352Z" fill={C.dark} />
      <path d="M200 420 L200 520" stroke={C.dark} strokeWidth="4" />
      <circle cx="150" cy="420" r="5" fill={C.yel} /><circle cx="250" cy="420" r="5" fill={C.yel} />
      <rect x="248" y="440" width="62" height="34" rx="9" fill={C.bg} />
      <text x="279" y="464" textAnchor="middle" fontFamily={D} fontWeight={900} fontSize="19" fill="#fff">KM</text>
      <g style={{ transformOrigin: "200px 300px", transform: `rotate(${bob}deg) translateY(${open * 1.5}px)` }}>
        <rect x="172" y="285" width="56" height="70" rx="20" fill="#a0684a" />
        <ellipse cx="200" cy="195" rx="92" ry="110" fill="url(#skin)" />
        <ellipse cx="108" cy="200" rx="14" ry="24" fill="#b47853" /><ellipse cx="292" cy="200" rx="14" ry="24" fill="#a46c4a" />
        <path d="M108 170 C100 90 150 62 205 64 C262 66 300 96 293 170 C282 128 262 112 236 108 C200 120 150 116 128 112 C116 128 110 148 108 170Z" fill="#1a1414" />
        <path d="M112 215 C116 292 160 318 200 318 C240 318 284 292 288 215 C278 250 262 262 248 262 C232 252 168 252 152 262 C138 262 122 250 112 215Z" fill="#1f1816" />
        <path d={`M150 ${150 - open * 4} L182 ${146 - open * 4}`} stroke="#1a1414" strokeWidth="7" strokeLinecap="round" />
        <path d={`M218 ${146 - open * 4} L250 ${150 - open * 4}`} stroke="#1a1414" strokeWidth="7" strokeLinecap="round" />
        <ellipse cx="166" cy="180" rx="9" ry={blink ? 1 : 10} fill="#1a1414" /><ellipse cx="234" cy="180" rx="9" ry={blink ? 1 : 10} fill="#1a1414" />
        {blink ? null : <><circle cx="169" cy="177" r="3" fill="#fff" /><circle cx="237" cy="177" r="3" fill="#fff" /></>}
        <rect x="138" y="158" width="58" height="44" rx="14" fill="none" stroke={C.bg} strokeWidth="5" />
        <rect x="204" y="158" width="58" height="44" rx="14" fill="none" stroke={C.bg} strokeWidth="5" />
        <path d="M196 176 L204 176" stroke={C.bg} strokeWidth="5" />
        <path d="M200 192 C196 214 190 224 200 228" stroke="#8a5638" strokeWidth="4" fill="none" strokeLinecap="round" />
        <path d="M170 256 C190 248 210 248 230 256" stroke="#1a1414" strokeWidth="9" fill="none" strokeLinecap="round" />
        <ellipse cx="200" cy="272" rx={20 - open * 4} ry={3 + open * 14} fill="#5a1f1a" />
      </g>
    </svg>
  );
};

const Captions: React.FC<{ text: string; frames: number }> = ({ text, frames }) => {
  const f = useCurrentFrame(); const { u, v } = React.useContext(Ctx);
  const w = text.split(/\s+/);
  // speech fills the VO length minus the hold; weight words by length so long words take longer
  const speak = Math.max(1, frames - 14);
  const wt = w.map((x) => x.length + 2); const tot = wt.reduce((a, b) => a + b, 0);
  let acc = 0; const at = wt.map((x) => { const s = acc; acc += x; return (s / tot) * speak; });
  let n = at.findIndex((s, i) => f < (at[i + 1] ?? Infinity)); if (n < 0) n = w.length - 1;
  const per = v ? 5 : 7; const c0 = Math.floor(n / per) * per;
  return (
    <div style={{ position: "absolute", left: v ? 5 * u : 5 * u, right: v ? 5 * u : 40 * u, bottom: v ? 7 * u : 4.5 * u, textAlign: v ? "center" : "left",
      fontFamily: H, fontWeight: 700, fontSize: v ? 6.2 * u : 2.9 * u, lineHeight: 1.35, color: C.ink, textShadow: `0 ${0.2 * u}px ${0.8 * u}px #000b` }}>
      {w.slice(c0, c0 + per).map((x, j) => {
        const i = c0 + j; const now = i === n;
        return <span key={i} style={{ opacity: i <= n ? 1 : 0.4, color: now ? C.yel : C.ink, display: "inline-block", transform: now ? "scale(1.06)" : "none", marginRight: "0.28em" }}>{x}</span>;
      })}
    </div>
  );
};

const SceneView: React.FC<{ s: Scene; idx: number; total: number }> = ({ s, idx }) => {
  const f = useCurrentFrame(); const { u, v } = React.useContext(Ctx);
  const big = s.big || bn(s.n ?? "");
  const bigP = interpolate(f, [0, 30], [1.15, 1], { ...clamp, easing: ease });
  const wipe = idx === 0 ? 100 : interpolate(f, [0, 10], [0, 100], clamp);
  const sz = (h: number, vv: number) => (v ? vv : h) * u;
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", right: v ? -10 * u : -2 * u, bottom: v ? 40 * u : -12 * u, fontFamily: D, fontWeight: 900, fontSize: sz(62, 110), lineHeight: 1,
        color: "transparent", WebkitTextStroke: `${0.3 * u}px #ffffff16`, transform: `scale(${bigP})`, transformOrigin: "right bottom" }}>{big}</div>
      <div style={{ position: "absolute", left: v ? 6 * u : 5 * u, right: v ? 6 * u : undefined, top: v ? 20 * u : 11 * u, width: v ? undefined : 54 * u, display: "flex", flexDirection: "column", gap: sz(1.8, 3.6) }}>
        <Rise><div style={{ display: "flex", alignItems: "center", gap: sz(1.2, 2.4), fontFamily: H, fontWeight: 700, fontSize: sz(2.3, 4.8), color: C.yel }}>
          {s.n ? <><div style={{ width: sz(6.4, 13), height: sz(6.4, 13), borderRadius: sz(1.4, 3), background: C.yel, color: C.bg, display: "grid", placeItems: "center", fontFamily: D, fontWeight: 900, fontSize: sz(4, 8.4) }}>{bn(s.n)}</div>নম্বর স্কিল</> : s.kick}
        </div></Rise>
        <Rise d={5}><div style={{ fontFamily: H, fontWeight: 700, fontSize: sz(4.7, 8.6), lineHeight: 1.15, color: C.ink }}>{s.title}</div></Rise>
        {s.steps ? (
          <div style={{ display: "flex", gap: sz(1.2, 2.4), flexDirection: v ? "column" : "row" }}>
            {s.steps.map((x, i) => <Rise key={i} d={14 + i * 10} style={{ flex: 1 }}><div style={{ background: "#ffffff12", borderRadius: sz(1.4, 3), padding: sz(1.5, 3), fontFamily: H, fontWeight: 600, fontSize: sz(2, 4.2), lineHeight: 1.3, color: C.ink }}>
              <div style={{ fontFamily: D, fontWeight: 900, fontSize: sz(3.4, 6.4), color: C.yel }}>{bn(x[0])}</div>{x[1]}</div></Rise>)}
          </div>
        ) : <Icon name={s.icon} size={sz(s.chips && s.stat ? 8 : 10, 22)} />}
        {s.stat ? <Rise d={16}><div style={{ display: "flex", alignItems: "baseline", gap: sz(1.4, 3) }}>
          <div style={{ fontFamily: D, fontWeight: 900, fontSize: sz(7, 14), lineHeight: 1, color: C.cor }}>{s.stat[0]}</div>
          <div style={{ fontFamily: H, fontWeight: 600, fontSize: sz(1.9, 3.8), color: C.mut, maxWidth: sz(28, 60), lineHeight: 1.3 }}>{s.stat[1]}</div></div></Rise> : null}
        {s.chips ? <div style={{ display: "flex", flexWrap: "wrap", gap: sz(1, 2) }}>
          {s.chips.map((c, i) => <Rise key={i} d={20 + i * 5}><div style={{ padding: `${sz(0.6, 1.3)}px ${sz(1.6, 3.2)}px`, borderRadius: 999, border: `${0.15 * u}px solid #ffffff38`, background: "#ffffff0e", fontFamily: c.match(/[a-z]/i) ? D : H, fontWeight: 600, fontSize: sz(1.9, 3.8), color: C.ink }}>{c}</div></Rise>)}
        </div> : null}
      </div>
      <div style={{ position: "absolute", inset: 0, background: C.cor, transform: `translateX(${wipe}%)`, opacity: wipe < 100 ? 1 : 0 }} />
    </AbsoluteFill>
  );
};

export const Episode: React.FC<{ spec: Spec; vertical: boolean }> = ({ spec, vertical }) => {
  const f = useCurrentFrame(); const { width, durationInFrames } = useVideoConfig();
  const u = width / 100, v = vertical;
  const starts: number[] = []; let acc = 0; for (const s of spec.scenes) { starts.push(acc); acc += s.frames; }
  const cur = Math.max(0, starts.findIndex((st, i) => f < st + spec.scenes[i].frames));
  const prog = f / durationInFrames;
  const outro = interpolate(f, [durationInFrames - 20, durationInFrames - 1], [0, 1], clamp);
  return (
    <Ctx.Provider value={{ u, v }}>
      <AbsoluteFill style={{ background: `radial-gradient(120% 90% at 80% 20%, #1b2a6b 0%, ${C.bg} 60%)`, overflow: "hidden" }}>
        <AbsoluteFill style={{ backgroundImage: "linear-gradient(#ffffff0a 1px, transparent 1px), linear-gradient(90deg, #ffffff0a 1px, transparent 1px)", backgroundSize: `${6 * u}px ${6 * u}px`, backgroundPosition: `${-(f * 0.3) % (6 * u)}px 0` }} />
        <Loop durationInFrames={Math.round(82 * 30)}><Audio src={staticFile(`masumtech/${spec.id}/music.mp3`)} volume={0.09} /></Loop>
        {spec.scenes.map((s, i) => (
          <Sequence key={i} from={starts[i]} durationInFrames={s.frames}>
            <SceneView s={s} idx={i} total={spec.scenes.length} />
            <Audio src={staticFile(s.src)} />
            {i > 0 ? <Audio src={staticFile(`masumtech/${spec.id}/whoosh.mp3`)} volume={0.35} /> : null}
            <div style={{ position: "absolute", right: v ? undefined : 3 * u, left: v ? 19 * u : undefined, bottom: v ? 24 * u : 0, width: v ? 62 * u : 34 * u, height: v ? 80 * u : 44 * u }}>
              <Host src={s.src} frames={s.frames} />
            </div>
            <Captions text={s.vo} frames={s.frames} />
          </Sequence>
        ))}
        <div style={{ position: "absolute", left: v ? 6 * u : 3.2 * u, top: v ? 6 * u : 3 * u, display: "flex", alignItems: "center", gap: (v ? 2.4 : 1.2) * u, fontFamily: D, fontWeight: 800, fontSize: (v ? 3.8 : 1.8) * u, color: C.mut }}>
          <div style={{ width: (v ? 8 : 4) * u, height: (v ? 8 : 4) * u, borderRadius: (v ? 2 : 1) * u, background: C.cor, color: "#fff", display: "grid", placeItems: "center", fontWeight: 900, fontSize: (v ? 3.4 : 1.6) * u }}>KM</div>
          Masum Tech
          <div style={{ marginLeft: u, padding: `${0.3 * u}px ${(v ? 2 : 1) * u}px`, borderRadius: 999, background: "#ffffff14", color: C.ink, fontFamily: H, fontWeight: 600, fontSize: (v ? 3 : 1.4) * u }}>{spec.scenes[cur].label}</div>
        </div>
        {v ? null : <div style={{ position: "absolute", right: 3 * u, bottom: 3 * u, background: C.ink, color: C.bg, padding: `${0.8 * u}px ${1.8 * u}px`, borderRadius: u, fontFamily: H, fontWeight: 700, fontSize: 1.8 * u, lineHeight: 1.2,
          opacity: interpolate(f, [20, 35, 260, 280], [0, 1, 1, 0], clamp) }}>কাশিমুদ্দিন মাসুম<div style={{ fontFamily: D, fontWeight: 800, fontSize: 1.2 * u, color: C.cor }}>TECH ENTREPRENEUR</div></div>}
        <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 0.6 * u, background: "#ffffff14" }}><div style={{ height: "100%", width: `${prog * 100}%`, background: C.cor }} /></div>
        <AbsoluteFill style={{ background: C.bg, opacity: outro }} />
      </AbsoluteFill>
    </Ctx.Provider>
  );
};
