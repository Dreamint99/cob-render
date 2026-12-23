import React from "react";
import { Composition } from "remotion";
import { StoryFilm, filmLen, Film } from "./Engine";
import all from "./props.generated.json"; // built by scripts/rmlong_make.py
export const RmLongRoot: React.FC = () => <>{(all as unknown as Film[]).map((f) => <Composition key={f.id} id={`RML-${f.id}`} component={StoryFilm} durationInFrames={filmLen(f)} fps={30} width={f.vertical ? 1080 : 1920} height={f.vertical ? 1920 : 1080} defaultProps={{ film: f }} />)}</>;
