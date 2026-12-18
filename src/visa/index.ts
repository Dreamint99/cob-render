// Separate Remotion entry for the visa course videos (keeps src/Root.tsx untouched): scripts/visa_make.py
import { registerRoot } from "remotion";
import { VisaRoot } from "./VisaRoot";
registerRoot(VisaRoot);
