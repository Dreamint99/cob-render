import React from "react";
import { Composition } from "remotion";
import { UpVideo, upLen, Spec } from "./UpEngine";
// SPECS-START (rewritten by scripts/upelect_make.py)
import S_up_01 from "./specs/up-01.json";
import S_up_02 from "./specs/up-02.json";
import S_up_03 from "./specs/up-03.json";
import S_up_04 from "./specs/up-04.json";
import S_up_05 from "./specs/up-05.json";
import S_up_06 from "./specs/up-06.json";
import S_up_07 from "./specs/up-07.json";
import S_up_08 from "./specs/up-08.json";
import S_up_09 from "./specs/up-09.json";
import S_up_10 from "./specs/up-10.json";
import S_up_11 from "./specs/up-11.json";
import S_up_12 from "./specs/up-12.json";
import S_up_13 from "./specs/up-13.json";
import S_up_14 from "./specs/up-14.json";
import S_up_15 from "./specs/up-15.json";
import S_up_16 from "./specs/up-16.json";
import S_up_17 from "./specs/up-17.json";
import S_up_myths from "./specs/up-myths.json";
import S_up_panel from "./specs/up-panel.json";
const SPECS: Spec[] = [S_up_01, S_up_02, S_up_03, S_up_04, S_up_05, S_up_06, S_up_07, S_up_08, S_up_09, S_up_10, S_up_11, S_up_12, S_up_13, S_up_14, S_up_15, S_up_16, S_up_17, S_up_myths, S_up_panel] as any;
// SPECS-END
export const UpRoot: React.FC = () => (
  <>
    {SPECS.map((s) => (
      <Composition key={s.id} id={`Up-${s.id}`} component={UpVideo as any} durationInFrames={Math.max(60, upLen(s))} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
