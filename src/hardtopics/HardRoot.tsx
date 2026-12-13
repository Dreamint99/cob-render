import React from "react";
import { Composition } from "remotion";
import { HardVideo, hardLen, Spec } from "./HardEngine";
// SPECS-START (rewritten by scripts/hard_make.py)
import S_cnc_fdm_process from "./specs/cnc-fdm-process.json";
import S_cnc_first_layer from "./specs/cnc-first-layer.json";
import S_cnc_gcode from "./specs/cnc-gcode.json";
import S_cnc_intro from "./specs/cnc-intro.json";
import S_cnc_materials from "./specs/cnc-materials.json";
import S_cnc_pcb_fab from "./specs/cnc-pcb-fab.json";
import S_cnc_pcb_flow from "./specs/cnc-pcb-flow.json";
import S_cnc_pcb_parts from "./specs/cnc-pcb-parts.json";
import S_cnc_print_faults from "./specs/cnc-print-faults.json";
import S_cnc_safety from "./specs/cnc-safety.json";
import S_cnc_soldering from "./specs/cnc-soldering.json";
import S_cnc_toolpath from "./specs/cnc-toolpath.json";
import S_elec_analog_read from "./specs/elec-analog-read.json";
import S_elec_blink from "./specs/elec-blink.json";
import S_elec_button from "./specs/elec-button.json";
import S_elec_buzzer from "./specs/elec-buzzer.json";
import S_elec_led from "./specs/elec-led.json";
import S_elec_multimeter from "./specs/elec-multimeter.json";
import S_elec_pwm from "./specs/elec-pwm.json";
import S_elec_resistor from "./specs/elec-resistor.json";
import S_elec_serial from "./specs/elec-serial.json";
import S_elec_series_parallel from "./specs/elec-series-parallel.json";
import S_elec_traffic_project from "./specs/elec-traffic-project.json";
import S_elec_ultrasonic from "./specs/elec-ultrasonic.json";
import S_law_arrest_rights from "./specs/law-arrest-rights.json";
import S_law_bail from "./specs/law-bail.json";
import S_law_case_steps from "./specs/law-case-steps.json";
import S_law_civil_criminal from "./specs/law-civil-criminal.json";
import S_law_consumer from "./specs/law-consumer.json";
import S_law_courts from "./specs/law-courts.json";
import S_law_deed_basics from "./specs/law-deed-basics.json";
import S_law_gd_fir from "./specs/law-gd-fir.json";
import S_law_legal_aid from "./specs/law-legal-aid.json";
import S_med_ct from "./specs/med-ct.json";
import S_med_ecg_artifact from "./specs/med-ecg-artifact.json";
import S_med_ecg_grid from "./specs/med-ecg-grid.json";
import S_med_ecg_leads from "./specs/med-ecg-leads.json";
import S_med_ecg_rhythm from "./specs/med-ecg-rhythm.json";
import S_med_heart_electric from "./specs/med-heart-electric.json";
import S_med_mri from "./specs/med-mri.json";
import S_med_ultrasound from "./specs/med-ultrasound.json";
import S_med_us_doppler from "./specs/med-us-doppler.json";
import S_med_us_prep from "./specs/med-us-prep.json";
import S_med_xray from "./specs/med-xray.json";
const SPECS: Spec[] = [S_cnc_fdm_process, S_cnc_first_layer, S_cnc_gcode, S_cnc_intro, S_cnc_materials, S_cnc_pcb_fab, S_cnc_pcb_flow, S_cnc_pcb_parts, S_cnc_print_faults, S_cnc_safety, S_cnc_soldering, S_cnc_toolpath, S_elec_analog_read, S_elec_blink, S_elec_button, S_elec_buzzer, S_elec_led, S_elec_multimeter, S_elec_pwm, S_elec_resistor, S_elec_serial, S_elec_series_parallel, S_elec_traffic_project, S_elec_ultrasonic, S_law_arrest_rights, S_law_bail, S_law_case_steps, S_law_civil_criminal, S_law_consumer, S_law_courts, S_law_deed_basics, S_law_gd_fir, S_law_legal_aid, S_med_ct, S_med_ecg_artifact, S_med_ecg_grid, S_med_ecg_leads, S_med_ecg_rhythm, S_med_heart_electric, S_med_mri, S_med_ultrasound, S_med_us_doppler, S_med_us_prep, S_med_xray] as any;
// SPECS-END
export const HardRoot: React.FC = () => (
  <>
    {SPECS.map((s) => (
      <Composition key={s.id} id={`Hard-${s.id}`} component={HardVideo as any} durationInFrames={hardLen(s)} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
