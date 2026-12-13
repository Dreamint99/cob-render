import React from "react";
import { Composition } from "remotion";
import { AviationVideo, aviationLen, Spec } from "./AviationEngine";
// SPECS-START (rewritten by scripts/aviation_make.py)
import S_av_01_lift from "./specs/av-01-lift.json";
import S_av_02_engine from "./specs/av-02-engine.json";
import S_av_03_altitude from "./specs/av-03-altitude.json";
import S_av_04_wing from "./specs/av-04-wing.json";
import S_av_05_takeoff from "./specs/av-05-takeoff.json";
import S_av_06_cabin from "./specs/av-06-cabin.json";
import S_av_trailer from "./specs/av-trailer.json";
const SPECS: Spec[] = [S_av_01_lift, S_av_02_engine, S_av_03_altitude, S_av_04_wing, S_av_05_takeoff, S_av_06_cabin, S_av_trailer] as any;
// SPECS-END
export const AviationRoot: React.FC = () => (
  <>
    {SPECS.map((s) => (
      <Composition key={s.id} id={`AV-${s.id}`} component={AviationVideo as any} durationInFrames={Math.max(60, aviationLen(s))} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
