# usdoc — house style for the English documentary channel

Reference channels: Johnny Harris (maps, paper, documents on a desk, a narrator who is curious), LEMMiNO (cold, precise
typography, long dark holds, restraint), Wendover (clean explainer maps, numbers as graphics), Real Stories (archive first,
let the footage breathe), Vox (document highlights, annotated photos), Nick Crowley (true-crime pacing: dread, timestamps,
withheld reveals). What they share, and what this engine does:

## Story
- **Cold open, no greeting.** Start inside a moment (a date, a room, a photo), raise one question, cut to the title by
  ~90 s. Never "In this video…", never "Hey guys", never a summary of what is coming.
- **Acts with turns.** 4–5 chapters; every chapter ends on a turn (a new name, a mistake, a door that opens) that pulls
  into the next card.
- **Withhold.** Show the photo before explaining it. State the number, then why it matters. Let a line land, then hold
  1–2 s of picture and sound with no narration.
- **Plain spoken English.** Short sentences. Concrete nouns. No adjectives doing the work of facts ("shocking",
  "incredible"). Numbers the way people say them. Attribute anything disputed ("according to…", "officials later said").
- Every fact has a source in `sources.md`. No invented quotes. Archive voices (real speeches) beat narration.

## Picture
- **Archive first.** Real photos, real footage, real documents. Generic footage (helicopters, night raids) is labelled
  `REPRESENTATIVE FOOTAGE` in the corner; nothing is passed off as the event itself.
- **Every still moves.** Slow Ken Burns (scale 1.04→1.12 over the shot), never a static still. Big photos get a 2.5D
  parallax push or a reframe to a detail (a face, a hand, a word).
- **Documents** sit on a dark desk with a soft shadow; the camera drifts in and a highlighter sweeps the exact line the
  narrator reads.
- **Maps**: dark land, thin borders, one accent colour, labels in small caps; lines draw themselves; the camera flies
  between places. No 3D globe spinning for its own sake.
- **Cut rhythm**: a new picture every 4–7 s in narration, longer holds (8–12 s) for emotional beats; hard cuts on
  sentence starts, short dissolves only between scenes, a dip to black before chapter cards.
- **Texture**: subtle film grain, gentle vignette, slight warm/teal grade on archive. No glow, no lens-flare, no
  "AI" gradients, no emoji, no stock icons.

## Type
- Titles: Source Serif 4 (serif, regular/semibold), sentence case or small caps, generous spacing, white on black.
- Labels, lower thirds, map names: Inter, small, tracked caps; date/time stamps in IBM Plex Mono.
- One accent colour: archival amber `#E8B04B`. Red only for the target/danger (`#D9463B`). Everything else white/grey.
- Lower thirds: name in Inter 600, role below in grey, thin amber rule; on for ~4 s.

## Sound
- One narrator voice for the whole film, steady pace (~145 wpm), mastered to −14 LUFS.
- Music is a bed, not a song: low drones and pulses, ducked under narration (~−20 dB), swells only in pauses and on
  chapter cards. Silence is a tool: drop the music before a reveal.
- Sound design under graphics: soft whooshes on map moves, paper on documents, a low hit on chapter cards, radio
  static under radio calls, room tone under photos. Never cartoon SFX.

## End
- Close on the image the film opened with, one reflective line, the source note, and the channel card. No begging for
  subscriptions in the narration.

## Premium production checklist (owner, 2026-12-13) — apply to EVERY film, not only usdoc
The owner's brief: a Netflix/BBC-grade finish comes from story + grade + sound + motion together, never from piling on effects.
- **Story:** powerful hook → title reveal → subject intro → background → evidence/data → emotional build → climax → ending → credits.
  Visual storytelling, montage for time passing, dynamic pacing (fast in action, long holds on emotion), dramatic silence before reveals.
- **Cutting:** cut on sentence starts; J-cuts/L-cuts (sound of the next scene starts before its picture, or the last sound trails over the
  new picture); match cuts between similar shapes; slow motion / speed ramps only on real footage that earns it; seamless dissolves only between scenes.
- **Colour:** correct first (exposure, contrast, highlight/shadow recovery), then one consistent grade per era; match scene-to-scene;
  fine film grain, gentle vignette; letterbox bars only on reconstructions / cinematic beats.
- **Motion graphics:** cinematic title animation, clean lower thirds, kinetic typography for key lines, animated maps / timelines /
  stats, 2.5D photo parallax, slow camera moves on every still, document animation with highlighter, archive-film gate weave on old film.
- **Sound:** one steady narrator; music as an emotional score, ducked under speech; ambience and room tone under every scene;
  foley (paper, tape, radio static) under graphics; soft whoosh on moves, low impact + riser into chapter cards and reveals;
  noise-clean archive audio; final mix mastered to −14 LUFS, TP −1.
- **Finish:** consistent frame rate, consistent typography and branding, subtitle-ready, QC every chapter with stills before render;
  4K (3840×2160) master when the sources allow.
- **Restraint (most important):** no glitch, no shake, no stacked transitions, no flashy zooms. Natural colour, strong story,
  premium type, emotional music and smooth motion are what make it look expensive.
