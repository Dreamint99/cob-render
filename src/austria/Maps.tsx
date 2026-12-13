import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import GEO from "./geo.json";
import { C, F, clamp, lerp } from "./theme";
import { Compass, OldFilm, Parchment, PlateFrame } from "./Parchment";

type View = "europe" | "alps";
type Proj = { lon0: number; lon1: number; lat0: number; lat1: number; k: number; s: number; cx: number; cy: number; W: number; H: number };
const G = GEO as unknown as Record<View, { proj: Proj; paths: Record<string, string> }>;

export const project = (v: View, lon: number, lat: number) => {
  const p = G[v].proj;
  return [p.W / 2 + (lon - p.cx) * p.k * p.s, p.H / 2 - (lat - p.cy) * p.s] as const;
};

// Places used across the film (lon, lat).
export const PLACES: Record<string, { ll: [number, number]; bn: string; en?: string }> = {
  vienna: { ll: [16.37, 48.21], bn: "ভিয়েনা", en: "Wien" },
  salzburg: { ll: [13.04, 47.8], bn: "সালজবুর্গ", en: "Salzburg" },
  hallstatt: { ll: [13.65, 47.56], bn: "হলস্টাট", en: "Hallstatt" },
  gmunden: { ll: [13.8, 47.92], bn: "গমুন্ডেন", en: "Gmunden" },
  ischl: { ll: [13.62, 47.71], bn: "বাড ইশল", en: "Bad Ischl" },
  hallein: { ll: [13.1, 47.68], bn: "হালাইন", en: "Hallein" },
  aussee: { ll: [13.78, 47.61], bn: "বাড আউসে", en: "Bad Aussee" },
  ebensee: { ll: [13.77, 47.81], bn: "এবেনসে", en: "Ebensee" },
  hall: { ll: [11.51, 47.28], bn: "হল (টিরল)", en: "Hall in Tirol" },
  linz: { ll: [14.29, 48.31], bn: "লিনৎস", en: "Linz" },
  innsbruck: { ll: [11.4, 47.26], bn: "ইন্সব্রুক" },
};

export const COUNTRY_BN: Record<string, string> = {
  Austria: "অস্ট্রিয়া", Germany: "জার্মানি", Italy: "ইতালি", Switzerland: "সুইজারল্যান্ড", Hungary: "হাঙ্গেরি",
  Czechia: "চেক", Slovakia: "স্লোভাকিয়া", Slovenia: "স্লোভেনিয়া", Croatia: "ক্রোয়েশিয়া", France: "ফ্রান্স", Poland: "পোল্যান্ড",
  Spain: "স্পেন", "United Kingdom": "ব্রিটেন", Romania: "রোমানিয়া", Ukraine: "ইউক্রেন",
};
const LABEL_AT: Record<View, Record<string, [number, number]>> = {
  europe: { Germany: [10.2, 51.1], Italy: [12.4, 42.6], France: [2.4, 46.6], Spain: [-3.7, 40.2], Poland: [19.3, 52.1], Hungary: [19.4, 47.1], Switzerland: [8.1, 46.8], Czechia: [15.4, 49.8], Romania: [24.9, 45.9], Ukraine: [30.5, 49.0], },
  alps: { Germany: [11.2, 49.4], Italy: [11.6, 45.9], Switzerland: [8.9, 46.75], Hungary: [17.9, 47.25], Czechia: [15.3, 49.55], Slovakia: [18.2, 48.55], Slovenia: [14.8, 46.1] },
};

// Rivers (hand-traced, lon/lat) — Danube and the Traun salt river.
const RIVERS: Record<string, [number, number][]> = {
  danube: [[9.0, 48.15], [10.0, 48.42], [11.4, 48.75], [12.1, 48.95], [13.0, 48.78], [13.46, 48.57], [14.29, 48.31], [14.95, 48.2], [15.33, 48.23], [15.8, 48.38], [16.37, 48.21], [17.1, 48.14], [17.9, 47.75], [18.6, 47.78]],
  traun: [[13.65, 47.56], [13.62, 47.71], [13.77, 47.81], [13.8, 47.92], [13.87, 48.07], [14.08, 48.15], [14.29, 48.31]],
  salzach: [[13.1, 47.68], [13.04, 47.8], [12.95, 48.0], [12.82, 48.16]],
  inn: [[10.4, 46.85], [11.4, 47.26], [11.51, 47.28], [12.17, 47.58], [12.45, 48.2], [13.46, 48.57]],
};

const LAKES = [
  { c: [13.655, 47.57], r: [0.012, 0.045], a: 8 },   // Hallstätter See
  { c: [13.79, 47.865], r: [0.018, 0.055], a: -6 },  // Traunsee
  { c: [13.42, 47.76], r: [0.05, 0.014], a: -15 },   // Wolfgangsee
  { c: [13.53, 47.89], r: [0.018, 0.05], a: 20 },    // Attersee (south half)
  { c: [13.53, 47.82], r: [0.014, 0.04], a: 18 },    // Attersee
] as { c: [number, number]; r: [number, number]; a: number }[];

export type Pin = { id: string; at: number; big?: boolean; salt?: boolean; side?: "l" | "r" };
export type Route = { pts: [number, number][]; at: number; dur: number; color?: string; boat?: boolean; pipe?: boolean };

const pathOf = (v: View, pts: [number, number][]) => pts.map(([lo, la], i) => { const [x, y] = project(v, lo, la); return `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`; }).join("");
const partial = (v: View, pts: [number, number][], t: number) => {
  const P = pts.map((p) => project(v, ...p));
  const ls = P.slice(1).map((p, i) => Math.hypot(p[0] - P[i][0], p[1] - P[i][1]));
  let d = t * ls.reduce((a, b) => a + b, 0); let s = `M${P[0][0]} ${P[0][1]}`;
  for (let i = 0; i < ls.length; i++) {
    if (d >= ls[i]) { s += `L${P[i + 1][0]} ${P[i + 1][1]}`; d -= ls[i]; continue; }
    const u = d / ls[i]; s += `L${P[i][0] + (P[i + 1][0] - P[i][0]) * u} ${P[i][1] + (P[i + 1][1] - P[i][1]) * u}`; break;
  }
  return s;
};
const pointAt = (v: View, pts: [number, number][], t: number) => {
  const segs = pts.slice(1).map((p, i) => { const a = project(v, ...pts[i]), b = project(v, ...p); return { a, b, l: Math.hypot(b[0] - a[0], b[1] - a[1]) }; });
  const L = segs.reduce((s, x) => s + x.l, 0); let d = t * L;
  for (const s of segs) { if (d <= s.l) { const u = d / s.l; return [s.a[0] + (s.b[0] - s.a[0]) * u, s.a[1] + (s.b[1] - s.a[1]) * u, Math.atan2(s.b[1] - s.a[1], s.b[0] - s.a[0])]; } d -= s.l; }
  const z = segs[segs.length - 1]; return [z.b[0], z.b[1], 0];
};

export type MapProps = {
  view: View;
  title?: string; sub?: string;
  highlight?: string[];           // countries filled
  zoom?: { at: number; to: [number, number]; scale: number; dur?: number }; // camera push (lon,lat centre)
  pins?: Pin[]; routes?: Route[]; rivers?: (keyof typeof RIVERS)[];
  region?: { at: number; label: string }; // Salzkammergut glow
  len: number;
};

export const AncientMap: React.FC<MapProps> = ({ view, title, sub, highlight = ["Austria"], zoom, pins = [], routes = [], rivers = [], region, len }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const g = G[view];
  const draw = lerp(f, 0, 50, 0, 1);
  const fill = lerp(f, 30, 60, 0, 1);
  // camera
  let sc = interpolate(f, [0, len], [1.0, 1.06], clamp), tx = 0, ty = 0;
  if (zoom) {
    const u = lerp(f, zoom.at, zoom.at + (zoom.dur ?? 60), 0, 1);
    const [zx, zy] = project(view, ...zoom.to);
    sc = sc * (1 + (zoom.scale - 1) * u);
    tx = (960 - zx) * u; ty = (540 - zy) * u;
  }
  const inv = 1 / sc;
  const camera = `translate(960px,540px) scale(${sc}) translate(-960px,-540px) translate(${tx}px,${ty}px)`;
  const titleIn = lerp(f, 8, 34, 0, 1);
  const out = interpolate(f, [len - 12, len], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ opacity: out, background: C.night }}>
      <Parchment id={`m${view}`} />
      <AbsoluteFill style={{ transform: camera, transformOrigin: "0 0" }}>
        <svg width="1920" height="1080" style={{ position: "absolute", overflow: "visible" }}>
          <defs>
            <filter id="rough"><feTurbulence baseFrequency="0.04" numOctaves="2" seed="2" /><feDisplacementMap in="SourceGraphic" scale="2.2" /></filter>
            <pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="7" stroke={C.red} strokeWidth="1.6" opacity="0.5" /></pattern>
            <radialGradient id="glow"><stop offset="0%" stopColor={C.goldLight} stopOpacity="0.95" /><stop offset="100%" stopColor={C.gold} stopOpacity="0" /></radialGradient>
          </defs>
          {/* graticule */}
          <g opacity={0.18 * draw} stroke={C.ink} strokeWidth={1 * inv}>
            {new Array(13).fill(0).map((_, i) => <line key={`v${i}`} x1={i * 160} y1={-400} x2={i * 160} y2={1480} />)}
            {new Array(9).fill(0).map((_, i) => <line key={`h${i}`} x1={-400} y1={i * 135} x2={2320} y2={i * 135} />)}
          </g>
          <g filter="url(#rough)">
            {Object.entries(g.paths).map(([name, d]) => {
              const hi = highlight.includes(name);
              return (
                <g key={name}>
                  <path d={d} fill={hi ? C.red : "#D8C291"} fillOpacity={hi ? 0.28 * fill : 0.45 * fill} stroke="none" />
                  {hi && <path d={d} fill="url(#hatch)" opacity={fill} />}
                  <path d={d} fill="none" stroke={hi ? "#6E1216" : C.ink} strokeWidth={(hi ? 3.2 : 1.6) * inv} strokeLinejoin="round"
                    pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - draw} opacity={hi ? 0.95 : 0.7} />
                </g>
              );
            })}
          </g>
          {/* lakes of the Salzkammergut */}
          {view === "alps" && LAKES.map((l, i) => {
            const [x, y] = project(view, l.c[0], l.c[1]); const [x2, y2] = project(view, l.c[0] + l.r[0], l.c[1] + l.r[1]);
            return <ellipse key={i} cx={x} cy={y} rx={Math.abs(x2 - x)} ry={Math.abs(y2 - y)} transform={`rotate(${l.a} ${x} ${y})`} fill="#7FB3C4" stroke={C.sea} strokeWidth={1.2 * inv} opacity={0.85 * fill} />;
          })}
          {/* rivers */}
          {rivers.map((r) => (
            <path key={r} d={pathOf(view, RIVERS[r])} fill="none" stroke={C.sea} strokeWidth={(r === "danube" ? 4 : 3) * inv} strokeLinecap="round"
              pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - lerp(f, 30, 80, 0, 1)} opacity={0.8} />
          ))}
          {/* Salzkammergut */}
          {region && (() => {
            const [x, y] = project(view, 13.68, 47.72);
            const u = lerp(f, region.at, region.at + 25, 0, 1);
            const pulse = 1 + Math.sin((f - region.at) / 9) * 0.05;
            return <g opacity={u}><ellipse cx={x} cy={y} rx={95 * pulse * inv * 1.6} ry={70 * pulse * inv * 1.6} fill="url(#glow)" /><ellipse cx={x} cy={y} rx={88 * inv * 1.6} ry={64 * inv * 1.6} fill="none" stroke={C.gold} strokeWidth={2.4 * inv} strokeDasharray={`${8 * inv} ${6 * inv}`} /></g>;
          })()}
          {/* routes */}
          {routes.map((r, i) => {
            const u = lerp(f, r.at, r.at + r.dur, 0, 1, (x) => x);
            const [bx, by] = pointAt(view, r.pts, u);
            const part = partial(view, r.pts, u);
            return (
              <g key={i} opacity={u > 0 ? 1 : 0}>
                <path d={part} fill="none" stroke={C.paper} strokeWidth={9 * inv} strokeLinecap="round" opacity={0.7} />
                {r.pipe ? <>
                  <path d={part} fill="none" stroke="#3B2614" strokeWidth={11 * inv} strokeLinecap="round" />
                  <path d={part} fill="none" stroke="#9A6B3C" strokeWidth={7 * inv} strokeDasharray={`${22 * inv} ${3 * inv}`} />
                  <path d={part} fill="none" stroke="#7CC0D3" strokeWidth={2.5 * inv} strokeDasharray={`${6 * inv} ${10 * inv}`} strokeDashoffset={-f * 1.5 * inv} />
                </> : <path d={part} fill="none" stroke={r.color ?? C.red} strokeWidth={4.5 * inv} strokeDasharray={`${14 * inv} ${9 * inv}`} strokeLinecap="round" />}
                {u > 0 && u < 1 && (r.boat ? (
                  <g transform={`translate(${bx} ${by}) scale(${inv * 1.3})`}>
                    <path d="M-22 0 L22 0 L15 10 L-15 10 Z" fill={C.ink} /><rect x="-11" y="-10" width="22" height="10" rx="2" fill={C.salt} stroke={C.ink} strokeWidth="1.5" />
                    <line x1="0" y1="-10" x2="0" y2="-30" stroke={C.ink} strokeWidth="2" /><path d="M0 -30 L14 -16 L0 -16 Z" fill={C.red} />
                  </g>
                ) : r.pipe ? null : <circle cx={bx} cy={by} r={9 * inv} fill={C.red} stroke={C.paper} strokeWidth={3 * inv} />)}
              </g>
            );
          })}
          {/* pins */}
          {pins.map((p) => {
            const pl = PLACES[p.id]; const [x, y] = project(view, ...pl.ll);
            const u = interpolate(f - p.at, [0, 14], [0, 1], clamp);
            const pop = u <= 0 ? 0 : 1 + Math.sin(Math.min(1, u) * Math.PI) * 0.35;
            const ring = interpolate(f - p.at, [0, 40], [0, 1], clamp);
            return (
              <g key={p.id} transform={`translate(${x} ${y}) scale(${inv})`} opacity={u > 0 ? 1 : 0}>
                <circle r={10 + ring * 40} fill="none" stroke={p.salt ? C.gold : C.red} strokeWidth="2.5" opacity={1 - ring} />
                <g transform={`scale(${pop})`}>
                  {p.salt ? <rect x="-10" y="-10" width="20" height="20" transform="rotate(45)" fill={C.salt} stroke={C.ink} strokeWidth="2.5" />
                    : <circle r={p.big ? 11 : 8} fill={C.red} stroke={C.paper} strokeWidth="3" />}
                </g>
              </g>
            );
          })}
        </svg>
        {/* HTML labels (Bangla shaping via Chrome) */}
        {Object.entries(LABEL_AT[view]).map(([name, ll]) => {
          const [x, y] = project(view, ...ll); const bnName = COUNTRY_BN[name]; if (!bnName) return null;
          return <div key={name} style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${inv})`, fontFamily: F.serif, fontSize: 30, color: C.inkSoft, opacity: 0.85 * fill, whiteSpace: "nowrap" }}>{bnName}</div>;
        })}
        {highlight.includes("Austria") && (() => {
          const [x, y] = project(view, view === "europe" ? 14.2 : 15.5, view === "europe" ? 47.6 : 47.15);
          return <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${inv * (view === "europe" ? 1 : 1.4)})`, fontFamily: F.serif, fontWeight: 700, fontSize: 40, color: "#6E1216", opacity: fill, whiteSpace: "nowrap", textShadow: `0 0 10px ${C.paper}` }}>অস্ট্রিয়া</div>;
        })()}
        {pins.map((p) => {
          const pl = PLACES[p.id]; const [x, y] = project(view, ...pl.ll);
          const u = lerp(f, p.at + 4, p.at + 20, 0, 1);
          return (
            <div key={p.id} style={{ position: "absolute", left: x, top: y, transform: p.side === "l" ? `translate(-100%, -50%) scale(${inv}) translateX(-16px)` : `translate(0, -50%) scale(${inv}) translateX(16px)`, transformOrigin: p.side === "l" ? "100% 50%" : "0 50%", opacity: u }}>
              <div style={{ fontFamily: F.body, fontSize: p.big ? 34 : 28, color: C.ink, background: "rgba(241,228,195,0.85)", padding: "2px 12px", borderRadius: 6, border: `1.5px solid ${C.ink}`, whiteSpace: "nowrap", boxShadow: "0 3px 8px rgba(60,40,20,0.25)" }}>
                {pl.bn}{pl.en && <span style={{ fontFamily: "Georgia, serif", fontStyle: "italic", fontSize: (p.big ? 34 : 28) * 0.62, color: C.inkSoft, marginLeft: 8 }}>{pl.en}</span>}
              </div>
            </div>
          );
        })}
      </AbsoluteFill>
      {region && (() => {
        const u = lerp(f, region.at + 10, region.at + 30, 0, 1);
        return <div style={{ position: "absolute", right: 120, top: 150, opacity: u, transform: `translateY(${(1 - u) * 20}px)`, textAlign: "right" }}>
          <div style={{ fontFamily: F.deco, fontSize: 64, color: "#7A1A1E", lineHeight: 1.1 }}>{region.label}</div>
          <div style={{ fontFamily: "Georgia, serif", fontStyle: "italic", fontSize: 30, color: C.inkSoft }}>Salzkammergut — "the salt chamber estate"</div>
        </div>;
      })()}
      <svg width="1920" height="1080" style={{ position: "absolute" }}><Compass x={1720} y={890} s={0.9} rot={interpolate(f, [0, 40], [-40, 0], clamp)} o={draw} /></svg>
      <PlateFrame o={draw} />
      {title && (
        <div style={{ position: "absolute", left: 100, top: 92, opacity: titleIn, transform: `translateY(${(1 - titleIn) * 24}px)` }}>
          <div style={{ fontFamily: F.serif, fontSize: 70, color: C.ink, lineHeight: 1.15, textShadow: `0 2px 0 ${C.paper}` }}>{title}</div>
          {sub && <div style={{ fontFamily: F.semi, fontSize: 32, color: C.red, marginTop: 6 }}>{sub}</div>}
          <div style={{ width: 360 * titleIn, height: 3, background: C.red, marginTop: 10 }} />
        </div>
      )}
      <OldFilm strength={0.8} />
      {fps < 0 && null}
    </AbsoluteFill>
  );
};
