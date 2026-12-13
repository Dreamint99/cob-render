import React from "react";
import { Composition } from "remotion";
import { HBodyVideo, hbodyLen, Spec } from "./HBodyEngine";
// SPECS-START (rewritten by scripts/hbody_make.py)
import S_hb_anat_sample from "./specs/hb-anat-sample.json";
import S_hb_l01 from "./specs/hb-l01.json";
import S_hb_l02 from "./specs/hb-l02.json";
import S_hb_l03 from "./specs/hb-l03.json";
import S_hb_l04_heart_chambers from "./specs/hb-l04-heart-chambers.json";
import S_hb_l05_blood_journey from "./specs/hb-l05-blood-journey.json";
import S_hb_l06_lub_dub from "./specs/hb-l06-lub-dub.json";
import S_hb_l07_three_vessels from "./specs/hb-l07-three-vessels.json";
import S_hb_l08_bp_heart_attack from "./specs/hb-l08-bp-heart-attack.json";
import S_hb_l09 from "./specs/hb-l09.json";
import S_hb_l10 from "./specs/hb-l10.json";
import S_hb_l11 from "./specs/hb-l11.json";
import S_hb_l12 from "./specs/hb-l12.json";
import S_hb_l13 from "./specs/hb-l13.json";
import S_hb_l14 from "./specs/hb-l14.json";
import S_hb_l15 from "./specs/hb-l15.json";
import S_hb_l16 from "./specs/hb-l16.json";
import S_hb_l17 from "./specs/hb-l17.json";
import S_hb_l18 from "./specs/hb-l18.json";
import S_hb_l19 from "./specs/hb-l19.json";
import S_hb_l20 from "./specs/hb-l20.json";
import S_hb_l21 from "./specs/hb-l21.json";
import S_hb_l22 from "./specs/hb-l22.json";
import S_hb_l23 from "./specs/hb-l23.json";
import S_hb_l24 from "./specs/hb-l24.json";
import S_hb_l25 from "./specs/hb-l25.json";
import S_hb_l26 from "./specs/hb-l26.json";
import S_hb_l27 from "./specs/hb-l27.json";
import S_hb_l28 from "./specs/hb-l28.json";
import S_hb_l29 from "./specs/hb-l29.json";
import S_hb_l30 from "./specs/hb-l30.json";
import S_hb_l31 from "./specs/hb-l31.json";
import S_hb_l32 from "./specs/hb-l32.json";
import S_hb_l33 from "./specs/hb-l33.json";
import S_hb_l34 from "./specs/hb-l34.json";
import S_hb_l35 from "./specs/hb-l35.json";
import S_hb_l36 from "./specs/hb-l36.json";
import S_hb_l37 from "./specs/hb-l37.json";
import S_hb_l38 from "./specs/hb-l38.json";
import S_hb_trailer from "./specs/hb-trailer.json";
const SPECS: Spec[] = [S_hb_anat_sample, S_hb_l01, S_hb_l02, S_hb_l03, S_hb_l04_heart_chambers, S_hb_l05_blood_journey, S_hb_l06_lub_dub, S_hb_l07_three_vessels, S_hb_l08_bp_heart_attack, S_hb_l09, S_hb_l10, S_hb_l11, S_hb_l12, S_hb_l13, S_hb_l14, S_hb_l15, S_hb_l16, S_hb_l17, S_hb_l18, S_hb_l19, S_hb_l20, S_hb_l21, S_hb_l22, S_hb_l23, S_hb_l24, S_hb_l25, S_hb_l26, S_hb_l27, S_hb_l28, S_hb_l29, S_hb_l30, S_hb_l31, S_hb_l32, S_hb_l33, S_hb_l34, S_hb_l35, S_hb_l36, S_hb_l37, S_hb_l38, S_hb_trailer] as any;
// SPECS-END
export const HBodyRoot: React.FC = () => (
  <>
    {SPECS.map((s) => (
      <Composition key={s.id} id={`HB-${s.id}`} component={HBodyVideo as any} durationInFrames={Math.max(60, hbodyLen(s))} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
