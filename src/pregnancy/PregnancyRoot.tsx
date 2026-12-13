import React from "react";
import { Composition } from "remotion";
import { PregnancyVideo, pregLen, Spec } from "./PregnancyEngine";
// SPECS-START (rewritten by scripts/pregnancy_make.py)
import S_mb_anc_schedule from "./specs/mb-anc-schedule.json";
import S_mb_baby_m1_3 from "./specs/mb-baby-m1-3.json";
import S_mb_baby_m4_6 from "./specs/mb-baby-m4-6.json";
import S_mb_baby_m7_9 from "./specs/mb-baby-m7-9.json";
import S_mb_birth_plan from "./specs/mb-birth-plan.json";
import S_mb_colostrum from "./specs/mb-colostrum.json";
import S_mb_danger_signs from "./specs/mb-danger-signs.json";
import S_mb_eat_less_myth from "./specs/mb-eat-less-myth.json";
import S_mb_father_role from "./specs/mb-father-role.json";
import S_mb_folic_acid from "./specs/mb-folic-acid.json";
import S_mb_golden_hour from "./specs/mb-golden-hour.json";
import S_mb_hospital_bag from "./specs/mb-hospital-bag.json";
import S_mb_how_to_use from "./specs/mb-how-to-use.json";
import S_mb_iron_calcium from "./specs/mb-iron-calcium.json";
import S_mb_newborn_warm_cord from "./specs/mb-newborn-warm-cord.json";
import S_mb_pnc_checks from "./specs/mb-pnc-checks.json";
import S_mb_postpartum_danger from "./specs/mb-postpartum-danger.json";
import S_mb_postpartum_mood from "./specs/mb-postpartum-mood.json";
import S_mb_preeclampsia from "./specs/mb-preeclampsia.json";
import S_mb_pregnancy_map from "./specs/mb-pregnancy-map.json";
import S_mb_pregnancy_plate from "./specs/mb-pregnancy-plate.json";
import S_mb_side_sleep from "./specs/mb-side-sleep.json";
import S_mb_walk_sleep from "./specs/mb-walk-sleep.json";
import S_preg_belly_kicks from "./specs/preg-belly-kicks.json";
import S_preg_trailer from "./specs/preg-trailer.json";
const SPECS: Spec[] = [S_mb_anc_schedule, S_mb_baby_m1_3, S_mb_baby_m4_6, S_mb_baby_m7_9, S_mb_birth_plan, S_mb_colostrum, S_mb_danger_signs, S_mb_eat_less_myth, S_mb_father_role, S_mb_folic_acid, S_mb_golden_hour, S_mb_hospital_bag, S_mb_how_to_use, S_mb_iron_calcium, S_mb_newborn_warm_cord, S_mb_pnc_checks, S_mb_postpartum_danger, S_mb_postpartum_mood, S_mb_preeclampsia, S_mb_pregnancy_map, S_mb_pregnancy_plate, S_mb_side_sleep, S_mb_walk_sleep, S_preg_belly_kicks, S_preg_trailer] as any;
// SPECS-END
export const PregnancyRoot: React.FC = () => (
  <>
    {SPECS.map((s) => (
      <Composition key={s.id} id={`PREG-${s.id}`} component={PregnancyVideo as any} durationInFrames={Math.max(60, pregLen(s))} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
