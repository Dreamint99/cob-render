// KeTumi.chat ad #2 (1080x1920, 15 s): "তোমার বন্ধুরা তোমাকে নিয়ে গোপনে কী ভাবে? লিংক বানাও, স্টোরিতে দাও"
// Shares the sticker/night-sky kit from KeTumiReel. No voice, music + sfx only (all local files).
import React from "react";
import { AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { C, clamp, T, HEAD, BODY, useSp, Sky, Sticker, Blob, Phone } from "./KeTumiReel";

export const FRIENDS_LEN = 450;
const outline = (px: number) => ({ WebkitTextStroke: `${px}px ${C.ink}`, paintOrder: "stroke fill" as const });

// small "?" / eye thought bubble that floats up
const Thought: React.FC<{ at: number; x: number; y: number; txt: string; bg: string; rot: number }> = ({ at, x, y, txt, bg, rot }) => {
  const f = useCurrentFrame();
  const s = useSp(at, 9, 190);
  if (f < at) return null;
  return (
    <div style={{ position: "absolute", left: x, top: y - (f - at) * 0.6, transform: `scale(${s}) rotate(${rot + Math.sin((f + at) / 10) * 4}deg)` }}>
      <Sticker bg={bg} r={60} sh={10} style={{ padding: "14px 36px 20px", fontFamily: HEAD, fontWeight: 800, fontSize: 86 }}>{txt}</Sticker>
    </div>
  );
};

const S1Hook: React.FC = () => {
  const a = useSp(2, 10, 150), b = useSp(14, 10, 150), c = useSp(28, 8, 170);
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", top: 330, width: "100%", textAlign: "center" }}>
        <div style={{ fontFamily: HEAD, fontWeight: 800, fontSize: 132, color: "#fff", lineHeight: 1.1, textShadow: `9px 9px 0 ${C.ink}`, ...outline(13), transform: `translateX(${(1 - a) * -1200}px)` }}>তোমার বন্ধুরা</div>
        <div style={{ fontFamily: HEAD, fontWeight: 800, fontSize: 132, color: "#fff", lineHeight: 1.1, textShadow: `9px 9px 0 ${C.ink}`, ...outline(13), transform: `translateX(${(1 - b) * 1200}px)` }}>তোমাকে নিয়ে</div>
        <div style={{ display: "inline-block", marginTop: 34, transform: `scale(${c}) rotate(${-3 + Math.sin(f / 9) * 1.5}deg)` }}>
          <Sticker bg={C.yel} r={60} sh={16} style={{ padding: "18px 60px 30px", fontFamily: HEAD, fontWeight: 800, fontSize: 124, lineHeight: 1, whiteSpace: "nowrap" }}>গোপনে কী ভাবে?</Sticker>
        </div>
      </div>
      <Thought at={36} x={90} y={1250} txt="👀" bg={C.cream} rot={-8} />
      <Thought at={44} x={760} y={1200} txt="???" bg={C.mint} rot={8} />
      <Thought at={52} x={430} y={1130} txt="🤫" bg="#c58bff" rot={-4} />
      <div style={{ position: "absolute", left: 120, top: 1430, transform: `translateY(${(1 - useSp(20)) * 600}px)` }}><Blob size={230} mood="wow" /></div>
      <div style={{ position: "absolute", left: 420, top: 1480, transform: `translateY(${(1 - useSp(26)) * 600}px)` }}><Blob size={210} color="#ff9a6b" mood="happy" t={12} /></div>
      <div style={{ position: "absolute", right: 110, top: 1440, transform: `translateY(${(1 - useSp(32)) * 600}px)` }}><Blob size={220} color="#c58bff" mood="wow" t={30} /></div>
    </AbsoluteFill>
  );
};

const Step: React.FC<{ n: string; text: string; bg: string }> = ({ n, text, bg }) => {
  const s = useSp(0, 10, 170);
  return (
    <div style={{ position: "absolute", top: 90, width: "100%", display: "flex", justifyContent: "center", alignItems: "center", gap: 26, transform: `scale(${s})` }}>
      <Sticker bg={C.cream} r={999} sh={10} style={{ width: 130, height: 130, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: HEAD, fontWeight: 800, fontSize: 92, paddingTop: 6 }}>{n}</Sticker>
      <Sticker bg={bg} r={50} sh={14} style={{ padding: "12px 54px 22px", fontFamily: HEAD, fontWeight: 800, fontSize: 108, whiteSpace: "nowrap" }}>{text}</Sticker>
    </div>
  );
};

// step 1: make your link
const S2Link: React.FC = () => {
  const f = useCurrentFrame();
  const up = useSp(4, 14, 110), chip = useSp(52, 9, 180);
  const fx = 300, fy = 760, fin = T(f, 18, 34), tap = T(f, 38, 52);
  return (
    <AbsoluteFill>
      <Step n="১" text="লিংক বানাও" bg={C.mint} />
      <Phone src="ketumi/_shots/box.jpg" w={560} style={{ left: 242, top: 330 + (1 - up) * 1400, transform: `rotate(${-2 + (1 - up) * 8}deg)` }}>
        {f > 38 && <div style={{ position: "absolute", left: fx - 130 * tap, top: fy - 130 * tap, width: 260 * tap, height: 260 * tap, borderRadius: 999, border: `8px solid #fff`, opacity: 1 - tap }} />}
        <div style={{ position: "absolute", left: fx - 30 + (1 - fin) * 300, top: fy + 10 + (1 - fin) * 400 + (f > 38 && f < 46 ? 14 : 0), opacity: f < 60 ? 1 : 0 }}>
          <svg width={120} height={150} viewBox="0 0 120 150"><path d="M40 20 a14 14 0 0 1 28 0 v50 l30 6 a14 14 0 0 1 12 16 l-8 44 H44 L14 92 a12 12 0 0 1 18 -14 l8 8 Z" fill="#ffd9b8" stroke={C.ink} strokeWidth={7} strokeLinejoin="round" /></svg>
        </div>
      </Phone>
      {f >= 52 && (
        <div style={{ position: "absolute", top: 1500, width: "100%", display: "flex", justifyContent: "center", transform: `scale(${chip}) rotate(2deg)` }}>
          <Sticker bg={C.yel} r={44} sh={14} style={{ padding: "22px 50px 26px", fontFamily: "Montserrat, sans-serif", fontWeight: 800, fontSize: 70, display: "flex", gap: 22, alignItems: "center" }}>
            <span>🔗</span><span>ketumi.chat/তোমার-লিংক</span>
          </Sticker>
        </div>
      )}
    </AbsoluteFill>
  );
};

// step 2: put it on your story
const S3Story: React.FC = () => {
  const f = useCurrentFrame();
  const up = useSp(2, 13, 120), sticker = useSp(22, 9, 170), btn = useSp(40, 10, 170);
  const press = f > 62 && f < 70 ? 0.92 : 1;
  const W = 600, H = W * 16 / 9;
  return (
    <AbsoluteFill>
      <Step n="২" text="স্টোরিতে দাও" bg={C.yel} />
      <div style={{ position: "absolute", left: (1080 - W - 36) / 2, top: 320 + (1 - up) * 1500, width: W + 36, height: H + 36, borderRadius: 64, background: C.ink, padding: 18, transform: `rotate(${2 - (1 - up) * 8}deg)`, boxShadow: "18px 18px 0 rgba(10,6,40,.55)" }}>
        <div style={{ position: "relative", width: W, height: H, borderRadius: 48, overflow: "hidden", background: "linear-gradient(160deg,#ff7a59,#c645b9 55%,#5b3cf0)" }}>
          {/* story progress bar + avatar */}
          <div style={{ position: "absolute", top: 26, left: 24, right: 24, height: 8, borderRadius: 8, background: "rgba(255,255,255,.4)" }}>
            <div style={{ width: `${T(f, 0, 90) * 100}%`, height: 8, borderRadius: 8, background: "#fff" }} />
          </div>
          <div style={{ position: "absolute", top: 54, left: 24, display: "flex", alignItems: "center", gap: 14 }}>
            <div style={{ width: 64, height: 64, borderRadius: 99, background: C.lime, border: "4px solid #fff" }} />
            <div style={{ fontFamily: BODY, fontSize: 34, color: "#fff" }}>তোমার স্টোরি</div>
          </div>
          <div style={{ position: "absolute", top: 260, left: 40, right: 40, transform: `scale(${sticker}) rotate(-3deg)` }}>
            <Sticker bg="#fff" r={40} sh={10} style={{ padding: "34px 30px 40px", textAlign: "center", fontFamily: HEAD, fontWeight: 800, fontSize: 62, lineHeight: 1.2 }}>
              আমাকে এমন কিছু বলো যা সামনে বলতে পারো না 👀
            </Sticker>
          </div>
          <div style={{ position: "absolute", top: 640, width: "100%", display: "flex", justifyContent: "center", transform: `scale(${sticker})` }}>
            <div style={{ background: "#fff", borderRadius: 22, padding: "14px 30px", fontFamily: "Montserrat, sans-serif", fontWeight: 800, fontSize: 38, color: "#3a6cf0", display: "flex", gap: 12 }}>🔗 KETUMI.CHAT</div>
          </div>
          <div style={{ position: "absolute", bottom: 46, width: "100%", display: "flex", justifyContent: "center", transform: `scale(${btn * press})` }}>
            <Sticker bg={C.yel} r={50} sh={8} style={{ padding: "16px 44px 22px", fontFamily: HEAD, fontWeight: 800, fontSize: 52 }}>স্টোরিতে দাও ➜</Sticker>
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// step 3: secret messages roll in
const MSGS = [
  { t: "তোমার হাসিটা সত্যিই সুন্দর 🙈", bg: C.cream },
  { t: "ক্লাসে সবচেয়ে স্মার্ট তুমিই", bg: C.mint },
  { t: "একদিন কফি খাবে? ☕", bg: C.yel },
  { t: "আন্দাজ করো তো আমি কে 😏", bg: "#c58bff" },
];
const S4Msgs: React.FC = () => {
  const f = useCurrentFrame();
  const count = Math.min(12, Math.floor(T(f, 10, 70) * 12));
  return (
    <AbsoluteFill>
      <Step n="৩" text="মেসেজ আসবে" bg="#ff9a6b" />
      <div style={{ position: "absolute", top: 300, width: "100%", display: "flex", justifyContent: "center" }}>
        <div style={{ transform: `scale(${useSp(4, 9, 170)})` }}>
          <Sticker bg={C.red} color="#fff" r={999} sh={10} style={{ padding: "10px 46px 16px", fontFamily: HEAD, fontWeight: 800, fontSize: 66 }}>📩 {String(count).replace(/\d/g, (d) => "০১২৩৪৫৬৭৮৯"[+d])}টা নতুন মেসেজ</Sticker>
        </div>
      </div>
      {MSGS.map((m, i) => {
        const at = 10 + i * 13, s = useSp(at, 11, 170);
        if (f < at) return null;
        return (
          <div key={i} style={{ position: "absolute", top: 520 + i * 250, left: i % 2 ? 150 : 70, right: i % 2 ? 70 : 150, transform: `translateX(${(1 - s) * (i % 2 ? 900 : -900)}px) rotate(${i % 2 ? 1.5 : -1.5}deg)` }}>
            <Sticker bg={m.bg} r={40} sh={12} style={{ padding: "22px 34px 28px", display: "flex", gap: 24, alignItems: "center" }}>
              <div style={{ width: 92, height: 92, flex: "none", borderRadius: 99, background: C.ink, color: "#fff", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: HEAD, fontSize: 60, fontWeight: 800 }}>?</div>
              <div>
                <div style={{ fontFamily: BODY, fontSize: 30, opacity: 0.7 }}>বেনামী · এইমাত্র</div>
                <div style={{ fontFamily: HEAD, fontWeight: 800, fontSize: 56, lineHeight: 1.15 }}>{m.t}</div>
              </div>
            </Sticker>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

const S5Cta: React.FC = () => {
  const f = useCurrentFrame();
  const a = useSp(0, 10, 140), b = useSp(14, 12, 150), c = useSp(26);
  const pulse = 1 + Math.sin(f / 5) * 0.03;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ marginTop: 280, textAlign: "center", transform: `scale(${a}) rotate(-3deg)` }}>
        <Sticker bg={C.yel} r={60} sh={18} style={{ padding: "30px 70px 44px", fontFamily: HEAD, fontWeight: 800, fontSize: 118, lineHeight: 1.1 }}>নিজের লিংক<br />বানাও এখনই</Sticker>
      </div>
      <div style={{ marginTop: 80, transform: `scale(${b * pulse})` }}>
        <Sticker bg={C.cream} r={50} sh={16} style={{ padding: "26px 70px 30px", fontFamily: "Montserrat, sans-serif", fontWeight: 800, fontSize: 118, letterSpacing: -2 }}>ketumi.chat</Sticker>
      </div>
      <div style={{ marginTop: 56, fontFamily: BODY, fontSize: 58, color: "#fff", textShadow: `5px 5px 0 ${C.ink}`, opacity: c }}>
        নাম লাগবে না · লগইন লাগবে না · ফ্রি
      </div>
      <div style={{ position: "absolute", bottom: 200, display: "flex", gap: 60, alignItems: "flex-end" }}>
        <div style={{ transform: `translateY(${(1 - useSp(18)) * 600}px)` }}><Blob size={230} mood="love" /></div>
        <div style={{ transform: `translateY(${(1 - useSp(26)) * 600}px)` }}><Blob size={200} color="#c58bff" mood="happy" t={15} /></div>
        <div style={{ transform: `translateY(${(1 - useSp(34)) * 600}px)` }}><Blob size={210} color="#ff9a6b" mood="love" t={30} /></div>
      </div>
    </AbsoluteFill>
  );
};

const SC = [
  { C: S1Hook, from: 0, len: 90 },
  { C: S2Link, from: 90, len: 85 },
  { C: S3Story, from: 175, len: 90 },
  { C: S4Msgs, from: 265, len: 95 },
  { C: S5Cta, from: 360, len: 90 },
];
const SFX: [number, string, number][] = [
  [2, "whoosh", 0.6], [28, "pop", 0.8], [36, "pop", 0.5], [44, "pop", 0.5], [52, "pop", 0.5],
  [90, "whoosh", 0.6], [128, "click", 0.9], [142, "pop", 0.8],
  [175, "whoosh", 0.6], [197, "pop", 0.7], [237, "click", 0.8],
  [265, "whoosh", 0.5], [275, "msg", 0.6], [288, "msg", 0.6], [301, "msg", 0.6], [314, "msg", 0.6],
  [360, "boom", 0.5], [374, "pop", 0.8],
];

export const KeTumiFriends: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: C.bg2 }}>
      <Sky />
      {SC.map(({ C: Comp, from, len }, i) => (
        <Sequence key={i} from={from} durationInFrames={len}>
          <AbsoluteFill style={{ opacity: interpolate(f - from, [0, 6, len - 6, len], [0, 1, 1, i === SC.length - 1 ? 1 : 0], clamp) }}><Comp /></AbsoluteFill>
        </Sequence>
      ))}
      <Audio src={staticFile("ketumi/music.mp3")} volume={(fr) => interpolate(fr, [0, 10, FRIENDS_LEN - 40, FRIENDS_LEN], [0, 0.55, 0.55, 0], clamp)} />
      {SFX.map(([at, name, v], i) => (
        <Sequence key={"s" + i} from={at} durationInFrames={40}><Audio src={staticFile(`ketumi/${name}.mp3`)} volume={v} /></Sequence>
      ))}
    </AbsoluteFill>
  );
};
