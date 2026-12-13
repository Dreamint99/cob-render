import React from "react";
import { AbsoluteFill, random, useCurrentFrame } from "remotion";
import { C } from "./theme";

// Aged paper: warm gradient + fibrous noise + burnt edges + stains. Flicker is very slight (old projector feel).
export const Parchment: React.FC<{ id?: string; dark?: number }> = ({ id = "p", dark = 0 }) => {
  const f = useCurrentFrame();
  const flick = 1 + (random(`fl${Math.floor(f / 2)}`) - 0.5) * 0.025;
  return (
    <AbsoluteFill style={{ background: C.paper, filter: `brightness(${flick * (1 - dark)})` }}>
      <svg width="1920" height="1080" style={{ position: "absolute" }}>
        <defs>
          <radialGradient id={`${id}g`} cx="50%" cy="48%" r="75%">
            <stop offset="0%" stopColor="#F1E4C3" />
            <stop offset="62%" stopColor={C.paper} />
            <stop offset="100%" stopColor={C.paperDark} />
          </radialGradient>
          <filter id={`${id}n`} x="0" y="0" width="100%" height="100%">
            <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="7" />
            <feColorMatrix values="0 0 0 0 0.35  0 0 0 0 0.25  0 0 0 0 0.12  0 0 0 0.55 0" />
          </filter>
          <filter id={`${id}s`} x="0" y="0" width="100%" height="100%">
            <feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="4" seed="3" />
            <feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.3  0 0 0 0 0.12  0 0 0 -1.6 0.95" />
          </filter>
          <radialGradient id={`${id}v`} cx="50%" cy="50%" r="72%">
            <stop offset="60%" stopColor="#000" stopOpacity="0" />
            <stop offset="92%" stopColor={C.paperEdge} stopOpacity="0.55" />
            <stop offset="100%" stopColor="#2A1A0A" stopOpacity="0.9" />
          </radialGradient>
        </defs>
        <rect width="1920" height="1080" fill={`url(#${id}g)`} />
        <rect width="1920" height="1080" filter={`url(#${id}s)`} opacity="0.35" />
        <rect width="1920" height="1080" filter={`url(#${id}n)`} opacity="0.35" />
        <rect width="1920" height="1080" fill={`url(#${id}v)`} />
      </svg>
    </AbsoluteFill>
  );
};

// Film grain + gate weave + dust, for the "old documentary" scenes.
export const OldFilm: React.FC<{ strength?: number }> = ({ strength = 1 }) => {
  const f = useCurrentFrame();
  const seed = Math.floor(f);
  const dust = new Array(5).fill(0).map((_, i) => ({ x: random(`dx${seed}${i}`) * 1920, y: random(`dy${seed}${i}`) * 1080, r: 0.8 + random(`dr${seed}${i}`) * 2.2, o: random(`do${seed}${i}`) }));
  const scratch = random(`sc${Math.floor(f / 3)}`) > 0.7 ? random(`sx${Math.floor(f / 3)}`) * 1920 : -10;
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: strength }}>
      <svg width="1920" height="1080" style={{ position: "absolute", mixBlendMode: "multiply" }}>
        <filter id={`gr${seed % 6}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={seed % 6} />
          <feColorMatrix values="0 0 0 0 0.2  0 0 0 0 0.15  0 0 0 0 0.1  0 0 0 0.25 0" />
        </filter>
        <rect width="1920" height="1080" filter={`url(#gr${seed % 6})`} />
        {dust.map((d, i) => d.o > 0.55 ? <circle key={i} cx={d.x} cy={d.y} r={d.r} fill="#2A1A0A" opacity={0.5} /> : null)}
        <line x1={scratch} y1="0" x2={scratch + 6} y2="1080" stroke="#3A2A1A" strokeWidth="1.2" opacity="0.25" />
      </svg>
    </AbsoluteFill>
  );
};

// Ornamental double border used on map/timeline plates.
export const PlateFrame: React.FC<{ o?: number }> = ({ o = 1 }) => (
  <svg width="1920" height="1080" style={{ position: "absolute", opacity: o }}>
    <rect x="34" y="34" width="1852" height="1012" fill="none" stroke={C.ink} strokeWidth="3" opacity="0.75" />
    <rect x="48" y="48" width="1824" height="984" fill="none" stroke={C.ink} strokeWidth="1.2" opacity="0.6" />
    {[[48, 48], [1872, 48], [48, 1032], [1872, 1032]].map(([x, y], i) => (
      <g key={i} transform={`translate(${x} ${y})`}>
        <circle r="13" fill={C.paper} stroke={C.ink} strokeWidth="2" />
        <circle r="5" fill={C.red} opacity="0.85" />
      </g>
    ))}
  </svg>
);

export const Compass: React.FC<{ x: number; y: number; s?: number; rot?: number; o?: number }> = ({ x, y, s = 1, rot = 0, o = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} opacity={o}>
    <circle r="70" fill="none" stroke={C.ink} strokeWidth="2" opacity="0.7" />
    <circle r="60" fill="none" stroke={C.ink} strokeWidth="1" strokeDasharray="2 5" opacity="0.7" />
    <g transform={`rotate(${rot})`}>
      {[0, 90, 180, 270].map((a) => (
        <g key={a} transform={`rotate(${a})`}>
          <polygon points="0,-88 10,-10 0,0" fill={a === 0 ? C.red : C.ink} />
          <polygon points="0,-88 -10,-10 0,0" fill={a === 0 ? "#7A1A1E" : C.inkSoft} />
        </g>
      ))}
      {[45, 135, 225, 315].map((a) => (
        <g key={a} transform={`rotate(${a})`}><polygon points="0,-52 6,-6 -6,-6" fill={C.inkSoft} opacity="0.8" /></g>
      ))}
    </g>
    <text y="-98" textAnchor="middle" fontFamily="Georgia, serif" fontSize="26" fontWeight="700" fill={C.ink}>N</text>
  </g>
);
