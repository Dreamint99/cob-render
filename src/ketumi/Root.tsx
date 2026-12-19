import React from "react";
import { Composition } from "remotion";
import { KeTumiReel, KETUMI_LEN } from "./KeTumiReel";
import { KeTumiFriends, FRIENDS_LEN } from "./KeTumiFriends";
export const KeTumiRoot: React.FC = () => (
  <>
    <Composition id="KeTumiReel" component={KeTumiReel} durationInFrames={KETUMI_LEN} fps={30} width={1080} height={1920} />
    <Composition id="KeTumiFriends" component={KeTumiFriends} durationInFrames={FRIENDS_LEN} fps={30} width={1080} height={1920} />
  </>
);
