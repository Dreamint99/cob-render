// Slim entry for the Play promo engine. Render: node scripts/pp_render.mjs <package>  (public dir work/pppub)
import { registerRoot } from "remotion";
import { PPRoot } from "./PPRoot";
registerRoot(PPRoot);
