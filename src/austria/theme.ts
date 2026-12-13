import { Easing, interpolate, staticFile } from "remotion";

export const FPS = 30;
export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const ease = Easing.bezier(0.22, 1, 0.36, 1);
export const lerp = (f: number, a: number, b: number, x: number, y: number, e = ease) =>
  interpolate(f, [a, b], [x, y], { ...clamp, easing: e });

// Palette: aged parchment, iron-gall ink, salt white, Habsburg red, gold.
export const C = {
  paper: "#E9D9B4", paperDark: "#C9AE7C", paperEdge: "#7A5A2E",
  ink: "#3B2A17", inkSoft: "#6B5232",
  red: "#A8262B", redSoft: "#C9473C", gold: "#D9A441", goldLight: "#F3D58A",
  salt: "#F6F3EA", sea: "#2E6E86", seaDeep: "#173F52", night: "#0E0B08",
};

export const F = {
  bold: "AnekBangla800, 'Anek Bangla', 'Hind Siliguri', sans-serif",
  body: "HindBold, 'Hind Siliguri', sans-serif",
  semi: "HindSemi, 'Hind Siliguri', sans-serif",
  serif: "Tiro, 'Tiro Bangla', 'Noto Serif Bengali', serif",
  deco: "Galada, 'Tiro Bangla', serif",
  latin: "Cinzel, 'Trajan Pro', 'Times New Roman', serif",
};

if (typeof document !== "undefined") {
  const fonts: [string, string][] = [
    ["AnekBangla800", "AnekBangla-800.ttf"], ["HindBold", "HindSiliguri-Bold.ttf"], ["HindSemi", "HindSiliguri-SemiBold.ttf"],
    ["Tiro", "TiroBangla-Regular.ttf"], ["Galada", "Galada-Regular.ttf"],
  ];
  for (const [name, file] of fonts) {
    const ff = new FontFace(name, `url(${staticFile("fonts/" + file)})`);
    ff.load().then(() => document.fonts.add(ff)).catch(() => {});
  }
}

export const bn = (n: number | string) => String(n).replace(/\d/g, (d) => "০১২৩৪৫৬৭৮৯"[+d]);
