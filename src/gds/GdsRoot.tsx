import React from "react";
import { Composition } from "remotion";
import { GdsVideo, gdsLen, Spec } from "./GdsEngine";
import { GdsShort, shortLen } from "./GdsShort";
// SPECS-START (rewritten by scripts/gds_make.py)
import S_adm_avoid from "./specs/adm-avoid.json";
import S_adm_dispute from "./specs/adm-dispute.json";
import S_agency_types_iata from "./specs/agency-types-iata.json";
import S_airline_codes_alliances from "./specs/airline-codes-alliances.json";
import S_airline_portals_ndc_lcc from "./specs/airline-portals-ndc-lcc.json";
import S_baggage from "./specs/baggage.json";
import S_bsp_report_step_by_step from "./specs/bsp-report-step-by-step.json";
import S_bsp_settlement from "./specs/bsp-settlement.json";
import S_case_date_change_call from "./specs/case-date-change-call.json";
import S_case_student from "./specs/case-student.json";
import S_child_infant_special_fares from "./specs/child-infant-special-fares.json";
import S_clinic_names from "./specs/clinic-names.json";
import S_clinic_names_s1 from "./specs/clinic-names-s1.json";
import S_clinic_names_s2 from "./specs/clinic-names-s2.json";
import S_clinic_names_s3 from "./specs/clinic-names-s3.json";
import S_clinic_names_s4 from "./specs/clinic-names-s4.json";
import S_clinic_names_s5 from "./specs/clinic-names-s5.json";
import S_clinic_names_s6 from "./specs/clinic-names-s6.json";
import S_clinic_names_s7 from "./specs/clinic-names-s7.json";
import S_clinic_save from "./specs/clinic-save.json";
import S_clinic_save_s1 from "./specs/clinic-save-s1.json";
import S_clinic_save_s2 from "./specs/clinic-save-s2.json";
import S_clinic_save_s3 from "./specs/clinic-save-s3.json";
import S_clinic_save_s4 from "./specs/clinic-save-s4.json";
import S_clinic_save_s5 from "./specs/clinic-save-s5.json";
import S_clinic_signin from "./specs/clinic-signin.json";
import S_clinic_tl_rf from "./specs/clinic-tl-rf.json";
import S_clinic_tl_rf_s1 from "./specs/clinic-tl-rf-s1.json";
import S_clinic_tl_rf_s2 from "./specs/clinic-tl-rf-s2.json";
import S_clinic_tl_rf_s3 from "./specs/clinic-tl-rf-s3.json";
import S_clinic_tl_rf_s4 from "./specs/clinic-tl-rf-s4.json";
import S_commission_profit from "./specs/commission-profit.json";
import S_connections_mct from "./specs/connections-mct.json";
import S_contact_tktl_rf_save from "./specs/contact-tktl-rf-save.json";
import S_currency_bsp_rate from "./specs/currency-bsp-rate.json";
import S_customer_service from "./specs/customer-service.json";
import S_cv_interview from "./specs/cv-interview.json";
import S_cv_templates from "./specs/cv-templates.json";
import S_emd from "./specs/emd.json";
import S_ethics_fraud from "./specs/ethics-fraud.json";
import S_eticket_basics from "./specs/eticket-basics.json";
import S_fare_calc_line from "./specs/fare-calc-line.json";
import S_fare_construction from "./specs/fare-construction.json";
import S_fare_rules from "./specs/fare-rules.json";
import S_first_90_days from "./specs/first-90-days.json";
import S_frequent_flyer_apis from "./specs/frequent-flyer-apis.json";
import S_full_pnr_task from "./specs/full-pnr-task.json";
import S_galileo_availability_sell from "./specs/galileo-availability-sell.json";
import S_galileo_basics from "./specs/galileo-basics.json";
import S_galileo_pnr_fields from "./specs/galileo-pnr-fields.json";
import S_galileo_ssr_seats_fares from "./specs/galileo-ssr-seats-fares.json";
import S_galileo_ticket_queues from "./specs/galileo-ticket-queues.json";
import S_geography_areas_time from "./specs/geography-areas-time.json";
import S_group_bookings from "./specs/group-bookings.json";
import S_hajj_umrah_ticketing from "./specs/hajj-umrah-ticketing.json";
import S_iata_city_airport_codes from "./specs/iata-city-airport-codes.json";
import S_interview_question_bank from "./specs/interview-question-bank.json";
import S_involuntary_changes from "./specs/involuntary-changes.json";
import S_issue_ticket from "./specs/issue-ticket.json";
import S_journey_types_cabins_classes from "./specs/journey-types-cabins-classes.json";
import S_migrant_worker_travel from "./specs/migrant-worker-travel.json";
import S_names_chd_inf from "./specs/names-chd-inf.json";
import S_ndc_direct from "./specs/ndc-direct.json";
import S_ota_law_2026 from "./specs/ota-law-2026.json";
import S_ota_marketing_trust from "./specs/ota-marketing-trust.json";
import S_ota_operations from "./specs/ota-operations.json";
import S_ota_tech_stack from "./specs/ota-tech-stack.json";
import S_passport_visa_transit from "./specs/passport-visa-transit.json";
import S_payments_chargeback_fraud from "./specs/payments-chargeback-fraud.json";
import S_phone_whatsapp_scripts from "./specs/phone-whatsapp-scripts.json";
import S_pnr_mandatory_elements from "./specs/pnr-mandatory-elements.json";
import S_post_refund from "./specs/post-refund.json";
import S_post_reissue from "./specs/post-reissue.json";
import S_post_void from "./specs/post-void.json";
import S_practical_test_rehearsal from "./specs/practical-test-rehearsal.json";
import S_pricing_store from "./specs/pricing-store.json";
import S_queue_schedule_change from "./specs/queue-schedule-change.json";
import S_queues_schedule_change from "./specs/queues-schedule-change.json";
import S_quotation_practice from "./specs/quotation-practice.json";
import S_read_fare_rule_categories from "./specs/read-fare-rule-categories.json";
import S_registration_law from "./specs/registration-law.json";
import S_reissue_exchange from "./specs/reissue-exchange.json";
import S_retrieve_modify_split from "./specs/retrieve-modify-split.json";
import S_return_multicity from "./specs/return-multicity.json";
import S_sabre_availability_sell from "./specs/sabre-availability-sell.json";
import S_sabre_basics from "./specs/sabre-basics.json";
import S_sabre_pnr_fields from "./specs/sabre-pnr-fields.json";
import S_sabre_pricing_ticket from "./specs/sabre-pricing-ticket.json";
import S_sabre_ssr_seats from "./specs/sabre-ssr-seats.json";
import S_sabre_void_refund_queues from "./specs/sabre-void-refund-queues.json";
import S_seat_map from "./specs/seat-map.json";
import S_selling_seats from "./specs/selling-seats.json";
import S_sim_first_steps from "./specs/sim-first-steps.json";
import S_sim_mock_tests from "./specs/sim-mock-tests.json";
import S_split_pnr from "./specs/split-pnr.json";
import S_ssr_osi_docs from "./specs/ssr-osi-docs.json";
import S_status_codes from "./specs/status-codes.json";
import S_taxes_fees from "./specs/taxes-fees.json";
import S_timatic_concept from "./specs/timatic-concept.json";
import S_timetable_vs_availability from "./specs/timetable-vs-availability.json";
import S_travel_industry_careers from "./specs/travel-industry-careers.json";
import S_void_vs_refund from "./specs/void-vs-refund.json";
import S_waitlist_open_arnk_passive from "./specs/waitlist-open-arnk-passive.json";
import S_walk_amadeus from "./specs/walk-amadeus.json";
import S_walk_family from "./specs/walk-family.json";
import S_walk_galileo from "./specs/walk-galileo.json";
import S_walk_sabre from "./specs/walk-sabre.json";
import S_walk_umrah from "./specs/walk-umrah.json";
import S_walk_worker from "./specs/walk-worker.json";
import S_what_is_gds_ndc from "./specs/what-is-gds-ndc.json";
import S_what_is_ota from "./specs/what-is-ota.json";
import S_written_mock from "./specs/written-mock.json";
const SPECS: Spec[] = [S_adm_avoid, S_adm_dispute, S_agency_types_iata, S_airline_codes_alliances, S_airline_portals_ndc_lcc, S_baggage, S_bsp_report_step_by_step, S_bsp_settlement, S_case_date_change_call, S_case_student, S_child_infant_special_fares, S_clinic_names, S_clinic_names_s1, S_clinic_names_s2, S_clinic_names_s3, S_clinic_names_s4, S_clinic_names_s5, S_clinic_names_s6, S_clinic_names_s7, S_clinic_save, S_clinic_save_s1, S_clinic_save_s2, S_clinic_save_s3, S_clinic_save_s4, S_clinic_save_s5, S_clinic_signin, S_clinic_tl_rf, S_clinic_tl_rf_s1, S_clinic_tl_rf_s2, S_clinic_tl_rf_s3, S_clinic_tl_rf_s4, S_commission_profit, S_connections_mct, S_contact_tktl_rf_save, S_currency_bsp_rate, S_customer_service, S_cv_interview, S_cv_templates, S_emd, S_ethics_fraud, S_eticket_basics, S_fare_calc_line, S_fare_construction, S_fare_rules, S_first_90_days, S_frequent_flyer_apis, S_full_pnr_task, S_galileo_availability_sell, S_galileo_basics, S_galileo_pnr_fields, S_galileo_ssr_seats_fares, S_galileo_ticket_queues, S_geography_areas_time, S_group_bookings, S_hajj_umrah_ticketing, S_iata_city_airport_codes, S_interview_question_bank, S_involuntary_changes, S_issue_ticket, S_journey_types_cabins_classes, S_migrant_worker_travel, S_names_chd_inf, S_ndc_direct, S_ota_law_2026, S_ota_marketing_trust, S_ota_operations, S_ota_tech_stack, S_passport_visa_transit, S_payments_chargeback_fraud, S_phone_whatsapp_scripts, S_pnr_mandatory_elements, S_post_refund, S_post_reissue, S_post_void, S_practical_test_rehearsal, S_pricing_store, S_queue_schedule_change, S_queues_schedule_change, S_quotation_practice, S_read_fare_rule_categories, S_registration_law, S_reissue_exchange, S_retrieve_modify_split, S_return_multicity, S_sabre_availability_sell, S_sabre_basics, S_sabre_pnr_fields, S_sabre_pricing_ticket, S_sabre_ssr_seats, S_sabre_void_refund_queues, S_seat_map, S_selling_seats, S_sim_first_steps, S_sim_mock_tests, S_split_pnr, S_ssr_osi_docs, S_status_codes, S_taxes_fees, S_timatic_concept, S_timetable_vs_availability, S_travel_industry_careers, S_void_vs_refund, S_waitlist_open_arnk_passive, S_walk_amadeus, S_walk_family, S_walk_galileo, S_walk_sabre, S_walk_umrah, S_walk_worker, S_what_is_gds_ndc, S_what_is_ota, S_written_mock] as any;
// SPECS-END

// 16:9 lessons → Gds-<id>; specs with "format": "short" → 9:16 reels GdsShort-<id>.
// A spec written by gds_specs.py but not yet through gds_make.py (no voice → no "frames") is left out, so it cannot break the studio.
const READY = SPECS.filter((s: any) => (s.scenes || []).length > 0 && s.scenes.every((x: any) => typeof x.frames === "number"));
export const GdsRoot: React.FC = () => (
  <>
    {READY.filter((s: any) => s.format !== "short").map((s) => (
      <Composition key={s.id} id={`Gds-${s.id}`} component={GdsVideo as any} durationInFrames={gdsLen(s)} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
    {READY.filter((s: any) => s.format === "short").map((s) => (
      <Composition key={s.id} id={`GdsShort-${s.id}`} component={GdsShort as any} durationInFrames={shortLen(s)} fps={30} width={1080} height={1920} defaultProps={{ spec: s }} />
    ))}
  </>
);
