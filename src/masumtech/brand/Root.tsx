import React from "react";
import { Composition } from "remotion";
import { Banner, Thumb, ThumbProps } from "./Brand";

const demo: ThumbProps = { kicker: "প্রাইভেসি সিরিজ", l1: "ফেসবুক সব", l2: "জানে!", hl: "সব", sub: "এখনই বন্ধ করুন", icon: "eye" };
export const BrandRoot: React.FC = () => (
  <>
    <Composition id="RM-thumb" component={Thumb} durationInFrames={1} fps={30} width={1280} height={720} defaultProps={demo} />
    <Composition id="RM-banner" component={Banner} durationInFrames={1} fps={30} width={2560} height={1440} />
  </>
);
