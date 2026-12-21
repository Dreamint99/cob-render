import React from "react";
import { Composition } from "remotion";
import { KeTumiReel, KETUMI_LEN } from "./KeTumiReel";
import { KeTumiFriends, FRIENDS_LEN } from "./KeTumiFriends";
import { KeTumiHiring } from "./KeTumiHiring";
import { HM0, HM1, HM2, HM3, HM4, HM5, MN0, MN1, MidnightChart } from "./KeTumiHuman";
import { KTDaily, ktMeta } from "./KTDaily";
import { KTLogo, KTBanner } from "./KTBrand";
import { KTSong, SONG_FRAMES, SONG2, SONG2_FRAMES } from "./KTSong";
import { KeTumiMeme1, KeTumiMeme2, KeTumiMeme3 } from "./KeTumiMemes";
export const KeTumiRoot: React.FC = () => (
  <>
    <Composition id="KTLogo" component={KTLogo} durationInFrames={1} fps={30} width={800} height={800} />
    <Composition id="KTBanner" component={KTBanner} durationInFrames={1} fps={30} width={2560} height={1440} />
    <Composition id="KTSong" component={KTSong} durationInFrames={SONG_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="KTSong2" component={KTSong as any} durationInFrames={SONG2_FRAMES} fps={30} width={1080} height={1920} defaultProps={{ song: SONG2 } as any} />
    <Composition id="KTDaily" component={KTDaily as any} durationInFrames={300} fps={30} width={1080} height={1920} calculateMetadata={ktMeta as any} defaultProps={{ id: "x", music: "ketumi/music.mp3", theme: 0, scenes: [] } as any} />
    <Composition id="KeTumiReel" component={KeTumiReel} durationInFrames={KETUMI_LEN} fps={30} width={1080} height={1920} />
    <Composition id="KeTumiFriends" component={KeTumiFriends} durationInFrames={FRIENDS_LEN} fps={30} width={1080} height={1920} />
    <Composition id="KeTumiHiring" component={KeTumiHiring} durationInFrames={60} fps={30} width={1080} height={1350} />
    <Composition id="KeTumiMeme1" component={KeTumiMeme1} durationInFrames={60} fps={30} width={1080} height={1080} />
    <Composition id="KeTumiMeme2" component={KeTumiMeme2} durationInFrames={60} fps={30} width={1080} height={1080} />
    <Composition id="KeTumiMeme3" component={KeTumiMeme3} durationInFrames={60} fps={30} width={1080} height={1080} />
    <Composition id="KTH-HM0" component={HM0} durationInFrames={60} fps={30} width={1080} height={1200} />
    <Composition id="KTH-HM1" component={HM1} durationInFrames={60} fps={30} width={1080} height={1200} />
    <Composition id="KTH-HM2" component={HM2} durationInFrames={60} fps={30} width={1080} height={1200} />
    <Composition id="KTH-HM3" component={HM3} durationInFrames={60} fps={30} width={1080} height={1250} />
    <Composition id="KTH-HM4" component={HM4} durationInFrames={60} fps={30} width={1080} height={1200} />
    <Composition id="KTH-HM5" component={HM5} durationInFrames={60} fps={30} width={1080} height={1200} />
    <Composition id="KTH-MN0" component={MN0} durationInFrames={60} fps={30} width={1080} height={1350} />
    <Composition id="KTH-MN1" component={MN1} durationInFrames={60} fps={30} width={1080} height={1350} />
    <Composition id="KTH-MidnightChart" component={MidnightChart} durationInFrames={60} fps={30} width={1080} height={1200} />
  </>
);
