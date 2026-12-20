// KeTumi.chat Bangla memes (1080x1080 stills) for adda / funny Facebook groups. Render frame 30.
import React from "react";
import { AbsoluteFill } from "remotion";
import { C, HEAD, BODY, Sticker, Blob } from "./KeTumiReel";

const Top: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <div style={{ background: "#fff", color: "#111", padding: "44px 60px 40px", fontFamily: HEAD, fontWeight: 800, fontSize: 58, lineHeight: 1.25, borderBottom: `8px solid ${C.ink}` }}>{children}</div>
);
const Brand: React.FC = () => (
  <div style={{ position: "absolute", right: 34, bottom: 28, display: "flex", alignItems: "center", gap: 12, opacity: 0.95 }}>
    <div style={{ background: C.yel, color: C.ink, border: `4px solid ${C.ink}`, borderRadius: 14, padding: "0 14px 4px", fontFamily: HEAD, fontWeight: 800, fontSize: 30 }}>কে তুমি?</div>
    <div style={{ color: "#fff", fontFamily: BODY, fontWeight: 700, fontSize: 28 }}>ketumi.chat</div>
  </div>
);
const Night: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <div style={{ position: "relative", flex: 1, background: `radial-gradient(700px 500px at 30% 20%, #5a4ff0 0%, transparent 60%), linear-gradient(180deg, ${C.bg1}, ${C.bg2})`, overflow: "hidden" }}>
    {Array.from({ length: 22 }, (_, i) => <div key={i} style={{ position: "absolute", left: (i * 173) % 1080, top: (i * 97) % 800, width: 6, height: 6, borderRadius: 9, background: i % 4 ? "#fff" : C.yel, opacity: 0.5 }} />)}
    {children}
    <Brand />
  </div>
);
const Msg: React.FC<{ text: string; bg?: string; rot?: number }> = ({ text, bg = C.cream, rot = 0 }) => (
  <Sticker bg={bg} r={30} sh={8} style={{ padding: "16px 28px", fontFamily: HEAD, fontWeight: 800, fontSize: 40, lineHeight: 1.2, transform: `rotate(${rot}deg)`, alignSelf: "flex-start" }}>
    <span style={{ fontFamily: BODY, fontSize: 22, opacity: 0.6, display: "block", marginBottom: 2 }}>🤫 বেনামী</span>{text}
  </Sticker>
);

// 1) "I don't think about you" vs the inbox
export const KeTumiMeme1: React.FC = () => (
  <AbsoluteFill style={{ display: "flex", flexDirection: "column" }}>
    <Top>বন্ধু: "তোকে নিয়ে কিছুই ভাবি না" 🙄<br /><span style={{ color: "#6a5cff" }}>ওই রাতেই আমার KeTumi ইনবক্স:</span></Top>
    <Night>
      <div style={{ position: "absolute", left: 60, top: 46, display: "flex", flexDirection: "column", gap: 22, width: 700 }}>
        <Msg text="তোর হাসিটা জোস 😳" />
        <Msg text="সত্যি বলি? ক্লাসে তোকেই দেখি 👀" bg={C.yel} rot={-1.5} />
        <Msg text="তুই না থাকলে আড্ডা জমে না" bg="#c9f7e7" rot={1} />
        <Msg text="কে আমি? বলবো না 😌" />
      </div>
      <div style={{ position: "absolute", right: 50, top: 150 }}><Blob size={260} mood="wow" /></div>
      <div style={{ position: "absolute", right: 70, top: 470, fontFamily: HEAD, fontWeight: 800, fontSize: 46, color: "#fff", textAlign: "center", lineHeight: 1.1 }}>আমি:<br />👁️👄👁️</div>
    </Night>
  </AbsoluteFill>
);

// 2) crush: say it directly ❌ / anonymous message ✅
const Row: React.FC<{ ok: boolean; text: string; mood: "wow" | "love"; color: string }> = ({ ok, text, mood, color }) => (
  <div style={{ flex: 1, display: "flex", alignItems: "center", gap: 40, padding: "0 60px", background: ok ? "#eafff6" : "#fff0f1", borderBottom: ok ? "none" : `8px solid ${C.ink}` }}>
    <div style={{ fontSize: 120, width: 140, textAlign: "center" }}>{ok ? "✅" : "❌"}</div>
    <div style={{ flex: 1, fontFamily: HEAD, fontWeight: 800, fontSize: 60, lineHeight: 1.2, color: C.ink }}>{text}</div>
    <Blob size={210} mood={mood} color={color} />
  </div>
);
export const KeTumiMeme2: React.FC = () => (
  <AbsoluteFill style={{ display: "flex", flexDirection: "column", background: "#fff" }}>
    <Top>ক্রাশকে মনের কথা বলার ২টা উপায়:</Top>
    <Row ok={false} text="সামনে গিয়ে সরাসরি বলা 😰" mood="wow" color="#ffb3bd" />
    <div style={{ position: "relative", flex: 1, display: "flex" }}>
      <Row ok text="KeTumi লিংকে বেনামী মেসেজ পাঠিয়ে চুপচাপ বসে থাকা 😌" mood="love" color={C.lime} />
      <div style={{ position: "absolute", right: 34, bottom: 24, display: "flex", alignItems: "center", gap: 12 }}>
        <div style={{ background: C.yel, color: C.ink, border: `4px solid ${C.ink}`, borderRadius: 14, padding: "0 14px 4px", fontFamily: HEAD, fontWeight: 800, fontSize: 30 }}>কে তুমি?</div>
        <div style={{ color: C.ink, fontFamily: BODY, fontWeight: 700, fontSize: 28 }}>ketumi.chat</div>
      </div>
    </div>
  </AbsoluteFill>
);

// 3) 5 minutes after putting the link on story
export const KeTumiMeme3: React.FC = () => (
  <AbsoluteFill style={{ display: "flex", flexDirection: "column" }}>
    <Top>স্টোরিতে KeTumi লিংক দেওয়ার ৫ মিনিট পর 👀</Top>
    <Night>
      <div style={{ position: "absolute", left: 50, top: 40, width: 620, display: "flex", flexDirection: "column", gap: 16 }}>
        {["এখনই", "১ মিনিট আগে", "২ মিনিট আগে", "২ মিনিট আগে", "৩ মিনিট আগে", "৪ মিনিট আগে"].map((t, i) => (
          <div key={i} style={{ display: "flex", alignItems: "center", gap: 18, background: "rgba(255,255,255,.95)", border: `5px solid ${C.ink}`, borderRadius: 26, padding: "14px 22px", boxShadow: `6px 6px 0 ${C.ink}`, opacity: 1 - i * 0.08 }}>
            <div style={{ background: C.yel, border: `4px solid ${C.ink}`, borderRadius: 14, width: 54, height: 54, display: "flex", alignItems: "center", justifyContent: "center", fontSize: 30 }}>🔔</div>
            <div style={{ flex: 1, fontFamily: HEAD, fontWeight: 800, fontSize: 34, color: C.ink }}>নতুন বেনামী মেসেজ 💌</div>
            <div style={{ fontFamily: BODY, fontWeight: 700, fontSize: 22, color: "#666" }}>{t}</div>
          </div>
        ))}
      </div>
      <div style={{ position: "absolute", right: 40, top: 130 }}><Blob size={290} mood="love" /></div>
      <div style={{ position: "absolute", right: 46, top: 480, width: 330, textAlign: "center", fontFamily: HEAD, fontWeight: 800, fontSize: 44, color: C.yel, lineHeight: 1.15 }}>আমি:<br /><span style={{ color: "#fff" }}>এত মানুষ আমাকে নিয়ে ভাবে?! 🥹</span></div>
    </Night>
  </AbsoluteFill>
);
