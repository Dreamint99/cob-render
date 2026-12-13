import React from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame } from "remotion";
import { C, F, clamp, lerp } from "./theme";
import { OldFilm } from "./Parchment";

// Geological simulation: Tethys sea -> evaporation -> salt bed -> burial -> Alpine uplift -> salt inside the mountain -> mine.
// Phase boundaries are fractions of `len`; `labels` let the narration's own words drive the captions.
export type FormationProps = { len: number; labels?: string[]; years?: string[] };

const XS = new Array(97).fill(0).map((_, i) => i * 20);
const gauss = (x: number, m: number, s: number) => Math.exp(-((x - m) ** 2) / (2 * s * s));
const M = (x: number) => gauss(x, 760, 230) * 1.0 + gauss(x, 1230, 190) * 0.78 + gauss(x, 380, 170) * 0.5 + gauss(x, 1640, 150) * 0.42;
const rough = (x: number) => (Math.sin(x * 0.031) * 0.5 + Math.sin(x * 0.083 + 1.3) * 0.3 + Math.sin(x * 0.19 + 0.4) * 0.2);

const poly = (top: (x: number) => number, bot: (x: number) => number) =>
  `M${XS.map((x) => `${x} ${top(x).toFixed(1)}`).join("L")}L${[...XS].reverse().map((x) => `${x} ${bot(x).toFixed(1)}`).join("L")}Z`;
const line = (y: (x: number) => number) => `M${XS.map((x) => `${x} ${y(x).toFixed(1)}`).join("L")}`;

const DEF_LABELS = [
  "২৫ কোটি বছর আগে — এখানে ছিল বিশাল এক সমুদ্র",
  "প্রচণ্ড গরমে সমুদ্রের পানি শুকিয়ে গেল, তলায় জমলো লবণ",
  "লবণের স্তরের উপর জমতে থাকলো মাটি আর পাথর",
  "আফ্রিকা আর ইউরোপের ধাক্কায় মাটি ফুঁড়ে উঠলো আল্পস পর্বত",
  "আর লবণ আটকা পড়লো পাহাড়ের পেটের ভেতর!",
];
const DEF_YEARS = ["২৫ কোটি বছর আগে", "২৪ কোটি বছর আগে", "২০ কোটি বছর আগে", "৩ কোটি বছর আগে", "আজ"];

export const Formation: React.FC<FormationProps> = ({ len, labels = DEF_LABELS, years = DEF_YEARS }) => {
  const f = useCurrentFrame();
  const t = f / len;
  const ph = [0, 0.19, 0.4, 0.56, 0.82, 1];
  const P = (i: number) => interpolate(t, [ph[i], ph[i + 1]], [0, 1], clamp);
  const p1 = P(1), p2 = P(2), p3e = P(3), p4 = P(4);
  const p3 = p3e < 0.5 ? 2 * p3e * p3e : 1 - (-2 * p3e + 2) ** 2 / 2;
  const phase = t < ph[1] ? 0 : t < ph[2] ? 1 : t < ph[3] ? 2 : t < ph[4] ? 3 : 4;

  // geometry
  const BED = 900;
  const saltT = (x: number) => 10 + 62 * p1 + p3 * M(x) * 70 * (0.6 + 0.4 * gauss(x, 760, 160));
  const up = (x: number) => p3 * M(x) * 470;
  const bedTop = (x: number) => BED - up(x) * 0.55;
  const saltTop = (x: number) => bedTop(x) - saltT(x);
  const sedT = [0, 1, 2].map((i) => (x: number) => 46 * interpolate(p2, [i / 3, (i + 1) / 3], [0, 1], clamp) * (1 + 0.15 * Math.sin(x / 140 + i)));
  const l1 = (x: number) => saltTop(x) - sedT[0](x) - up(x) * 0.18;
  const l2 = (x: number) => l1(x) - sedT[1](x) - up(x) * 0.15;
  const l3 = (x: number) => l2(x) - sedT[2](x) - up(x) * 0.12 - p3 * M(x) * rough(x) * 70 - p3 * M(x) * 60;
  const surface = l3;
  const snowLine = 430;
  const sea0 = 560, seaY = sea0 + (BED - 70 - sea0) * p1 * 0.82;
  const seaGone = interpolate(t, [ph[2] - 0.02, ph[2] + 0.06], [1, 0], clamp);
  const wave = (x: number) => seaY + Math.sin(x / 60 + f / 7) * 5 + Math.sin(x / 23 - f / 5) * 2;

  // camera for the final phase
  const zs = 1 + 0.75 * p4, zx = 760, zy = saltTop(760) + 30;
  const cam = `translate(960px,540px) scale(${zs}) translate(${-(960 + (zx - 960) * p4)}px,${-(540 + (zy - 540) * p4)}px)`;

  const skyTop = phase === 1 ? "#E9B169" : phase >= 3 ? "#6E8FA8" : "#8FB3C4";
  const skyBot = phase === 1 ? "#F6DDA6" : phase >= 3 ? "#D9DFDA" : "#E3E6D2";
  const sunO = phase === 1 ? 1 : 0.35;
  const shake = phase === 3 ? (random(`sh${f}`) - 0.5) * 6 * Math.sin(p3e * Math.PI) : 0;

  const crystals = new Array(46).fill(0).map((_, i) => {
    const x = 60 + random(`cx${i}`) * 1800, start = ph[1] + random(`cs${i}`) * 0.17;
    const u = interpolate(t, [start, start + 0.05], [0, 1], clamp);
    return { x, y: seaY + 12 + (saltTop(x) - seaY - 12) * u, o: u > 0 && u < 1 ? 1 : 0, s: 4 + random(`cz${i}`) * 5 };
  });

  const labelIdx = Math.min(labels.length - 1, phase);
  const labelIn = interpolate(t, [ph[labelIdx], ph[labelIdx] + 0.03], [0, 1], clamp);
  const out = interpolate(f, [len - 10, len], [1, 0], clamp);
  const torch = 0.75 + Math.sin(f / 3) * 0.12 + (random(`tr${f}`) - 0.5) * 0.15;

  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg, ${skyTop}, ${skyBot})`, opacity: out, overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `${cam} translateX(${shake}px)`, transformOrigin: "0 0" }}>
        <svg width="1920" height="1080" style={{ position: "absolute", overflow: "visible" }}>
          <defs>
            <linearGradient id="fsea" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#3F8FA6" /><stop offset="100%" stopColor={C.seaDeep} /></linearGradient>
            <pattern id="fsalt" width="18" height="18" patternUnits="userSpaceOnUse">
              <rect width="18" height="18" fill="#EFEDE6" /><rect x="3" y="3" width="6" height="6" fill="#FFFFFF" transform="rotate(12 6 6)" /><rect x="11" y="10" width="5" height="5" fill="#DCD8CC" transform="rotate(-20 13 12)" />
            </pattern>
            <pattern id="fstone" width="40" height="22" patternUnits="userSpaceOnUse"><path d="M0 11 L40 11 M20 0 L20 11 M0 0 L0 22" stroke="#00000022" strokeWidth="1.5" /></pattern>
            <radialGradient id="fsun"><stop offset="0%" stopColor="#FFF6D0" /><stop offset="40%" stopColor="#FFD36B" stopOpacity="0.9" /><stop offset="100%" stopColor="#FF9F3A" stopOpacity="0" /></radialGradient>
            <radialGradient id="ftorch"><stop offset="0%" stopColor="#FFD98A" stopOpacity="0.95" /><stop offset="100%" stopColor="#FF9A2E" stopOpacity="0" /></radialGradient>
            <filter id="fglow"><feGaussianBlur stdDeviation="6" /></filter>
          </defs>
          <circle cx={1580} cy={190} r={phase === 1 ? 260 : 150} fill="url(#fsun)" opacity={sunO} />
          {phase === 1 && new Array(7).fill(0).map((_, i) => (
            <path key={i} d={`M${200 + i * 240} ${seaY - 20} q 20 -40 0 -80 q -20 -40 0 -80`} fill="none" stroke="#FFFFFF" strokeWidth="5" strokeLinecap="round"
              opacity={0.35 * Math.sin(((f + i * 13) % 40) / 40 * Math.PI)} transform={`translate(0 ${-((f + i * 13) % 40) * 2})`} />
          ))}
          {/* bedrock */}
          <path d={poly(bedTop, () => 1400)} fill="#5B4A3A" /><path d={poly(bedTop, () => 1400)} fill="url(#fstone)" />
          {/* sea */}
          <g opacity={seaGone}><path d={poly(wave, (x) => saltTop(x))} fill="url(#fsea)" opacity="0.92" />
            <path d={line(wave)} fill="none" stroke="#CDEFF5" strokeWidth="3" opacity="0.8" /></g>
          {crystals.map((c, i) => c.o ? <rect key={i} x={c.x} y={c.y} width={c.s} height={c.s} fill="#FFFFFF" transform={`rotate(${f * 4 + i * 30} ${c.x} ${c.y})`} /> : null)}
          {/* salt bed */}
          <path d={poly(saltTop, bedTop)} fill="url(#fsalt)" />
          <path d={poly(saltTop, bedTop)} fill="#FFFFFF" opacity={phase === 4 ? 0.25 + 0.2 * Math.sin(f / 6) : 0} filter="url(#fglow)" />
          <path d={line(saltTop)} fill="none" stroke="#B9B2A0" strokeWidth="2" />
          {/* sediments */}
          <path d={poly(l1, saltTop)} fill="#A9744A" opacity={p2 > 0 ? 1 : 0} />
          <path d={poly(l2, l1)} fill="#C79A5E" opacity={p2 > 0.33 ? 1 : 0} />
          <path d={poly(l3, l2)} fill="#8B8F6A" opacity={p2 > 0.66 ? 1 : 0} />
          <path d={poly(l3, l2)} fill="url(#fstone)" opacity={p2 > 0.66 ? 0.6 : 0} />
          {[l1, l2, l3].map((l, i) => <path key={i} d={line(l)} fill="none" stroke="#2E2216" strokeWidth="1.6" opacity={p2 > i / 3 ? 0.5 : 0} />)}
          {/* snow */}
          {p3 > 0.5 && <path d={poly(surface, (x) => surface(x) + Math.max(0, snowLine - surface(x)) * 0.45)} fill="#F8FBFF" opacity={interpolate(p3, [0.5, 0.9], [0, 1], clamp)} />}
          {/* forest dots on lower slopes */}
          {p3 > 0.8 && XS.filter((_, i) => i % 2 === 0).map((x, i) => { const y = surface(x); return y > 520 && y < 860 ? <path key={i} d={`M${x} ${y - 26} l9 26 h-18 Z`} fill="#2F4A2E" opacity={interpolate(p3, [0.8, 1], [0, 0.9], clamp)} /> : null; })}
          {/* tectonic arrows */}
          {phase === 3 && [0, 1].map((s) => {
            const o = Math.sin(p3e * Math.PI); const d = s ? -1 : 1; const x0 = s ? 1880 : 40;
            return <g key={s} opacity={o} transform={`translate(${x0 + d * 30 * p3e} 980)`}><path d={`M0 0 h${d * 150}`} stroke={C.red} strokeWidth="16" /><path d={`M${d * 150} -28 l${d * 50} 28 l${-d * 50} 28 Z`} fill={C.red} /></g>;
          })}
          {/* mine tunnel */}
          {p4 > 0 && (() => {
            const ty = saltTop(760) + saltT(760) * 0.45, tx1 = 760;
            let tx0 = 740; while (tx0 > 0 && surface(tx0) < ty - 20) tx0 -= 5;
            const u = lerp(t, ph[4], ph[4] + 0.08, 0, 1);
            return <g>
              <path d={`M${tx0 - 10} ${ty - 22} Q${tx0} ${ty - 34} ${tx0 + 14} ${ty - 22} L${tx0 + (tx1 - tx0) * u} ${ty - 16} L${tx0 + (tx1 - tx0) * u} ${ty + 16} L${tx0 - 14} ${ty + 16} Z`} fill="#1A120B" />
              {[0.25, 0.5, 0.75].map((k) => <rect key={k} x={tx0 + (tx1 - tx0) * k * u - 3} y={ty - 18} width="6" height="34" fill="#6B4A2A" />)}
              {u > 0.8 && <g transform={`translate(${tx0 + (tx1 - tx0) * u - 34} ${ty + 16})`}>
                <circle cx="8" cy="-24" r={70 * torch} fill="url(#ftorch)" />
                <path d="M-6 0 L-3 -14 L-8 -26 L-2 -34 L6 -34 L10 -22 L6 -14 L8 0 Z" fill="#0B0805" />
                <circle cx="2" cy="-39" r="5" fill="#0B0805" /><path d="M8 -26 L22 -30" stroke="#0B0805" strokeWidth="3" />
                <circle cx="24" cy="-30" r="3" fill="#FFE2A0" />
              </g>}
            </g>;
          })()}
        </svg>
      </AbsoluteFill>
      {/* year counter */}
      <div style={{ position: "absolute", right: 70, top: 60, textAlign: "right" }}>
        <div style={{ fontFamily: F.semi, fontSize: 26, color: "#FFFFFFCC" }}>সময়</div>
        <div key={phase} style={{ fontFamily: F.bold, fontSize: 64, color: "#FFFFFF", textShadow: "0 4px 18px rgba(0,0,0,0.45)", opacity: interpolate(t, [ph[phase], ph[phase] + 0.02], [0.2, 1], clamp) }}>{years[phase]}</div>
      </div>
      {/* caption plate */}
      <div style={{ position: "absolute", left: 70, top: 60, maxWidth: 1050, opacity: labelIn, transform: `translateX(${(1 - labelIn) * -30}px)` }}>
        <div style={{ display: "inline-block", fontFamily: F.body, fontSize: 46, lineHeight: 1.35, color: C.ink, background: "rgba(241,228,195,0.93)", padding: "14px 26px", borderLeft: `8px solid ${C.red}`, borderRadius: 6, boxShadow: "0 10px 30px rgba(0,0,0,0.3)" }}>
          {labels[labelIdx]}
        </div>
      </div>
      {/* layer legend once rocks exist */}
      {phase >= 2 && phase < 4 && (
        <div style={{ position: "absolute", left: 70, bottom: 60, display: "flex", gap: 22, fontFamily: F.semi, fontSize: 28, color: "#fff", opacity: lerp(t, ph[2], ph[2] + 0.04, 0, 1) }}>
          {[["#EFEDE6", "লবণ"], ["#A9744A", "কাদা"], ["#C79A5E", "বালু"], ["#8B8F6A", "পাথর"]].map(([c, n]) => (
            <div key={n} style={{ display: "flex", alignItems: "center", gap: 10, background: "rgba(0,0,0,0.45)", padding: "6px 14px", borderRadius: 30 }}><div style={{ width: 24, height: 24, borderRadius: 4, background: c }} />{n}</div>
          ))}
        </div>
      )}
      <OldFilm strength={0.45} />
    </AbsoluteFill>
  );
};
