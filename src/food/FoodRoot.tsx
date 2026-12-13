import React from "react";
import { Composition } from "remotion";
import { FoodVideo, foodLen, Spec } from "./FoodEngine";
// SPECS-START (rewritten by scripts/food_make.py)
import S_fd_01_rice_journey from "./specs/fd-01-rice-journey.json";
import S_fd_02_rice_insulin from "./specs/fd-02-rice-insulin.json";
import S_fd_03_type2_diabetes from "./specs/fd-03-type2-diabetes.json";
import S_fd_04_sugar_drinks from "./specs/fd-04-sugar-drinks.json";
import S_fd_05_oil_transfat from "./specs/fd-05-oil-transfat.json";
import S_fd_06_salt_bp from "./specs/fd-06-salt-bp.json";
import S_fd_07_junk_food from "./specs/fd-07-junk-food.json";
import S_fd_08_protein from "./specs/fd-08-protein.json";
import S_fd_09_iron_anaemia from "./specs/fd-09-iron-anaemia.json";
import S_fd_10_fibre_gut from "./specs/fd-10-fibre-gut.json";
import S_fd_11_water from "./specs/fd-11-water.json";
import S_fd_12_adulteration from "./specs/fd-12-adulteration.json";
import S_fd_13_fasting from "./specs/fd-13-fasting.json";
import S_fd_14_child_nutrition from "./specs/fd-14-child-nutrition.json";
import S_fd_15_food_labels from "./specs/fd-15-food-labels.json";
import S_fd_trailer from "./specs/fd-trailer.json";
const SPECS: Spec[] = [S_fd_01_rice_journey, S_fd_02_rice_insulin, S_fd_03_type2_diabetes, S_fd_04_sugar_drinks, S_fd_05_oil_transfat, S_fd_06_salt_bp, S_fd_07_junk_food, S_fd_08_protein, S_fd_09_iron_anaemia, S_fd_10_fibre_gut, S_fd_11_water, S_fd_12_adulteration, S_fd_13_fasting, S_fd_14_child_nutrition, S_fd_15_food_labels, S_fd_trailer] as any;
// SPECS-END
export const FoodRoot: React.FC = () => (
  <>
    {SPECS.map((s) => (
      <Composition key={s.id} id={`FOOD-${s.id}`} component={FoodVideo as any} durationInFrames={Math.max(60, foodLen(s))} fps={30} width={1920} height={1080} defaultProps={{ spec: s }} />
    ))}
  </>
);
