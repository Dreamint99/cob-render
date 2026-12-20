import React from "react";
import { Composition } from "remotion";
import { Reel, reelTotal, Spec } from "./Reel";
import ep01 from "../../public/masumtech/ep01/props.json";
import ep02 from "../../public/masumtech/ep02/props.json";
import ep03 from "../../public/masumtech/ep03/props.json";
import ep04 from "../../public/masumtech/ep04/props.json";
import ep05 from "../../public/masumtech/ep05/props.json";
import ep06 from "../../public/masumtech/ep06/props.json";

// Real Masum reels (1080x1920): ep01 skills; ep02–ep06 privacy series (specs: scripts/masumtech_privacy_specs.py).
const EPS = [ep01, ep02, ep03, ep04, ep05, ep06] as unknown as Spec[];

export const MasumTechRoot: React.FC = () => (
  <>
    {EPS.map((s) => (
      <Composition key={s.id} id={`MT-${s.id}`} component={Reel} durationInFrames={reelTotal(s)} fps={30} width={1080} height={1920} defaultProps={{ spec: s }} />
    ))}
  </>
);
