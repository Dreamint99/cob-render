import React from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame } from "remotion";
import { C, F, clamp, lerp } from "./theme";

// Cold-open title over the first shots: letterbox, salt sparkles, two-line title.
export const Intro: React.FC<{ len: number; kicker?: string; title?: string; sub?: string }> = ({ len, kicker = "এক দেশের গল্প", title = "অস্ট্রিয়া", sub = "লবণ দিয়ে যেভাবে বড়লোক হলো" }) => {
  const f = useCurrentFrame();
  const bars = lerp(f, 0, 20, 0, 1) * interpolate(f, [len - 15, len], [1, 0], clamp);
  const tIn = lerp(f, 10, 34, 0, 1), sIn = lerp(f, 26, 48, 0, 1);
  const out = interpolate(f, [len - 15, len], [1, 0], clamp);
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 120 * bars, background: "#000" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 120 * bars, background: "#000" }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0.55), rgba(0,0,0,0.15) 70%)", opacity: tIn * out }} />
      {new Array(40).fill(0).map((_, i) => {
        const x = random(`ix${i}`) * 1920, y0 = random(`iy${i}`) * 1080, s = 3 + random(`is${i}`) * 6;
        const tw = 0.5 + 0.5 * Math.sin(f / 5 + i);
        return <div key={i} style={{ position: "absolute", left: x, top: y0 - f * (0.4 + random(`iv${i}`)), width: s, height: s, background: "#fff", transform: `rotate(${f * 3 + i * 20}deg)`, opacity: tw * 0.7 * tIn * out, boxShadow: "0 0 8px #fff" }} />;
      })}
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: out }}>
        <div style={{ fontFamily: F.semi, fontSize: 36, color: C.goldLight, opacity: tIn, marginBottom: 28 }}>{kicker}</div>
        <div style={{ fontFamily: F.bold, fontSize: 190, lineHeight: 1.05, color: "#fff", opacity: tIn, transform: `scale(${interpolate(tIn, [0, 1], [1.25, 1])})`, textShadow: "0 10px 40px rgba(0,0,0,0.7)" }}>{title}</div>
        <div style={{ fontFamily: F.serif, fontSize: 72, color: "#fff", clipPath: `inset(0 ${100 - sIn * 100}% 0 0)`, textShadow: "0 6px 26px rgba(0,0,0,0.8)" }}>
          <span style={{ color: C.goldLight }}>লবণ</span>{sub.replace(/^লবণ/, "")}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const Outro: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const u = lerp(f, 0, 25, 0, 1);
  const pulse = 1 + Math.sin(f / 6) * 0.04;
  return (
    <AbsoluteFill style={{ background: `rgba(10,8,6,${0.55 * u})` }}>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: u }}>
        <div style={{ fontFamily: F.serif, fontSize: 84, color: "#fff", textShadow: "0 6px 26px rgba(0,0,0,0.8)" }}>ভিডিওটি ভালো লাগলে</div>
        <div style={{ display: "flex", gap: 30, marginTop: 30 }}>
          {["লাইক", "শেয়ার"].map((w) => <div key={w} style={{ fontFamily: F.bold, fontSize: 50, color: "#fff", border: "3px solid #fff", borderRadius: 50, padding: "6px 40px" }}>{w}</div>)}
          <div style={{ fontFamily: F.bold, fontSize: 50, color: "#fff", background: "#E62117", borderRadius: 50, padding: "6px 40px", transform: `scale(${pulse})`, boxShadow: "0 10px 30px rgba(230,33,23,0.5)" }}>সাবস্ক্রাইব</div>
        </div>
      </AbsoluteFill>
      {len < 0 && null}
    </AbsoluteFill>
  );
};
