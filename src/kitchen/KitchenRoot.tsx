import React from "react";
import { Composition } from "remotion";
import { KitchenVideo, kitchenLen, Spec } from "./KitchenEngine";
// SPECS-START (rewritten by scripts/kitchen_make.py)
import S_hc_01_kitchen_safety from "./specs/hc-01-kitchen-safety.json";
import S_hc_02_knife_skills from "./specs/hc-02-knife-skills.json";
import S_hc_03_measure_heat from "./specs/hc-03-measure-heat.json";
import S_hc_04_spice_school from "./specs/hc-04-spice-school.json";
import S_hc_05_food_safety from "./specs/hc-05-food-safety.json";
import S_hc_06_beresta from "./specs/hc-06-beresta.json";
import S_hc_07_white_rice from "./specs/hc-07-white-rice.json";
import S_hc_08_masoor_dal from "./specs/hc-08-masoor-dal.json";
import S_hc_09_bhuna_khichuri from "./specs/hc-09-bhuna-khichuri.json";
import S_hc_10_three_bhorta from "./specs/hc-10-three-bhorta.json";
import S_hc_11_roti_paratha from "./specs/hc-11-roti-paratha.json";
import S_hc_12_mixed_veg from "./specs/hc-12-mixed-veg.json";
import S_hc_13_shak_bhaji from "./specs/hc-13-shak-bhaji.json";
import S_hc_14_rui_jhol from "./specs/hc-14-rui-jhol.json";
import S_hc_15_shorshe_ilish from "./specs/hc-15-shorshe-ilish.json";
import S_hc_16_chicken_curry from "./specs/hc-16-chicken-curry.json";
import S_hc_17_beef_bhuna from "./specs/hc-17-beef-bhuna.json";
import S_hc_18_egg_bhuna from "./specs/hc-18-egg-bhuna.json";
import S_hc_19_white_polao from "./specs/hc-19-white-polao.json";
import S_hc_20_morog_polao from "./specs/hc-20-morog-polao.json";
import S_hc_21_chicken_biryani from "./specs/hc-21-chicken-biryani.json";
import S_hc_22_kacchi from "./specs/hc-22-kacchi.json";
import S_hc_23_tehari from "./specs/hc-23-tehari.json";
import S_hc_24_biye_roast from "./specs/hc-24-biye-roast.json";
import S_hc_25_chicken_korma from "./specs/hc-25-chicken-korma.json";
import S_hc_26_khasi_rezala from "./specs/hc-26-khasi-rezala.json";
import S_hc_27_kala_bhuna from "./specs/hc-27-kala-bhuna.json";
import S_hc_28_borhani_salad from "./specs/hc-28-borhani-salad.json";
import S_hc_29_chingri_malaikari from "./specs/hc-29-chingri-malaikari.json";
import S_hc_30_shami_kabab from "./specs/hc-30-shami-kabab.json";
import S_hc_31_big_pot from "./specs/hc-31-big-pot.json";
import S_hc_32_firni_payesh from "./specs/hc-32-firni-payesh.json";
import S_hc_33_jorda from "./specs/hc-33-jorda.json";
import S_hc_34_semai from "./specs/hc-34-semai.json";
import S_hc_35_bhapa_chitoi from "./specs/hc-35-bhapa-chitoi.json";
import S_hc_36_patishapta from "./specs/hc-36-patishapta.json";
import S_hc_37_fried_rice from "./specs/hc-37-fried-rice.json";
import S_hc_38_chicken_chowmein from "./specs/hc-38-chicken-chowmein.json";
import S_hc_39_chilli_chicken from "./specs/hc-39-chilli-chicken.json";
import S_hc_40_thai_soup from "./specs/hc-40-thai-soup.json";
import S_hc_41_chicken_vegetable from "./specs/hc-41-chicken-vegetable.json";
import S_hc_42_sweet_sour from "./specs/hc-42-sweet-sour.json";
import S_hc_43_thai_green_curry from "./specs/hc-43-thai-green-curry.json";
import S_hc_44_cashew_salad from "./specs/hc-44-cashew-salad.json";
import S_hc_45_wonton from "./specs/hc-45-wonton.json";
import S_hc_46_spring_roll from "./specs/hc-46-spring-roll.json";
import S_hc_47_fried_prawn from "./specs/hc-47-fried-prawn.json";
import S_hc_48_chinese_menu from "./specs/hc-48-chinese-menu.json";
import S_hc_49_fried_chicken from "./specs/hc-49-fried-chicken.json";
import S_hc_50_burger from "./specs/hc-50-burger.json";
import S_hc_51_pizza from "./specs/hc-51-pizza.json";
import S_hc_52_shawarma from "./specs/hc-52-shawarma.json";
import S_hc_53_french_fries from "./specs/hc-53-french-fries.json";
import S_hc_54_sandwich from "./specs/hc-54-sandwich.json";
import S_hc_55_sponge_cake from "./specs/hc-55-sponge-cake.json";
import S_hc_56_cookies from "./specs/hc-56-cookies.json";
import S_hc_57_bread from "./specs/hc-57-bread.json";
import S_hc_58_pudding from "./specs/hc-58-pudding.json";
import S_hc_59_home_business from "./specs/hc-59-home-business.json";
import S_hc_60_final_menu from "./specs/hc-60-final-menu.json";
import S_hc_61_costing from "./specs/hc-61-costing.json";
import S_hc_62_plating from "./specs/hc-62-plating.json";
import S_hc_63_kitchen_org from "./specs/hc-63-kitchen-org.json";
import S_hc_64_menu_plan from "./specs/hc-64-menu-plan.json";
import S_hc_chicken_curry from "./specs/hc-chicken-curry.json";
const SPECS: Spec[] = [S_hc_01_kitchen_safety, S_hc_02_knife_skills, S_hc_03_measure_heat, S_hc_04_spice_school, S_hc_05_food_safety, S_hc_06_beresta, S_hc_07_white_rice, S_hc_08_masoor_dal, S_hc_09_bhuna_khichuri, S_hc_10_three_bhorta, S_hc_11_roti_paratha, S_hc_12_mixed_veg, S_hc_13_shak_bhaji, S_hc_14_rui_jhol, S_hc_15_shorshe_ilish, S_hc_16_chicken_curry, S_hc_17_beef_bhuna, S_hc_18_egg_bhuna, S_hc_19_white_polao, S_hc_20_morog_polao, S_hc_21_chicken_biryani, S_hc_22_kacchi, S_hc_23_tehari, S_hc_24_biye_roast, S_hc_25_chicken_korma, S_hc_26_khasi_rezala, S_hc_27_kala_bhuna, S_hc_28_borhani_salad, S_hc_29_chingri_malaikari, S_hc_30_shami_kabab, S_hc_31_big_pot, S_hc_32_firni_payesh, S_hc_33_jorda, S_hc_34_semai, S_hc_35_bhapa_chitoi, S_hc_36_patishapta, S_hc_37_fried_rice, S_hc_38_chicken_chowmein, S_hc_39_chilli_chicken, S_hc_40_thai_soup, S_hc_41_chicken_vegetable, S_hc_42_sweet_sour, S_hc_43_thai_green_curry, S_hc_44_cashew_salad, S_hc_45_wonton, S_hc_46_spring_roll, S_hc_47_fried_prawn, S_hc_48_chinese_menu, S_hc_49_fried_chicken, S_hc_50_burger, S_hc_51_pizza, S_hc_52_shawarma, S_hc_53_french_fries, S_hc_54_sandwich, S_hc_55_sponge_cake, S_hc_56_cookies, S_hc_57_bread, S_hc_58_pudding, S_hc_59_home_business, S_hc_60_final_menu, S_hc_61_costing, S_hc_62_plating, S_hc_63_kitchen_org, S_hc_64_menu_plan, S_hc_chicken_curry] as any;
// SPECS-END
export const KitchenRoot: React.FC = () => (
  <>
    {SPECS.map((s) => (
      <Composition key={s.id} id={`KIT-${s.id}`} component={KitchenVideo as any} durationInFrames={Math.max(60, kitchenLen(s))} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
