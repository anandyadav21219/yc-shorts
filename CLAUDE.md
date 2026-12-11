# Why Bhai — Hindi YouTube channel: long videos and shorts

Faceless Hindi YouTube channel. **Two formats, both made from still images with a Hindi voice:**
- **Long 16:9 videos**, 12–30 minutes (Anand's call, 2026-11-24).
- **Standalone 9:16 shorts** (from 2026-12-01). A short needs no long video behind it. **No fixed length** (Anand, 6 Dec 2026): the story decides it. Anything under 60 s posts as a Short.

No Reels; shorts can animate generated still PNGs into image-based MP4 clips matched to shot durations. Niche (unchanged): "पहले कैसे चलता था?", how life worked before modern things.
The folder is called `yc-shorts` from the old Shorts days; the name means nothing either way.
Anand writes nothing by hand: Claude is the **director** (ideas, research, script, shot plans, image prompts, file naming). Anand makes
the ElevenLabs voice, makes or approves the images, and edits in the Edits app. Accuracy comes first.

## How every video is made
Every Hindi voiceover script, for Shorts and long videos, ends with a spoken line asking viewers to subscribe to Why Bhai. Count that line toward the runtime.

Read the workflow file for the format before any work — **`playbook/long-form-workflow.md`** for a long video,
**`playbook/short-form-workflow.md`** for a 9:16 short. If you don't know which he means, ask. In short:
1. Every shot is its own full image that tells its own few words, under 2 seconds, cut at the voice pauses. No crops or reuse.
2. Plan table first → his OK → prompts in numbered files (a whole clip or a whole short when he asks for one: scenes, then prompts, no OK per part). Style goes **inside** each prompt as a STYLE + PALETTE block (Anand, 1 Dec 2026 — he attaches nothing); the design files still say what those blocks contain. **Every short uses the editorial vector look — don't ask** (Anand, 2 Dec 2026).
3. In chat: short, simple English. For prompts give shot number, time, title and the prompt only.
4. Images in his ChatGPT tabs only when he asks, or by Codex from a `CODEX-PROMPT.md` for a short; never download, publish or commit unasked.
5. Don't assume which post, clip or step he wants. Use his words; if he says "next" or "continue", read that post's `README.md`
   (*Status*) and carry on from there. Update *Status* at the end of each job.

## Read when needed
- `playbook/README.md` — map of the playbook
- `playbook/long-form-workflow.md` — every step of every long 16:9 video
- `playbook/short-form-workflow.md` — every step of every 9:16 short
- `playbook/short-process.html` — the same ten steps as a zoomable picture, the page Anand actually reads.
  **It, `short-form-workflow.md` and `CAPTIONS-SHORTS.md` are kept in step: change one, change all three.**
- `playbook/CAPTIONS-SHORTS.md` — caption design for shorts: pill, type, colours, safe zones
- `playbook/DESIGN.md` · `DESIGN-ILLUSTRATION.md` · `DESIGN-VECTOR-EDITORIAL.md` — the style file attached to each prompt; the post's README says which one it uses
- `playbook/RULES-ANY-CHANNEL.md` — scene, prompt and image rules with no topic, to reuse on another channel
- `SUGGESTED_IDEAS.md` — do-not-repeat list; log every new idea there
- `PUBLISHED.md` — what's live, stats, lessons
- `tools/build/make_short.py` — merges per-shot `.mp4` clips + remaining PNGs with `voice.mp3` (and optional low-volume background audio) on the measured times
- `posts/<slug>/README.md` — that post's facts, sources, cast, places and status, while it is being made.
- **After a short goes live, only two files are kept: the mp4 and `upload.md`** (Anand's call, 2026-12-06).
  Everything else in the folder is deleted, the README included. Move the sources into `upload.md` first.
  A long video also keeps its `thumbnail.png`. Nothing is deleted before it is live.

## Keep it reusable
- Anything that helps beyond one post goes into the matching `playbook/` file. One post's facts stay in its README.
- Tool facts carry a "checked" date. Re-check only when something looks off.
