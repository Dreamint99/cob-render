import React from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame } from "remotion";
import { C, F, clamp, lerp } from "./theme";
import { OldFilm, Parchment, PlateFrame } from "./Parchment";

// ---------------- Timeline on parchment, camera pans along it ----------------
export type TItem = { year: string; title: string; note?: string; icon: "wave" | "pick" | "coin" | "crown" | "pipe" | "castle" | "today" | "celt" };
const Icon: React.FC<{ k: TItem["icon"] }> = ({ k }) => {
  const s = { fill: "none", stroke: C.ink, strokeWidth: 4, strokeLinecap: "round" as const, strokeLinejoin: "round" as const };
  return (
    <svg width="110" height="110" viewBox="-55 -55 110 110">
      <circle r="50" fill={C.paper} stroke={C.ink} strokeWidth="3" /><circle r="43" fill="none" stroke={C.ink} strokeWidth="1" strokeDasharray="3 4" />
      {k === "wave" && <><path d="M-30 -6 q8 -10 15 0 t15 0 t15 0 t15 0" {...s} /><path d="M-30 10 q8 -10 15 0 t15 0 t15 0 t15 0" {...s} stroke={C.sea} /></>}
      {k === "pick" && <><path d="M-22 22 L18 -18" {...s} strokeWidth={6} /><path d="M2 -30 Q22 -26 30 -6" {...s} strokeWidth={6} stroke={C.red} /></>}
      {k === "coin" && <><circle r="22" {...s} fill={C.goldLight} /><text y="9" textAnchor="middle" fontSize="26" fontFamily="Georgia" fontWeight="700" fill={C.ink}>S</text></>}
      {k === "crown" && <path d="M-26 14 L-26 -12 L-13 2 L0 -20 L13 2 L26 -12 L26 14 Z" {...s} fill={C.goldLight} />}
      {k === "pipe" && <><path d="M-30 -10 H10 Q24 -10 24 4 V26" {...s} strokeWidth={9} stroke={C.inkSoft} /><circle cx="24" cy="30" r="4" fill={C.sea} /></>}
      {k === "castle" && <path d="M-26 24 V-6 H-18 V-14 H-10 V-6 H-2 V-22 H6 V-6 H14 V-14 H22 V-6 H26 V24 Z M-6 24 V8 Q2 0 10 8 V24" {...s} />}
      {k === "celt" && <><circle cx="-10" cy="-6" r="10" {...s} /><circle cx="10" cy="-6" r="10" {...s} /><circle cx="0" cy="12" r="10" {...s} stroke={C.red} /></>}
      {k === "today" && <><rect x="-22" y="-16" width="44" height="32" rx="4" {...s} /><path d="M-22 -6 H22" {...s} /><circle cx="0" cy="6" r="5" fill={C.red} /></>}
    </svg>
  );
};

export const Timeline: React.FC<{ items: TItem[]; len: number; title?: string }> = ({ items, len, title }) => {
  const f = useCurrentFrame();
  const gap = 430, x0 = 330;
  const per = (len - 40) / items.length;
  const pos = interpolate(f, items.map((_, i) => 20 + i * per), items.map((_, i) => Math.max(0, i * gap - 1150)), { ...clamp });
  const lineW = lerp(f, 0, len - 20, 300, x0 + (items.length - 1) * gap + 300, (x) => x);
  const out = interpolate(f, [len - 12, len], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ opacity: out, background: C.night }}>
      <Parchment id="tl" />
      <AbsoluteFill style={{ transform: `translateX(${-pos}px)` }}>
        <div style={{ position: "absolute", left: 0, top: 600, width: lineW, height: 6, background: C.ink, opacity: 0.8 }} />
        <div style={{ position: "absolute", left: 0, top: 612, width: lineW, height: 2, background: C.ink, opacity: 0.5 }} />
        {items.map((it, i) => {
          const at = 6 + i * per;
          const u = lerp(f, at, at + 18, 0, 1);
          const up = i % 2 === 0;
          return (
            <div key={i} style={{ position: "absolute", left: x0 + i * gap - 210, top: up ? 220 : 650, width: 420, textAlign: "center", opacity: u, transform: `translateY(${(1 - u) * (up ? -30 : 30)}px)` }}>
              {!up && <div style={{ width: 4, height: 40, background: C.ink, margin: "-50px auto 10px" }} />}
              <div style={{ display: "flex", justifyContent: "center", transform: `scale(${0.6 + 0.4 * u}) rotate(${(1 - u) * -25}deg)` }}><Icon k={it.icon} /></div>
              <div style={{ fontFamily: F.bold, fontSize: 52, color: C.red, marginTop: 6 }}>{it.year}</div>
              <div style={{ fontFamily: F.serif, fontSize: 38, color: C.ink, lineHeight: 1.25 }}>{it.title}</div>
              {it.note && <div style={{ fontFamily: F.semi, fontSize: 26, color: C.inkSoft, marginTop: 4 }}>{it.note}</div>}
              {up && <div style={{ width: 4, height: 50, background: C.ink, margin: "12px auto 0" }} />}
              <div style={{ position: "absolute", left: 230 - 14, top: up ? 380 - 2 + 0 : -64, width: 28, height: 28, borderRadius: 14, background: C.red, border: `4px solid ${C.paper}`, boxShadow: `0 0 0 2px ${C.ink}`, opacity: 0 }} />
            </div>
          );
        })}
        {items.map((_, i) => {
          const u = lerp(f, 6 + i * per, 6 + i * per + 10, 0, 1);
          return <div key={`d${i}`} style={{ position: "absolute", left: x0 + i * gap - 16, top: 587, width: 32, height: 32, borderRadius: 16, background: C.red, border: `4px solid ${C.paper}`, boxShadow: `0 0 0 2px ${C.ink}`, transform: `scale(${u})` }} />;
        })}
      </AbsoluteFill>
      <PlateFrame />
      {title && <div style={{ position: "absolute", left: 100, top: 80, fontFamily: F.deco, fontSize: 64, color: "#7A1A1E" }}>{title}</div>}
      <OldFilm strength={0.8} />
    </AbsoluteFill>
  );
};

// ---------------- "White gold": a rotating 3D salt crystal cluster + falling coins ----------------
const Cube: React.FC<{ s: number; x: number; y: number; z: number; rx: number; ry: number; o?: number }> = ({ s, x, y, z, rx, ry, o = 1 }) => {
  const face = (tr: string, shade: number) => (
    <div style={{ position: "absolute", width: s, height: s, left: -s / 2, top: -s / 2, transform: tr, opacity: o,
      background: `linear-gradient(135deg, rgba(255,255,255,${0.92 * shade}), rgba(214,226,232,${0.75 * shade}) 55%, rgba(170,190,200,${0.7 * shade}))`,
      border: "1.5px solid rgba(255,255,255,0.9)", boxShadow: "inset 0 0 18px rgba(255,255,255,0.8)", backfaceVisibility: "hidden" }} />
  );
  const h = s / 2;
  return (
    <div style={{ position: "absolute", left: x, top: y, transformStyle: "preserve-3d", transform: `translateZ(${z}px) rotateX(${rx}deg) rotateY(${ry}deg)` }}>
      {face(`translateZ(${h}px)`, 1)}{face(`rotateY(180deg) translateZ(${h}px)`, 0.7)}
      {face(`rotateY(90deg) translateZ(${h}px)`, 0.85)}{face(`rotateY(-90deg) translateZ(${h}px)`, 0.8)}
      {face(`rotateX(90deg) translateZ(${h}px)`, 1)}{face(`rotateX(-90deg) translateZ(${h}px)`, 0.6)}
    </div>
  );
};

export const WhiteGold: React.FC<{ len: number; title?: string; sub?: string }> = ({ len, title = "সাদা সোনা", sub = "এক সময় লবণের দাম ছিল সোনার মতো" }) => {
  const f = useCurrentFrame();
  const ry = f * 0.9, rx = -18 + Math.sin(f / 50) * 6;
  const inU = lerp(f, 0, 30, 0, 1);
  const out = interpolate(f, [len - 12, len], [1, 0], clamp);
  const cubes = [[0, 0, 0, 220], [-150, 80, -60, 120], [150, 60, -40, 140], [-70, -140, -80, 90], [110, -120, 30, 80], [0, 150, 80, 100]];
  return (
    <AbsoluteFill style={{ opacity: out, background: "radial-gradient(circle at 50% 45%, #3A2A17 0%, #120C07 70%)", overflow: "hidden" }}>
      {/* god rays */}
      <svg width="1920" height="1080" style={{ position: "absolute", opacity: 0.35 }}>
        {new Array(14).fill(0).map((_, i) => <polygon key={i} points={`960,500 ${960 + Math.cos(i / 14 * Math.PI * 2 + f / 200) * 1400},${500 + Math.sin(i / 14 * Math.PI * 2 + f / 200) * 1400} ${960 + Math.cos((i + 0.35) / 14 * Math.PI * 2 + f / 200) * 1400},${500 + Math.sin((i + 0.35) / 14 * Math.PI * 2 + f / 200) * 1400}`} fill={C.gold} opacity="0.25" />)}
      </svg>
      {/* coins raining */}
      {new Array(26).fill(0).map((_, i) => {
        const x = random(`gx${i}`) * 1920, sp = 6 + random(`gs${i}`) * 8, d = random(`gd${i}`) * 300;
        const y = ((f * sp + d * 4) % 1400) - 200;
        return <div key={i} style={{ position: "absolute", left: x, top: y, width: 46, height: 46, borderRadius: 23, background: `radial-gradient(circle at 35% 35%, ${C.goldLight}, ${C.gold} 60%, #8A6316)`, transform: `rotateY(${f * 8 + i * 40}deg)`, opacity: 0.55 * inU, boxShadow: "0 0 12px rgba(255,200,80,0.6)" }} />;
      })}
      <div style={{ position: "absolute", left: 960, top: 470, perspective: 1400, transformStyle: "preserve-3d" }}>
        <div style={{ transformStyle: "preserve-3d", transform: `scale(${0.6 + 0.4 * inU}) rotateX(${rx}deg) rotateY(${ry}deg)` }}>
          {cubes.map(([x, y, z, s], i) => <Cube key={i} x={x} y={y} z={z} s={s} rx={i * 17} ry={i * 23} o={lerp(f, i * 4, i * 4 + 20, 0, 1)} />)}
        </div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 120, textAlign: "center" }}>
        <div style={{ fontFamily: F.deco, fontSize: 130, color: C.goldLight, textShadow: `0 0 40px rgba(243,213,138,0.6), 0 6px 0 #6B4A12`, opacity: lerp(f, 20, 45, 0, 1), transform: `scale(${lerp(f, 20, 45, 1.3, 1)})` }}>{title}</div>
        <div style={{ fontFamily: F.body, fontSize: 44, color: "#F6EBD0", opacity: lerp(f, 45, 65, 0, 1) }}>{sub}</div>
      </div>
      <OldFilm strength={0.4} />
    </AbsoluteFill>
  );
};

// ---------------- Salt works: water in -> brine -> pipeline -> boiling pans -> salt ----------------
export const SaltWorks: React.FC<{ len: number; steps?: string[] }> = ({ len, steps = ["পাহাড়ের ভেতরে পানি ঢোকানো হয়", "পানিতে লবণ গলে হয় নোনা পানি (ব্রাইন)", "পাইপ দিয়ে সেই পানি যায় কারখানায়", "বিশাল কড়াইয়ে জ্বাল দিলে — বেরিয়ে আসে লবণ!"] }) => {
  const f = useCurrentFrame();
  const t = f / len;
  const st = Math.min(3, Math.floor(t * 4.2));
  const pw = lerp(t, 0.0, 0.22, 0, 1), pb = lerp(t, 0.2, 0.45, 0, 1), pp = lerp(t, 0.42, 0.68, 0, 1), pf = lerp(t, 0.66, 0.95, 0, 1);
  const out = interpolate(f, [len - 10, len], [1, 0], clamp);
  const mtn = "M0 760 L220 420 L360 520 L520 250 L700 470 L820 380 L980 760 Z";
  const flame = 1 + Math.sin(f / 2.5) * 0.12;
  return (
    <AbsoluteFill style={{ opacity: out, background: C.night }}>
      <Parchment id="sw" />
      <svg width="1920" height="1080" style={{ position: "absolute" }}>
        <defs>
          <clipPath id="swm"><path d={mtn} /></clipPath>
          <linearGradient id="brine" x1="0" x2="1"><stop offset="0%" stopColor="#5FA8C0" /><stop offset="100%" stopColor="#C9E4EA" /></linearGradient>
        </defs>
        <path d={mtn} fill="#B89A6A" stroke={C.ink} strokeWidth="4" />
        <path d="M455 300 L520 250 L590 330 Q560 320 540 340 Q515 310 490 330 Z" fill="#FBFBF7" stroke={C.ink} strokeWidth="2" />
        <g clipPath="url(#swm)">
          {new Array(9).fill(0).map((_, i) => <path key={i} d={`M0 ${470 + i * 34} Q480 ${430 + i * 34} 980 ${480 + i * 34}`} stroke={C.ink} strokeWidth="1.2" fill="none" opacity="0.35" />)}
          <ellipse cx="520" cy="620" rx="260" ry="70" fill="#F2F0E8" stroke={C.ink} strokeWidth="2" />
          <text x="520" y="632" textAnchor="middle" fontFamily="Georgia" fontStyle="italic" fontSize="30" fill={C.inkSoft}>Haselgebirge</text>
          {/* water chamber */}
          <ellipse cx="520" cy="620" rx={230 * pw} ry={50 * pw} fill="url(#brine)" opacity={0.85} />
          {pb > 0 && new Array(16).fill(0).map((_, i) => <circle key={i} cx={330 + random(`b${i}`) * 380} cy={600 + random(`c${i}`) * 40 - ((f + i * 9) % 30)} r="4" fill="#fff" opacity={pb * 0.8} />)}
        </g>
        {/* water inlet */}
        <path d="M220 420 L300 470 L520 600" stroke={C.sea} strokeWidth="12" fill="none" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - pw} strokeLinecap="round" />
        {/* pipeline to the works */}
        <path d="M760 620 L1000 620 Q1060 620 1100 660 L1180 740 L1300 740" stroke={C.inkSoft} strokeWidth="22" fill="none" strokeLinecap="round" />
        <path d="M760 620 L1000 620 Q1060 620 1100 660 L1180 740 L1300 740" stroke="#7CC0D3" strokeWidth="10" fill="none" pathLength={1} strokeDasharray="0.05 0.06" strokeDashoffset={-f / 60} opacity={pp > 0 ? 1 : 0} />
        {/* boiling house */}
        <path d="M1280 860 V560 L1520 420 L1760 560 V860 Z" fill="#C9AE7C" stroke={C.ink} strokeWidth="4" />
        <rect x="1640" y="380" width="50" height="140" fill="#8A6A40" stroke={C.ink} strokeWidth="3" />
        {pf > 0 && new Array(6).fill(0).map((_, i) => { const u = ((f + i * 12) % 70) / 70; return <circle key={i} cx={1665 + Math.sin(u * 6 + i) * 20} cy={370 - u * 260} r={18 + u * 40} fill="#FFFFFF" opacity={(1 - u) * 0.6 * pf} />; })}
        <rect x="1340" y="700" width="360" height="40" rx="6" fill="#4A3A2A" stroke={C.ink} strokeWidth="3" />
        <rect x="1350" y={700 - 26 * pp} width="340" height={26 * pp} fill="#9CCFDC" />
        {pf > 0 && <rect x="1350" y={700 - 26 * pp - 10 * pf} width="340" height={14 * pf} fill="#FFFFFF" />}
        {new Array(7).fill(0).map((_, i) => <path key={i} d={`M${1370 + i * 50} 790 q 12 ${-40 * flame} 24 0 Z`} fill={i % 2 ? "#FF9A2E" : "#FFD36B"} opacity={pp > 0.5 ? 1 : 0} />)}
        <text x="1520" y="840" textAnchor="middle" fontFamily="Georgia" fontStyle="italic" fontSize="30" fill={C.ink}>Sudhaus</text>
        {/* salt pile */}
        {pf > 0 && <path d={`M1720 860 Q1800 ${860 - 120 * pf} 1880 860 Z`} fill="#FBFBF7" stroke={C.ink} strokeWidth="2" />}
        {/* step numbers */}
        {[[300, 470], [520, 560], [1000, 590], [1520, 650]].map(([x, y], i) => (
          <g key={i} opacity={st >= i ? 1 : 0.25}><circle cx={x} cy={y - 60} r="26" fill={st === i ? C.red : C.ink} /><text x={x} y={y - 50} textAnchor="middle" fill={C.paper} fontSize="28" fontWeight="700" fontFamily="Georgia">{i + 1}</text></g>
        ))}
      </svg>
      <div style={{ position: "absolute", left: 100, top: 90, fontFamily: F.deco, fontSize: 60, color: "#7A1A1E" }}>পাহাড় থেকে লবণ যেভাবে বের হয়</div>
      <div key={st} style={{ position: "absolute", left: 100, bottom: 110, fontFamily: F.body, fontSize: 48, color: C.ink, background: "rgba(241,228,195,0.9)", padding: "10px 24px", borderLeft: `8px solid ${C.red}`, opacity: lerp(f, (st / 4.2) * len, (st / 4.2) * len + 12, 0, 1) }}>
        <span style={{ color: C.red, marginRight: 14 }}>{["১", "২", "৩", "৪"][st]}.</span>{steps[st]}
      </div>
      <PlateFrame />
      <OldFilm strength={0.8} />
    </AbsoluteFill>
  );
};
