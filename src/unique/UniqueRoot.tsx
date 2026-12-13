import React from "react";
import { Composition } from "remotion";
import { UniqueVideo, uniqueLen, Spec } from "./UniqueEngine";
// SPECS-START (rewritten by scripts/unique_make.py)
import S_bee_01 from "./specs/bee-01.json";
import S_bee_02 from "./specs/bee-02.json";
import S_beekeeping_3 from "./specs/beekeeping-3.json";
import S_beekeeping_4 from "./specs/beekeeping-4.json";
import S_beekeeping_5 from "./specs/beekeeping-5.json";
import S_beekeeping_6 from "./specs/beekeeping-6.json";
import S_bird_01 from "./specs/bird-01.json";
import S_bird_02 from "./specs/bird-02.json";
import S_elec_01 from "./specs/elec-01.json";
import S_elec_02 from "./specs/elec-02.json";
import S_home_electricity_3 from "./specs/home-electricity-3.json";
import S_home_electricity_4 from "./specs/home-electricity-4.json";
import S_home_electricity_5 from "./specs/home-electricity-5.json";
import S_home_electricity_6 from "./specs/home-electricity-6.json";
import S_land_01 from "./specs/land-01.json";
import S_land_02 from "./specs/land-02.json";
import S_land_11 from "./specs/land-11.json";
import S_land_12 from "./specs/land-12.json";
import S_land_papers_3 from "./specs/land-papers-3.json";
import S_land_papers_4 from "./specs/land-papers-4.json";
import S_land_papers_5 from "./specs/land-papers-5.json";
import S_land_papers_6 from "./specs/land-papers-6.json";
import S_mush_01 from "./specs/mush-01.json";
import S_mush_02 from "./specs/mush-02.json";
import S_mushroom_farming_3 from "./specs/mushroom-farming-3.json";
import S_mushroom_farming_4 from "./specs/mushroom-farming-4.json";
import S_mushroom_farming_5 from "./specs/mushroom-farming-5.json";
import S_mushroom_farming_6 from "./specs/mushroom-farming-6.json";
import S_phone_01 from "./specs/phone-01.json";
import S_phone_02 from "./specs/phone-02.json";
import S_phone_servicing_3 from "./specs/phone-servicing-3.json";
import S_phone_servicing_4 from "./specs/phone-servicing-4.json";
import S_phone_servicing_5 from "./specs/phone-servicing-5.json";
import S_phone_servicing_6 from "./specs/phone-servicing-6.json";
import S_small_birds_3 from "./specs/small-birds-3.json";
import S_small_birds_4 from "./specs/small-birds-4.json";
import S_small_birds_5 from "./specs/small-birds-5.json";
import S_small_birds_6 from "./specs/small-birds-6.json";
import S_solar_system_3d_3 from "./specs/solar-system-3d-3.json";
import S_solar_system_3d_4 from "./specs/solar-system-3d-4.json";
import S_solar_system_3d_5 from "./specs/solar-system-3d-5.json";
import S_solar_system_3d_6 from "./specs/solar-system-3d-6.json";
import S_space_01 from "./specs/space-01.json";
import S_space_02 from "./specs/space-02.json";
const SPECS: Spec[] = [S_bee_01, S_bee_02, S_beekeeping_3, S_beekeeping_4, S_beekeeping_5, S_beekeeping_6, S_bird_01, S_bird_02, S_elec_01, S_elec_02, S_home_electricity_3, S_home_electricity_4, S_home_electricity_5, S_home_electricity_6, S_land_01, S_land_02, S_land_11, S_land_12, S_land_papers_3, S_land_papers_4, S_land_papers_5, S_land_papers_6, S_mush_01, S_mush_02, S_mushroom_farming_3, S_mushroom_farming_4, S_mushroom_farming_5, S_mushroom_farming_6, S_phone_01, S_phone_02, S_phone_servicing_3, S_phone_servicing_4, S_phone_servicing_5, S_phone_servicing_6, S_small_birds_3, S_small_birds_4, S_small_birds_5, S_small_birds_6, S_solar_system_3d_3, S_solar_system_3d_4, S_solar_system_3d_5, S_solar_system_3d_6, S_space_01, S_space_02] as any;
// SPECS-END
export const UniqueRoot: React.FC = () => (
  <>
    {SPECS.filter((s) => s.scenes.every((x) => x.frames)).map((s) => (
      <Composition key={s.id} id={`Unique-${s.id}`} component={UniqueVideo as any} durationInFrames={uniqueLen(s)} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
