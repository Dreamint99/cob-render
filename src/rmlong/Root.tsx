import React from "react";
import { Composition, Still } from "remotion";
import { StoryFilm, StoryThumb, filmLen, Film } from "./Engine";
import { BoardFilm, BoardThumb, isBoard } from "./Board";
import all from "./props.generated.json"; // built by scripts/rmlong_make.py
export const RmLongRoot: React.FC = () => <><Still id="RML-bthumb" component={BoardThumb as any} width={1920} height={1080} defaultProps={{ pack: "income", theme: "b-student", m: "img/desk1.jpg", lines: ["শিরোনাম"] } as any} /><Still id="RML-thumb" component={StoryThumb as any} width={1920} height={1080} defaultProps={{ pack: "chitmahal", theme: "case", shot: { k: "full", m: "img/dahagram-02.jpg" }, lines: ["শিরোনাম"] } as any} />{(all as unknown as Film[]).map((f) => <Composition key={f.id} id={`RML-${f.id}`} component={isBoard(f.theme) ? BoardFilm : StoryFilm} durationInFrames={filmLen(f)} fps={30} width={f.vertical ? 1080 : 1920} height={f.vertical ? 1920 : 1080} defaultProps={{ film: f }} />)}</>;
