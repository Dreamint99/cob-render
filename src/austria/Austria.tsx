// "অস্ট্রিয়া লবণ দিয়ে বড়লোক হলো যেভাবে" — re-edit of the owner's vlog: grade, punch-in cuts, parchment maps,
// geology simulation, salt-works and timeline graphics, kinetic Bangla text, word captions, SFX.
import React from "react";
import { AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import EDIT from "./edit.json";
import { C, FPS, clamp, lerp } from "./theme";
import { AncientMap, MapProps } from "./Maps";
import { Formation } from "./Formation";
import { SaltWorks, Timeline, TItem, WhiteGold } from "./Story";
import { Captions, Chapter, ChapterCard, LowerThird, Punch, PunchText, Tag, Word } from "./Overlays";
import { Intro, Outro } from "./Bookends";

type Gfx = { t0: number; t1: number; kind: "map" | "formation" | "timeline" | "gold" | "works"; props?: Record<string, unknown> };
type Zoom = { t0: number; t1: number; s: number; x?: number; y?: number };
type Sfx = { t: number; f: string; v?: number };
type Edit = { duration: number; zooms: Zoom[]; gfx: Gfx[]; punches: Punch[]; tags: Tag[]; chapters: Chapter[]; sfx: Sfx[]; phrases: Word[][]; intro?: { t1: number; from?: number }; outro?: { t0: number } };
const E = EDIT as unknown as Edit;

export const AUSTRIA_TOTAL = Math.round(E.duration * FPS);
const S = (p: string) => staticFile("austria/" + p);
const fr = (s: number) => Math.round(s * FPS);

const Footage: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const z = E.zooms.find((q) => t >= q.t0 && t < q.t1);
  let scale = 1.0, ox = 50, oy = 42;
  if (z) {
    const drift = interpolate(t, [z.t0, z.t1], [0, 0.025], clamp);
    scale = z.s + drift; ox = z.x ?? 50; oy = z.y ?? 40;
  }
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <OffthreadVideo src={S("footage.mp4")} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${scale})`, transformOrigin: `${ox}% ${oy}%`, filter: "contrast(1.1) saturate(1.16) brightness(1.02)" }} />
      {/* grade: graduated sky (tames the blown overcast), warm highlights, teal shadows, vignette */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(28,44,66,0.30) 0%, rgba(28,44,66,0.08) 30%, rgba(0,0,0,0) 45%)", mixBlendMode: "multiply" }} />
      <AbsoluteFill style={{ background: "linear-gradient(135deg, rgba(255,170,90,0.20), rgba(255,170,90,0) 45%, rgba(40,110,130,0.16))", mixBlendMode: "soft-light" }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.42) 100%)" }} />
    </AbsoluteFill>
  );
};

const GfxLayer: React.FC<{ g: Gfx }> = ({ g }) => {
  const f = useCurrentFrame();
  const len = fr(g.t1 - g.t0);
  const inU = lerp(f, 0, 10, 0, 1);
  const p = (g.props ?? {}) as Record<string, unknown>;
  const body = g.kind === "map" ? <AncientMap {...(p as unknown as MapProps)} len={len} />
    : g.kind === "formation" ? <Formation len={len} {...(p as object)} />
    : g.kind === "timeline" ? <Timeline len={len} items={p.items as TItem[]} title={p.title as string} />
    : g.kind === "gold" ? <WhiteGold len={len} {...(p as object)} />
    : <SaltWorks len={len} {...(p as object)} />;
  return (
    <AbsoluteFill style={{ opacity: inU, transform: `scale(${1.06 - 0.06 * inU})`, filter: `blur(${(1 - inU) * 8}px)` }}>
      {body}
    </AbsoluteFill>
  );
};

const Flash: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ background: "#FFF6E0", opacity: interpolate(f, [0, 3, 10], [0, 0.85, 0], clamp) }} />;
};

export const AustriaSalt: React.FC = () => {
  const { fps } = useVideoConfig();
  const inGfx = (t: number) => E.gfx.some((g) => t >= g.t0 - 0.1 && t < g.t1) || (E.intro ? t < E.intro.t1 : false);
  return (
    <AbsoluteFill style={{ background: C.night }}>
      <Footage />
      {E.chapters.map((c, i) => <Sequence key={`c${i}`} from={fr(c.t)} durationInFrames={75}><ChapterCard c={c} /></Sequence>)}
      {E.tags.map((tg, i) => <Sequence key={`t${i}`} from={fr(tg.t)} durationInFrames={fr(tg.dur)}><LowerThird tag={tg} /></Sequence>)}
      {E.gfx.map((g, i) => (
        <React.Fragment key={`g${i}`}>
          <Sequence from={fr(g.t0)} durationInFrames={fr(g.t1 - g.t0)}><GfxLayer g={g} /></Sequence>
          <Sequence from={fr(g.t0) - 3} durationInFrames={12}><Flash /></Sequence>
        </React.Fragment>
      ))}
      {E.punches.map((p, i) => <Sequence key={`p${i}`} from={fr(p.t)} durationInFrames={fr(p.dur)}><PunchText p={p} /></Sequence>)}
      <Captions phrases={E.phrases} hide={inGfx} />
      {E.intro && <Sequence from={fr(E.intro.from ?? 0)} durationInFrames={fr(E.intro.t1 - (E.intro.from ?? 0))}><Intro len={fr(E.intro.t1 - (E.intro.from ?? 0))} /></Sequence>}
      {E.outro && <Sequence from={fr(E.outro.t0)}><Outro len={AUSTRIA_TOTAL - fr(E.outro.t0)} /></Sequence>}
      {E.sfx.map((s, i) => <Sequence key={`s${i}`} from={Math.max(0, fr(s.t))} durationInFrames={fps * 4}><Audio src={S(`sfx/${s.f}.mp3`)} volume={s.v ?? 0.35} /></Sequence>)}
    </AbsoluteFill>
  );
};

// Graphics-only preview comp for stills (each graphic back to back).
export const AustriaGfxTest: React.FC = () => (
  <AbsoluteFill>
    {E.gfx.map((g, i) => {
      const from = E.gfx.slice(0, i).reduce((a, x) => a + fr(x.t1 - x.t0), 0);
      return <Sequence key={i} from={from} durationInFrames={fr(g.t1 - g.t0)}><GfxLayer g={g} /></Sequence>;
    })}
  </AbsoluteFill>
);
export const AUSTRIA_GFX_TOTAL = E.gfx.reduce((a, x) => a + fr(x.t1 - x.t0), 0) || 30;
