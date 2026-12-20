// KeTumi "human" social posts (stills, frame 30): photo memes, নিখোঁজ বিজ্ঞপ্তি posters, a funny chart.
// Photos: public/ketumi/memes/p1..p6.jpg (free Workers AI flux, fictional people).
import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { C, HEAD, BODY, Blob } from "./KeTumiReel";

const Mark: React.FC<{ dark?: boolean }> = ({ dark }) => (
  <div style={{ position: "absolute", right: 24, bottom: 20, fontFamily: HEAD, fontWeight: 800, fontSize: 28, color: dark ? "rgba(0,0,0,.55)" : "rgba(255,255,255,.85)", textShadow: dark ? "none" : "0 2px 6px rgba(0,0,0,.6)" }}>কে তুমি? 🌚</div>
);

// ---------- photo meme: white caption block on top, real photo below (classic FB meme page look) ----------
export const MEMES: { img: string; cap: React.ReactNode }[] = [
  { img: "p1", cap: <>রাত ২টা। অচেনা একজন লিখলো:<br />"ঘুমাওনি? আমার কথা ভাবছিলে নাকি? 🌚"<br /><br />আমি:</> },
  { img: "p5", cap: <>আম্মু: এত রাতে কার সাথে হাসিস?<br />আমি: কেউ না আম্মু 🙂<br /><br />কেউ না:</> },
  { img: "p3", cap: <>স্যার ভাবছে আমি পড়ছি 📖<br />আসলে বেনামী কেউ লিখছে:<br />"নীল শার্টে আজ মারাত্মক লাগছে 🫣"</> },
  { img: "p6", cap: <>মজা করে বন্ধুকে বেনামী মেসেজ দিলাম<br />"তোকে অনেকদিন ধরে পছন্দ করি"<br />সে রিপ্লাই দিলো: "আমিও... কিন্তু তুমি কে? 😳"<br /><br />আমি:</> },
  { img: "p4", cap: <>বন্ধু: কার সাথে এত চ্যাট করিস, দেখি?<br />আমি: আমিও জানি না ভাই,<br />সে-ও জানে না আমি কে 🌚</> },
  { img: "p2", cap: <>অচেনা মানুষের সাথে চ্যাট করতে করতে<br />রিকশায় ৩ বার একই রাস্তা ঘুরলাম 😭<br />মামা: আপা নামবেন না?</> },
];
export const PhotoMeme: React.FC<{ i: number }> = ({ i }) => {
  const m = MEMES[i];
  return (
    <AbsoluteFill style={{ background: "#fff", display: "flex", flexDirection: "column" }}>
      <div style={{ padding: "34px 44px 30px", fontFamily: BODY, fontWeight: 700, fontSize: 46, lineHeight: 1.32, color: "#111" }}>{m.cap}</div>
      <div style={{ position: "relative", flex: 1, overflow: "hidden" }}>
        <Img src={staticFile(`ketumi/memes/${m.img}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 35%" }} />
        <Mark />
      </div>
    </AbsoluteFill>
  );
};

// ---------- নিখোঁজ বিজ্ঞপ্তি (missing notice, Bangladeshi newspaper/poster style) ----------
const NOTICES = [
  {
    head: "নিখোঁজ সংবাদ", id: "Posh Coconut", rows: [
      ["নাম", "Posh Coconut (আসল নাম কেউ জানে না)"],
      ["পিতার নাম", "বলা যাবে না"],
      ["বয়স", "দিনে ২৫, রাত ১২টার পর ১৭"],
      ["শেষ দেখা গেছে", "রাত ২:১৭, \"আর ৫ মিনিট\" বলে অচেনা একজনের সাথে চ্যাটে ঢুকেছে"],
      ["পরনে ছিল", "লুঙ্গি, আর এক বুক অপরাধবোধ"],
      ["চেনার উপায়", "ফোনের দিকে তাকিয়ে একা একা হাসে, কেউ ডাকলে বলে \"কিছু না\""],
    ], foot: "সন্ধান পেলে ডিস্টার্ব করবেন না। সে খুশি আছে।",
  },
  {
    head: "নিখোঁজ!", id: "Spicy Mango", rows: [
      ["নাম", "Spicy Mango (আমাদের বান্ধবী)"],
      ["পিতার নাম", "বলবে না, জিজ্ঞেস করবেন না"],
      ["শেষ কথা", "\"এক মিনিট, একটা রিপ্লাই দিয়েই আসছি\""],
      ["কতক্ষণ হলো", "৩ ঘণ্টা ৪০ মিনিট"],
      ["সাথে যা নিয়ে গেছে", "৬৭% চার্জ, আর আমাদের সব গসিপ"],
      ["বিশেষ লক্ষণ", "লজ্জায় লাল, বালিশে মুখ চেপে চিৎকার"],
    ], foot: "কেউ দেখলে বলবেন, গ্রুপে অন্তত একটা \"হুম\" দিতে 🥲",
  },
];
export const MissingNotice: React.FC<{ i: number }> = ({ i }) => {
  const n = NOTICES[i];
  return (
    <AbsoluteFill style={{ background: "#efe6cf", padding: 34 }}>
      <div style={{ position: "absolute", inset: 0, opacity: 0.25, backgroundImage: "radial-gradient(rgba(90,60,20,.35) 1px, transparent 1.5px)", backgroundSize: "7px 7px" }} />
      <div style={{ position: "relative", height: "100%", border: "6px solid #1a1a1a", outline: "2px solid #1a1a1a", outlineOffset: -16, padding: "34px 46px", display: "flex", flexDirection: "column", fontFamily: BODY, color: "#1a1a1a", transform: "rotate(-0.4deg)" }}>
        <div style={{ textAlign: "center", fontFamily: HEAD, fontWeight: 800, fontSize: 108, lineHeight: 1, color: "#b01010", letterSpacing: 2 }}>{n.head}</div>
        <div style={{ height: 4, background: "#1a1a1a", margin: "18px 0 26px" }} />
        <div style={{ display: "flex", gap: 36 }}>
          <div style={{ width: 330, flexShrink: 0 }}>
            <div style={{ width: 330, height: 420, background: "#2b2b2b", border: "6px solid #1a1a1a", display: "flex", alignItems: "flex-end", justifyContent: "center", overflow: "hidden", position: "relative", filter: "grayscale(1) contrast(1.1)" }}>
              <div style={{ position: "absolute", top: 40, width: 150, height: 150, borderRadius: 999, background: "#555" }} />
              <div style={{ width: 250, height: 170, borderRadius: "120px 120px 0 0", background: "#555" }} />
              <div style={{ position: "absolute", top: 70, fontFamily: HEAD, fontWeight: 800, fontSize: 120, color: "#ddd" }}>?</div>
            </div>
            <div style={{ marginTop: 10, textAlign: "center", fontWeight: 700, fontSize: 26, whiteSpace: "nowrap" }}>Stranger ID: {n.id}</div>
          </div>
          <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 26 }}>
            {n.rows.map(([k, v]) => (
              <div key={k} style={{ fontSize: 40, lineHeight: 1.32 }}><b>{k}:</b> {v}</div>
            ))}
          </div>
        </div>
        <div style={{ flex: 1 }} />
        <div style={{ border: "3px dashed #1a1a1a", padding: "18px 24px", fontSize: 36, fontWeight: 700, textAlign: "center", background: "rgba(255,255,255,.35)" }}>{n.foot}</div>
        <div style={{ marginTop: 16, display: "flex", justifyContent: "space-between", fontSize: 26, fontWeight: 700 }}>
          <span>প্রচারে: কে তুমি? ইউনিয়ন পরিষদ</span><span>স্মারক নং: ০২:১৭/রাত</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- funny chart: where my time goes after midnight ----------
const BARS: [string, number, string][] = [
  ["অচেনা মানুষের সাথে বেনামী আড্ডা", 61, C.yel],
  ["\"এখনই ঘুমাবো\" বলে ফোন হাতে শুয়ে থাকা", 19, C.mint],
  ["ক্রাশের স্টোরি ১৪ বার দেখা", 12, "#ff8fa3"],
  ["কে মেসেজ দিলো সেটা গেস করা", 6, "#b9b0ff"],
  ["আসলেই ঘুম", 2, "#ffffff"],
];
export const MidnightChart: React.FC = () => (
  <AbsoluteFill style={{ background: "#111019", padding: "60px 64px", fontFamily: BODY, color: "#fff" }}>
    <div style={{ fontFamily: HEAD, fontWeight: 800, fontSize: 64, lineHeight: 1.15 }}>রাত ১২টার পর আমার সময় কোথায় যায় 📊</div>
    <div style={{ marginTop: 10, fontSize: 28, color: "#9a97b8" }}>একটি "বৈজ্ঞানিক" জরিপ · নমুনা: আমি নিজে</div>
    <div style={{ marginTop: 48, display: "flex", flexDirection: "column", gap: 34 }}>
      {BARS.map(([label, v, col]) => (
        <div key={label}>
          <div style={{ display: "flex", justifyContent: "space-between", fontSize: 34, fontWeight: 700, marginBottom: 12 }}><span>{label}</span><span style={{ color: col }}>{v.toLocaleString("bn-BD")}%</span></div>
          <div style={{ height: 40, background: "rgba(255,255,255,.08)", borderRadius: 12 }}>
            <div style={{ width: `${Math.max(v, 2)}%`, height: "100%", background: col, borderRadius: 12 }} />
          </div>
        </div>
      ))}
    </div>
    <div style={{ position: "absolute", left: 64, bottom: 54, fontSize: 30, color: "#9a97b8" }}>সূত্র: আমার স্ক্রিন টাইম, যেটা আম্মুকে দেখানো নিষেধ</div>
    <Mark />
  </AbsoluteFill>
);

export const HM0 = () => <PhotoMeme i={0} />; export const HM1 = () => <PhotoMeme i={1} />; export const HM2 = () => <PhotoMeme i={2} />;
export const HM3 = () => <PhotoMeme i={3} />; export const HM4 = () => <PhotoMeme i={4} />; export const HM5 = () => <PhotoMeme i={5} />;
export const MN0 = () => <MissingNotice i={0} />; export const MN1 = () => <MissingNotice i={1} />;
