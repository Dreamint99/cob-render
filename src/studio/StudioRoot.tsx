import React from "react";
import { Composition } from "remotion";
import { StudioVideo, studioLen, Spec } from "./StudioEngine";
// SPECS-START (rewritten by scripts/studio_make.py)
import S_ps_01 from "./specs/ps-01.json";
import S_ps_02 from "./specs/ps-02.json";
import S_ps_03 from "./specs/ps-03.json";
import S_ps_04 from "./specs/ps-04.json";
import S_ps_05 from "./specs/ps-05.json";
import S_ps_06 from "./specs/ps-06.json";
import S_ps_07 from "./specs/ps-07.json";
import S_ps_08_mug_press from "./specs/ps-08-mug-press.json";
import S_ps_09 from "./specs/ps-09.json";
import S_ps_10 from "./specs/ps-10.json";
import S_ps_11 from "./specs/ps-11.json";
import S_ps_12 from "./specs/ps-12.json";
import S_ps_13 from "./specs/ps-13.json";
import S_ps_14 from "./specs/ps-14.json";
import S_ps_15 from "./specs/ps-15.json";
import S_ps_16_first_print from "./specs/ps-16-first-print.json";
import S_ps_17 from "./specs/ps-17.json";
import S_ps_18 from "./specs/ps-18.json";
import S_ps_19 from "./specs/ps-19.json";
import S_ps_20 from "./specs/ps-20.json";
import S_ps_21 from "./specs/ps-21.json";
import S_ps_22 from "./specs/ps-22.json";
import S_ps_23 from "./specs/ps-23.json";
import S_ps_24 from "./specs/ps-24.json";
const SPECS: Spec[] = [S_ps_01, S_ps_02, S_ps_03, S_ps_04, S_ps_05, S_ps_06, S_ps_07, S_ps_08_mug_press, S_ps_09, S_ps_10, S_ps_11, S_ps_12, S_ps_13, S_ps_14, S_ps_15, S_ps_16_first_print, S_ps_17, S_ps_18, S_ps_19, S_ps_20, S_ps_21, S_ps_22, S_ps_23, S_ps_24] as any;
// SPECS-END
export const StudioRoot: React.FC = () => (
  <>
    {SPECS.map((s) => (
      <Composition key={s.id} id={`PS-${s.id}`} component={StudioVideo as any} durationInFrames={Math.max(60, studioLen(s))} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
