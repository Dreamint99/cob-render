import React from "react";
import { Composition } from "remotion";
import { Reel, reelTotal, Spec } from "./Reel";
import ep01 from "../../public/masumtech/ep01/props.json";

// Owner 2026-12-20: reels first (1080x1920), name lockup on top, no avatar.
const EPS: Spec[] = [ep01 as Spec];

export const MasumTechRoot: React.FC = () => (
  <>
    {EPS.map((s) => (
      <Composition key={s.id} id={`MT-${s.id}`} component={Reel} durationInFrames={reelTotal(s)} fps={30} width={1080} height={1920} defaultProps={{ spec: s }} />
    ))}
  </>
);
