import React from "react";
import { Composition } from "remotion";
import { PlayPromo, calcMeta, PromoProps } from "./PlayPromo";
import def from "../../work/pp/props/com.ninetymins.app.json";

export const PPRoot: React.FC = () => (
  <Composition id="PlayPromo" component={PlayPromo} width={1920} height={1080} fps={30} durationInFrames={900}
    defaultProps={def as unknown as PromoProps} calculateMetadata={calcMeta} />
);
