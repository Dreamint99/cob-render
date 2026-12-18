import React from "react";
import { Composition } from "remotion";
import { PlcVideo, PlcCover, plcLen, Spec } from "./PlcEngine";
// SPECS-START (rewritten by scripts/plc_make.py)
import S_plc_buy_prices from "./specs/plc-buy-prices.json";
import S_plc_counter from "./specs/plc-counter.json";
import S_plc_cv_interview from "./specs/plc-cv-interview.json";
import S_plc_dol_latch from "./specs/plc-dol-latch.json";
import S_plc_fault_meter from "./specs/plc-fault-meter.json";
import S_plc_fault_method from "./specs/plc-fault-method.json";
import S_plc_fault_phase from "./specs/plc-fault-phase.json";
import S_plc_fault_short from "./specs/plc-fault-short.json";
import S_plc_first_circuit from "./specs/plc-first-circuit.json";
import S_plc_hmi from "./specs/plc-hmi.json";
import S_plc_io_wiring from "./specs/plc-io-wiring.json";
import S_plc_jobs_path from "./specs/plc-jobs-path.json";
import S_plc_ladder_latch from "./specs/plc-ladder-latch.json";
import S_plc_parts_control from "./specs/plc-parts-control.json";
import S_plc_parts_power from "./specs/plc-parts-power.json";
import S_plc_parts_vfd_hmi_motor from "./specs/plc-parts-vfd-hmi-motor.json";
import S_plc_power_circuit from "./specs/plc-power-circuit.json";
import S_plc_project from "./specs/plc-project.json";
import S_plc_pump_auto from "./specs/plc-pump-auto.json";
import S_plc_safety_tools from "./specs/plc-safety-tools.json";
import S_plc_timer from "./specs/plc-timer.json";
import S_plc_vfd_speed from "./specs/plc-vfd-speed.json";
import S_plc_what_is_automation from "./specs/plc-what-is-automation.json";
import S_plc_wiring_practice from "./specs/plc-wiring-practice.json";
const SPECS: Spec[] = [S_plc_buy_prices, S_plc_counter, S_plc_cv_interview, S_plc_dol_latch, S_plc_fault_meter, S_plc_fault_method, S_plc_fault_phase, S_plc_fault_short, S_plc_first_circuit, S_plc_hmi, S_plc_io_wiring, S_plc_jobs_path, S_plc_ladder_latch, S_plc_parts_control, S_plc_parts_power, S_plc_parts_vfd_hmi_motor, S_plc_power_circuit, S_plc_project, S_plc_pump_auto, S_plc_safety_tools, S_plc_timer, S_plc_vfd_speed, S_plc_what_is_automation, S_plc_wiring_practice] as any;
// SPECS-END
export const PlcRoot: React.FC = () => (
  <>
    <Composition id="Plc-cover" component={PlcCover as any} durationInFrames={30} fps={30} width={1920} height={1080} defaultProps={{ view: "all" }} />
    {SPECS.map((s) => (
      <Composition key={s.id} id={`Plc-${s.id}`} component={PlcVideo as any} durationInFrames={Math.max(60, plcLen(s))} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
