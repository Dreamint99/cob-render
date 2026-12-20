import React from "react";
import { Composition } from "remotion";
import { Episode, epTotal, Spec } from "./Episode";
import ep01 from "../../public/masumtech/ep01/props.json";

const EPS: Spec[] = [ep01 as Spec];

export const MasumTechRoot: React.FC = () => (
  <>
    {EPS.map((s) => (
      <React.Fragment key={s.id}>
        <Composition id={`MT-${s.id}`} component={Episode} durationInFrames={epTotal(s)} fps={30} width={1920} height={1080} defaultProps={{ spec: s, vertical: false }} />
        <Composition id={`MT-${s.id}-V`} component={Episode} durationInFrames={epTotal(s)} fps={30} width={1080} height={1920} defaultProps={{ spec: s, vertical: true }} />
      </React.Fragment>
    ))}
  </>
);
