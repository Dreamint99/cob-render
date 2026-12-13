import React from "react";
import { Composition } from "remotion";
import { Tvc, totalFrames } from "./Tvc";
export const TvcRoot: React.FC = () => (
  <>
    <Composition id="AIU-TVC-120" component={Tvc as any} fps={30} width={1920} height={1080} durationInFrames={totalFrames("120")} defaultProps={{ cut: "120" }} />
    <Composition id="AIU-TVC-60" component={Tvc as any} fps={30} width={1920} height={1080} durationInFrames={totalFrames("60")} defaultProps={{ cut: "60" }} />
    <Composition id="AIU-TVC-Reel" component={Tvc as any} fps={30} width={1080} height={1920} durationInFrames={totalFrames("60")} defaultProps={{ cut: "60" }} />
  </>
);
