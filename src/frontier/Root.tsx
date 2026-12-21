import React from "react";
import { Composition } from "remotion";
import { Frontier, calcFrontier } from "./Frontier";
export const FrontierRoot: React.FC = () => (
  <Composition id="Frontier" component={Frontier} defaultProps={{ music: "frontier/song.mp3" as string | null }} calculateMetadata={calcFrontier} durationInFrames={4938} fps={30} width={1920} height={1080} />
);
