import React from "react";
import { Composition } from "remotion";
import { GovVideo, govLen, Spec } from "./GovEngine";
// SPECS-START (rewritten by scripts/govsvc_make.py)
import S_gs_01 from "./specs/gs-01.json";
import S_gs_02 from "./specs/gs-02.json";
import S_gs_03 from "./specs/gs-03.json";
import S_gs_04 from "./specs/gs-04.json";
import S_gs_05 from "./specs/gs-05.json";
import S_gs_06 from "./specs/gs-06.json";
import S_gs_07 from "./specs/gs-07.json";
import S_gs_08 from "./specs/gs-08.json";
import S_gs_09 from "./specs/gs-09.json";
import S_gs_10 from "./specs/gs-10.json";
import S_gs_11 from "./specs/gs-11.json";
import S_gs_12 from "./specs/gs-12.json";
const SPECS: Spec[] = [S_gs_01, S_gs_02, S_gs_03, S_gs_04, S_gs_05, S_gs_06, S_gs_07, S_gs_08, S_gs_09, S_gs_10, S_gs_11, S_gs_12] as any;
// SPECS-END
export const GovRoot: React.FC = () => (
  <>
    {SPECS.map((s) => (
      <Composition key={s.id} id={`Gov-${s.id}`} component={GovVideo as any} durationInFrames={Math.max(60, govLen(s))} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
