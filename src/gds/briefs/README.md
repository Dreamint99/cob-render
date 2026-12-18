# GDS video briefs (hand-written)

A brief fixes the exact lab entries of a video; the model (Haiku) only narrates what the lab really printed.

    python scripts/gds_specs.py check src/gds/briefs/<id>.json      # run the entries in the lab, nothing written, no AI
    python scripts/gds_specs.py brief src/gds/briefs/<id>.json      # → src/gds/specs/<id>.json (+ <id>-s1… shorts of a clinic)
    python scripts/gds_batch.py brief src/gds/briefs/<id>.json      # spec → voice → cloud render → R2

Common keys: `id`, `kind`, `title`, `goal` (Bangla, what the video shows), `theme` amadeus|galileo|sabre, `signin` true (lab starts
signed out, the steps sign in), `date` (the lab's "today", default 2026-11-05 so TL 20NOV / flight 20DEC are valid).

**walkthrough** — one continuous take per part:

    "parts": [{"task": "Bangla line above the terminal", "setup": ["entries run unseen first"], "receipt": true,
               "steps": [{"cmd": "AN20DECDACDXB", "note": "Bangla hint for the narrator"}]}],
    "receipt": true        // e-ticket receipt scene after the last part (needs an issued ticket)

**clinic** — one "ভুলের ক্লিনিক" scene per mistake:

    "shorts": true,        // also one 9:16 reel per mistake
    "mistakes": [{"head": "Bangla name", "setup": [...], "wrong": "entry the lab rejects", "right": "corrected entry", "why": "Bangla rule",
                  "after": "ER",          // missing-step mistakes: wrong = ER alone, right = the missing entry, after = ER again
                  "silent": true,         // the lab ACCEPTS the wrong entry (shown as "accepted, but wrong")
                  "between": ["XE1"],     // unseen entries between wrong and right (remove the wrong element)
                  "theme": "sabre"}]

**short** — 9:16 reel: `"hook": ["plain ", "coloured"]`, `"block": {a mistake as above, or "steps": [...]}`, optional `cta_head`, `cta_sub`.

Rule: only entries that pass `check` against the current lab. All 16 briefs here passed on 2026-12-15 (lab copy of that day).
