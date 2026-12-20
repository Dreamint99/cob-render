import React from "react";
import { Composition } from "remotion";
import { Reel, reelTotal, Spec } from "./Reel";
import eps from "./eps.generated.json";

// Real Masum reels (1080x1920). eps.generated.json = all public/masumtech/<id>/props.json, rebuilt by scripts/masumtech_eps.py.
const EPS = eps as unknown as Spec[];

export const MasumTechRoot: React.FC = () => (
  <>
    {EPS.map((s) => (
      <Composition key={s.id} id={`MT-${s.id}`} component={Reel} durationInFrames={reelTotal(s)} fps={30} width={1080} height={1920} defaultProps={{ spec: s }} />
    ))}
  </>
);
