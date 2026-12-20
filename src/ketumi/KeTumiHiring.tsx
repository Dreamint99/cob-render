// KeTumi.chat poster (1080x1350): premium call for paid influencer collaborations. Still image, frame 40.
// Illustration: public/ketumi/art/w2.png (Workers AI flux, background removed with rembg).
import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";

if (typeof document !== "undefined") {
  for (const [fam, file, w] of [["Manrope", "Manrope-800.ttf", "800"], ["Manrope", "Manrope-500.ttf", "500"], ["Manrope", "Manrope-700.ttf", "700"], ["Hind", "HindSiliguri-Bold.ttf", "700"], ["Baloo", "BalooDa2.ttf", "800"]]) {
    const ff = new FontFace(fam, `url(${staticFile("fonts/" + file)})`, { weight: w });
    ff.load().then(() => document.fonts.add(ff)).catch(() => {});
  }
}
const SANS = "Manrope, sans-serif";
const K = { bg: "#0d0a26", ink: "#0d0a26", violet: "#5b4bff", lilac: "#b9b0ff", yel: "#ffd84a", cream: "#fff7e6", mint: "#3fe0b0", text: "#ecebff", dim: "#a7a3cf" };

export const KeTumiHiring: React.FC = () => (
  <AbsoluteFill style={{ background: K.bg, overflow: "hidden", fontFamily: SANS }}>
    {/* soft light + fine grid */}
    <div style={{ position: "absolute", right: -260, top: 260, width: 1000, height: 1000, borderRadius: 999, background: "radial-gradient(circle, rgba(91,75,255,.55) 0%, rgba(91,75,255,.12) 45%, transparent 70%)" }} />
    <div style={{ position: "absolute", left: -200, top: -260, width: 700, height: 700, borderRadius: 999, background: "radial-gradient(circle, rgba(255,216,74,.16) 0%, transparent 65%)" }} />
    <div style={{ position: "absolute", inset: 0, backgroundImage: "linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px)", backgroundSize: "60px 60px" }} />

    {/* brand bar */}
    <div style={{ position: "absolute", left: 80, top: 72, right: 80, display: "flex", alignItems: "center", justifyContent: "space-between" }}>
      <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
        <div style={{ background: K.yel, color: K.ink, borderRadius: 16, padding: "2px 18px 8px", fontFamily: "Baloo, sans-serif", fontWeight: 800, fontSize: 40 }}>কে তুমি?</div>
        <div style={{ color: "#fff", fontWeight: 800, fontSize: 34, letterSpacing: -0.5 }}>ketumi.chat</div>
      </div>
      <div style={{ color: K.dim, fontWeight: 700, fontSize: 22, letterSpacing: 4, border: "1.5px solid rgba(255,255,255,.18)", borderRadius: 99, padding: "10px 22px" }}>CREATOR PROGRAM</div>
    </div>

    {/* headline */}
    <div style={{ position: "absolute", left: 80, top: 220, zIndex: 2 }}>
      <div style={{ display: "flex", alignItems: "center", gap: 16, color: K.yel, fontWeight: 800, fontSize: 28, letterSpacing: 6 }}>
        <div style={{ width: 46, height: 3, background: K.yel, borderRadius: 3 }} /> WE'RE LOOKING FOR
      </div>
      <div style={{ marginTop: 22, color: "#fff", fontWeight: 800, fontSize: 104, lineHeight: 0.98, letterSpacing: -4 }}>
        Social<br />Media<br /><span style={{ background: `linear-gradient(90deg, ${K.lilac}, ${K.yel})`, WebkitBackgroundClip: "text", color: "transparent" }}>Influencers</span>
      </div>
      <div style={{ marginTop: 34, display: "inline-flex", alignItems: "center", gap: 14, background: "rgba(63,224,176,.12)", border: `1.5px solid ${K.mint}`, color: K.mint, borderRadius: 99, padding: "14px 30px", fontWeight: 800, fontSize: 32 }}>
        <div style={{ width: 12, height: 12, borderRadius: 99, background: K.mint }} /> Paid collaboration
      </div>
      <div style={{ marginTop: 26, color: K.dim, fontWeight: 700, fontSize: 24, lineHeight: 1.6 }}>TikTok · Instagram<br />Facebook · YouTube</div>
    </div>

    {/* illustration */}
    <div style={{ position: "absolute", right: 10, top: 510, width: 520, height: 520, borderRadius: 999, background: `linear-gradient(160deg, ${K.violet}, #2a1f8f)`, boxShadow: "0 40px 120px rgba(91,75,255,.45)" }} />
    <Img src={staticFile("ketumi/art/w2.png")} style={{ position: "absolute", right: -40, top: 440, width: 620, height: 620, objectFit: "contain", filter: "drop-shadow(0 30px 40px rgba(0,0,0,.35))" }} />

    {/* contact card */}
    <div style={{ position: "absolute", zIndex: 3, left: 80, right: 80, bottom: 80, background: K.cream, borderRadius: 36, padding: "38px 46px", display: "flex", alignItems: "center", justifyContent: "space-between", boxShadow: "0 30px 80px rgba(0,0,0,.45)" }}>
      <div>
        <div style={{ color: "#5b5878", fontWeight: 700, fontSize: 26 }}>Send your portfolio for details</div>
        <div style={{ color: K.ink, fontWeight: 800, fontSize: 58, letterSpacing: -1.5, marginTop: 6 }}>media@ketumi.chat</div>
        <div style={{ color: "#5b5878", fontWeight: 700, fontSize: 24, marginTop: 8 }}>or inbox our Facebook page</div>
      </div>
      <div style={{ width: 120, height: 120, borderRadius: 32, background: K.ink, display: "flex", alignItems: "center", justifyContent: "center" }}>
        <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke={K.yel} strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12h14M13 6l6 6-6 6" /></svg>
      </div>
    </div>
  </AbsoluteFill>
);
