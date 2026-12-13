import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { C, F, clamp, lerp } from "./theme";

// Kinetic keyword punch — big word(s) that land with the speaker's emphasis.
export type Punch = { t: number; dur: number; text: string; style?: "pop" | "stamp" | "gold" | "side"; sub?: string; pos?: "top" | "center" | "bottom" | "left" | "right" };
export const PunchText: React.FC<{ p: Punch }> = ({ p }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const len = Math.round(p.dur * fps);
  const sp = spring({ frame: f, fps, config: { damping: 11, stiffness: 170, mass: 0.7 } });
  const out = interpolate(f, [len - 8, len], [1, 0], clamp);
  const style = p.style ?? "pop";
  const pos = p.pos ?? "top";
  const box: React.CSSProperties = pos === "center" ? { left: 0, right: 0, top: 0, bottom: 0, display: "flex", alignItems: "center", justifyContent: "center" }
    : pos === "bottom" ? { left: 0, right: 0, bottom: 190, display: "flex", justifyContent: "center" }
    : pos === "left" ? { left: 90, top: 0, bottom: 0, display: "flex", alignItems: "center" }
    : pos === "right" ? { right: 90, top: 0, bottom: 0, display: "flex", alignItems: "center" }
    : { left: 0, right: 0, top: 80, display: "flex", justifyContent: "center" };
  if (style === "stamp") {
    const s = interpolate(sp, [0, 1], [2.4, 1]);
    return (
      <AbsoluteFill style={{ opacity: out }}>
        <div style={{ position: "absolute", ...box }}>
          <div style={{ transform: `scale(${s}) rotate(-6deg)`, opacity: Math.min(1, f / 4), border: `8px solid ${C.red}`, padding: "6px 34px", borderRadius: 12, fontFamily: F.bold, fontSize: 96, color: C.red, background: "rgba(255,248,235,0.88)", boxShadow: "0 18px 40px rgba(0,0,0,0.35)" }}>{p.text}</div>
        </div>
      </AbsoluteFill>
    );
  }
  if (style === "gold") {
    return (
      <AbsoluteFill style={{ opacity: out }}>
        <div style={{ position: "absolute", ...box, flexDirection: "column", alignItems: "center" }}>
          <div style={{ fontFamily: F.bold, fontSize: 120, lineHeight: 1.1, background: `linear-gradient(180deg, #FFF3C4, ${C.gold} 55%, #9A6A12)`, WebkitBackgroundClip: "text", color: "transparent", filter: "drop-shadow(0 8px 18px rgba(0,0,0,0.55))", transform: `scale(${interpolate(sp, [0, 1], [0.6, 1])})`, opacity: sp }}>{p.text}</div>
          {p.sub && <div style={{ fontFamily: F.body, fontSize: 44, color: "#fff", textShadow: "0 3px 12px rgba(0,0,0,0.8)", opacity: lerp(f, 8, 20, 0, 1) }}>{p.sub}</div>}
        </div>
      </AbsoluteFill>
    );
  }
  if (style === "side") {
    const x = interpolate(sp, [0, 1], [pos === "right" ? 120 : -120, 0]);
    return (
      <AbsoluteFill style={{ opacity: out }}>
        <div style={{ position: "absolute", ...box }}>
          <div style={{ transform: `translateX(${x}px)`, opacity: sp, maxWidth: 640 }}>
            <div style={{ fontFamily: F.bold, fontSize: 80, lineHeight: 1.15, color: "#fff", textShadow: "0 6px 24px rgba(0,0,0,0.75)" }}>{p.text}</div>
            <div style={{ width: 160 * sp, height: 8, background: C.gold, borderRadius: 4, marginTop: 12 }} />
            {p.sub && <div style={{ fontFamily: F.body, fontSize: 40, color: "#F3E6C8", marginTop: 12, textShadow: "0 3px 12px rgba(0,0,0,0.8)" }}>{p.sub}</div>}
          </div>
        </div>
      </AbsoluteFill>
    );
  }
  // pop: words rise one by one with a highlighter swipe
  const words = p.text.split(" ");
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <div style={{ position: "absolute", ...box }}>
        <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: "0 22px", maxWidth: 1500 }}>
          {words.map((w, i) => {
            const s = spring({ frame: f - i * 3, fps, config: { damping: 12, stiffness: 200 } });
            const hi = w.startsWith("*");
            return (
              <span key={i} style={{ position: "relative", display: "inline-block", fontFamily: F.bold, fontSize: 92, color: hi ? C.night : "#fff", transform: `translateY(${(1 - s) * 50}px) scale(${0.8 + 0.2 * s})`, opacity: s, textShadow: hi ? "none" : "0 6px 22px rgba(0,0,0,0.75), 0 0 2px rgba(0,0,0,0.9)", padding: hi ? "0 18px" : 0 }}>
                {hi && <span style={{ position: "absolute", inset: "12% 0 8% 0", background: C.gold, transformOrigin: "left", transform: `scaleX(${lerp(f, 6 + i * 3, 16 + i * 3, 0, 1)}) skewX(-8deg)`, borderRadius: 8, zIndex: -1 }} />}
                {hi ? w.slice(1) : w}
              </span>
            );
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Location / fact lower third
export type Tag = { t: number; dur: number; title: string; sub?: string };
export const LowerThird: React.FC<{ tag: Tag }> = ({ tag }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const len = Math.round(tag.dur * fps);
  const inU = lerp(f, 0, 16, 0, 1), outU = lerp(f, len - 14, len, 0, 1);
  const w = inU * (1 - outU);
  return (
    <div style={{ position: "absolute", left: 90, bottom: 120, display: "flex", alignItems: "stretch", opacity: w > 0.02 ? 1 : 0 }}>
      <div style={{ width: 12, background: C.red, transform: `scaleY(${w})`, borderRadius: 3 }} />
      <div style={{ overflow: "hidden", clipPath: `inset(0 ${100 - w * 100}% 0 0)` }}>
        <div style={{ background: "linear-gradient(90deg, rgba(14,11,8,0.88), rgba(14,11,8,0.55))", padding: "12px 30px 14px 24px", backdropFilter: "blur(6px)" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14, fontFamily: F.bold, fontSize: 50, color: "#fff" }}>
            <svg width="34" height="44" viewBox="0 0 24 32"><path d="M12 0C5.4 0 0 5.4 0 12c0 9 12 20 12 20s12-11 12-20C24 5.4 18.6 0 12 0z" fill={C.red} /><circle cx="12" cy="12" r="5" fill="#fff" /></svg>
            {tag.title}
          </div>
          {tag.sub && <div style={{ fontFamily: F.semi, fontSize: 30, color: C.goldLight, marginTop: 2 }}>{tag.sub}</div>}
        </div>
      </div>
    </div>
  );
};

// Chapter card — short, cinematic, over picture
export type Chapter = { t: number; num: string; title: string };
export const ChapterCard: React.FC<{ c: Chapter }> = ({ c }) => {
  const f = useCurrentFrame();
  const len = 75;
  const u = lerp(f, 0, 18, 0, 1), o = interpolate(f, [len - 12, len], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ opacity: o }}>
      <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(10,8,6,0.85) 0%, rgba(10,8,6,0.35) 55%, rgba(10,8,6,0) 80%)", opacity: u }} />
      <div style={{ position: "absolute", left: 120, top: 400 }}>
        <div style={{ fontFamily: F.semi, fontSize: 34, color: C.gold, opacity: u }}>অধ্যায় {c.num}</div>
        <div style={{ fontFamily: F.serif, fontSize: 96, color: "#fff", lineHeight: 1.15, clipPath: `inset(0 ${100 - u * 100}% 0 0)`, textShadow: "0 6px 30px rgba(0,0,0,0.6)" }}>{c.title}</div>
        <div style={{ height: 4, width: 420 * u, background: C.gold, marginTop: 16 }} />
      </div>
    </AbsoluteFill>
  );
};

// Word-synced captions (bottom), phrase at a time, active word in gold.
export type Word = { w: string; start: number; end: number };
export const Captions: React.FC<{ phrases: Word[][]; hide: (t: number) => boolean }> = ({ phrases, hide }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = f / fps;
  const ph = phrases.find((p) => t >= p[0].start - 0.05 && t <= p[p.length - 1].end + 0.25);
  if (!ph || hide(t)) return null;
  const a = ph[0].start;
  const inU = interpolate(t, [a - 0.05, a + 0.1], [0, 1], clamp);
  return (
    <div style={{ position: "absolute", left: 0, right: 0, bottom: 70, display: "flex", justifyContent: "center" }}>
      <div style={{ maxWidth: 1500, textAlign: "center", padding: "8px 26px", borderRadius: 14, background: "rgba(10,8,6,0.42)", opacity: inU, transform: `translateY(${(1 - inU) * 10}px)` }}>
        {ph.map((w, i) => {
          const on = t >= w.start && t < w.end + 0.08;
          const past = t >= w.end;
          return <span key={i} style={{ fontFamily: F.body, fontSize: 52, lineHeight: 1.3, color: on ? C.goldLight : past ? "#FFFFFF" : "rgba(255,255,255,0.78)", textShadow: "0 3px 10px rgba(0,0,0,0.9)", marginRight: 14, display: "inline-block", transform: on ? "scale(1.08)" : "none" }}>{w.w}</span>;
        })}
      </div>
    </div>
  );
};
