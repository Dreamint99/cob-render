// Real Masum brand stills: YouTube thumbnail (1280x720) and channel banner (2560x1440).
// Same look as the reels: near-black, warm white, one orange accent, Anek Bangla + Inter.
// Stills: npx remotion still src/masumtech/brand/index.ts RM-thumb out.png --props=<json> --public-dir=public
import React from "react";
import { AbsoluteFill, Img, staticFile, delayRender, continueRender } from "remotion";

const BG = "#08080A", INK = "#F4F1EC", MUT = "#8B8883", ACC = "#FF5A1F";
const IC: Record<string, string> = {
  eye: "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 15a3 3 0 100-6 3 3 0 000 6z",
  eyeoff: "M3 3l18 18M10.6 6.1A9.6 9.6 0 0112 6c6 0 10 6 10 6a17 17 0 01-3 3.6M6.6 6.6C3.9 8.3 2 12 2 12s4 7 10 7a9.7 9.7 0 004.5-1.1",
  mic: "M12 3a3 3 0 00-3 3v6a3 3 0 006 0V6a3 3 0 00-3-3zM5 11a7 7 0 0014 0M12 18v3",
  pin: "M12 22s7-6.5 7-12a7 7 0 00-14 0c0 5.5 7 12 7 12zM12 12.5a2.5 2.5 0 100-5 2.5 2.5 0 000 5z",
  lock: "M6 11h12v10H6zM8.5 11V7.5a3.5 3.5 0 017 0V11", bolt: "M13 2L4 14h7l-1 8 9-12h-7z",
  shield: "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z",
};
const useFonts = () => {
  const [h] = React.useState(() => delayRender("fonts"));
  React.useEffect(() => {
    Promise.all([["Anek", "AnekBangla.ttf", "100 800"], ["InterV", "Inter.ttf", "100 900"]].map(([n, f, w]) => {
      const ff = new FontFace(n, `url(${staticFile(`masumtech/ep01/fonts/${f}`)})`, { weight: w });
      return ff.load().then(() => document.fonts.add(ff)).catch(() => {});
    })).then(() => continueRender(h));
  }, [h]);
};
const bn = (w = 700, wd = 100): React.CSSProperties => ({ fontFamily: "Anek", fontWeight: w, fontVariationSettings: `"wdth" ${wd}` });
const Hl: React.FC<{ text: string; hl?: string }> = ({ text, hl }) => {
  if (!hl || !text.includes(hl)) return <>{text}</>;
  const [a, b] = text.split(hl);
  return <>{a}<span style={{ color: ACC }}>{hl}</span>{b}</>;
};
const Glyph: React.FC<{ n: string; s: number; c: string; w?: number }> = ({ n, s, c, w = 1.8 }) =>
  <svg width={s} height={s} viewBox="0 0 24 24" fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round"><path d={IC[n] || IC.bolt} /></svg>;

export type ThumbProps = { kicker: string; l1: string; l2?: string; hl?: string; sub?: string; icon: string; photo?: string };
export const Thumb: React.FC<ThumbProps> = ({ kicker, l1, l2, hl, sub, icon, photo }) => {
  useFonts();
  return <AbsoluteFill style={{ background: BG, overflow: "hidden" }}>
    {photo ? <>
      <Img src={staticFile(photo)} style={{ position: "absolute", right: 0, top: 0, width: 760, height: 720, objectFit: "cover" }} />
      <AbsoluteFill style={{ background: "linear-gradient(90deg, #08080A 0%, #08080A 40%, rgba(8,8,10,.75) 55%, rgba(8,8,10,0) 80%)" }} />
    </> : null}
    <AbsoluteFill style={{ background: "radial-gradient(50% 70% at 82% 50%, rgba(255,90,31,.35) 0%, rgba(255,90,31,.06) 45%, transparent 70%)" }} />
    <AbsoluteFill style={{ backgroundImage: "radial-gradient(rgba(255,255,255,.06) 1.5px, transparent 1.5px)", backgroundSize: "34px 34px" }} />
    {photo ? null : <div style={{ position: "absolute", right: 70, top: 150, width: 420, height: 420, borderRadius: 210, background: "radial-gradient(circle at 40% 35%, #FF7A3D, #E0440F 60%, #8a2508)",
      boxShadow: "0 0 0 18px rgba(255,90,31,.14), 0 0 0 40px rgba(255,90,31,.06), 0 40px 120px rgba(255,90,31,.45)", display: "grid", placeItems: "center" }}>
      <Glyph n={icon} s={250} c="#120A06" />
    </div>}
    <div style={{ position: "absolute", left: 64, top: 64, padding: "10px 22px", borderRadius: 999, border: `2px solid ${ACC}`, color: ACC, ...bn(650), fontSize: 30 }}>{kicker}</div>
    <div style={{ position: "absolute", left: 60, top: 150, width: 800, whiteSpace: "nowrap", ...bn(800, 88), fontSize: Math.min(124, Math.round(1500 / Math.max(l1.length, (l2 || "").length))), lineHeight: 1.08, color: INK, letterSpacing: -1, textShadow: "0 8px 40px rgba(0,0,0,.6)" }}>
      <div><Hl text={l1} hl={hl} /></div>{l2 ? <div><Hl text={l2} hl={hl} /></div> : null}
    </div>
    {sub ? <div style={{ position: "absolute", left: 64, top: l2 ? 450 : 320, display: "flex", alignItems: "center", gap: 14, padding: "14px 26px", borderRadius: 18, background: INK, color: BG, ...bn(700), fontSize: 42 }}>{sub}</div> : null}
    <div style={{ position: "absolute", left: 64, bottom: 50, display: "flex", alignItems: "center", gap: 16 }}>
      <Img src={staticFile("masumtech/ep01/logo.svg")} style={{ width: 64, height: 64 }} />
      <div style={{ fontFamily: "InterV", fontWeight: 700, fontSize: 30, color: INK }}>Real Masum</div>
    </div>
  </AbsoluteFill>;
};

export const Banner: React.FC = () => {
  useFonts();
  // safe area for all devices: 1546x423 centred
  return <AbsoluteFill style={{ background: BG, overflow: "hidden" }}>
    <AbsoluteFill style={{ background: "radial-gradient(35% 45% at 70% 50%, rgba(255,90,31,.28) 0%, transparent 70%), radial-gradient(30% 40% at 20% 60%, rgba(255,255,255,.05) 0%, transparent 70%)" }} />
    <AbsoluteFill style={{ backgroundImage: "radial-gradient(rgba(255,255,255,.06) 2px, transparent 2px)", backgroundSize: "48px 48px" }} />
    <div style={{ position: "absolute", left: 507, top: 508, width: 1546, height: 423, display: "flex", alignItems: "center", gap: 56 }}>
      <Img src={staticFile("masumtech/ep01/logo.svg")} style={{ width: 300, height: 300 }} />
      <div>
        <div style={{ fontFamily: "InterV", fontWeight: 800, fontSize: 132, lineHeight: 1, color: INK, letterSpacing: -3 }}>Real Masum</div>
        <div style={{ ...bn(650), fontSize: 58, color: INK, marginTop: 18 }}>সহজ বাংলায় <span style={{ color: ACC }}>টেক, AI</span> আর ডিজিটাল নিরাপত্তা</div>
        <div style={{ ...bn(500), fontSize: 40, color: MUT, marginTop: 14 }}>প্রতিদিন নতুন ভিডিও · @realmasum27</div>
      </div>
    </div>
  </AbsoluteFill>;
};
