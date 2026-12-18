import React from "react";
import { Composition } from "remotion";
import { FormulaVideo, formulaLen, Spec } from "./FormulaEngine";
// SPECS-START (rewritten by scripts/formula_make.py)
import S_fl_01 from "./specs/fl-01.json";
import S_fl_02 from "./specs/fl-02.json";
import S_fl_03 from "./specs/fl-03.json";
import S_fl_04 from "./specs/fl-04.json";
import S_fl_05 from "./specs/fl-05.json";
import S_fl_06 from "./specs/fl-06.json";
import S_fl_07 from "./specs/fl-07.json";
import S_fl_08 from "./specs/fl-08.json";
import S_fl_09 from "./specs/fl-09.json";
import S_fl_10 from "./specs/fl-10.json";
import S_fl_11 from "./specs/fl-11.json";
import S_fl_12 from "./specs/fl-12.json";
import S_fl_13 from "./specs/fl-13.json";
import S_fl_14 from "./specs/fl-14.json";
import S_fl_15 from "./specs/fl-15.json";
import S_fl_16 from "./specs/fl-16.json";
import S_fl_17 from "./specs/fl-17.json";
import S_fl_18 from "./specs/fl-18.json";
import S_fl_19 from "./specs/fl-19.json";
import S_fl_20 from "./specs/fl-20.json";
import S_fl_21 from "./specs/fl-21.json";
import S_fl_22 from "./specs/fl-22.json";
import S_fl_23 from "./specs/fl-23.json";
import S_fl_24 from "./specs/fl-24.json";
import S_fl_25 from "./specs/fl-25.json";
const SPECS: Spec[] = [S_fl_01, S_fl_02, S_fl_03, S_fl_04, S_fl_05, S_fl_06, S_fl_07, S_fl_08, S_fl_09, S_fl_10, S_fl_11, S_fl_12, S_fl_13, S_fl_14, S_fl_15, S_fl_16, S_fl_17, S_fl_18, S_fl_19, S_fl_20, S_fl_21, S_fl_22, S_fl_23, S_fl_24, S_fl_25] as any;
// SPECS-END
export const FormulaRoot: React.FC = () => (
  <>
    {SPECS.map((s) => (
      <Composition key={s.id} id={`FORMULA-${s.id}`} component={FormulaVideo as any} durationInFrames={Math.max(60, formulaLen(s))} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
