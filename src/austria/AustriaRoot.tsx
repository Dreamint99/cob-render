import React from "react";
import { Composition } from "remotion";
import { AustriaSalt, AUSTRIA_TOTAL, AustriaGfxTest, AUSTRIA_GFX_TOTAL } from "./Austria";

export const AustriaRoot: React.FC = () => (
  <>
    <Composition id="AustriaSalt" component={AustriaSalt} durationInFrames={AUSTRIA_TOTAL} fps={30} width={1920} height={1080} />
    <Composition id="AustriaGfxTest" component={AustriaGfxTest} durationInFrames={AUSTRIA_GFX_TOTAL} fps={30} width={1920} height={1080} />
  </>
);
