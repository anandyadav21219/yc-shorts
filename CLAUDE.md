# Why Bhai — long-form Hindi YouTube channel

Faceless Hindi YouTube channel. **Only long 16:9 videos, made from still 3D images with a Hindi voice.**
No Shorts, no Reels, no vertical video, no AI video clips (Anand's call, 2026-11-24; confirmed 2026-12-01).
The folder is still called `yc-shorts` from the Shorts days — the name means nothing now. Niche (unchanged): "पहले कैसे चलता था?", how life worked before modern things.
Anand writes nothing by hand: Claude is the **director** (ideas, research, script, shot plans, image prompts, file naming). Anand makes
the ElevenLabs voice, makes or approves the images, and edits in the Edits app. Accuracy comes first.

## How every video is made
Read **`playbook/long-form-workflow.md`** before any work; it covers every step for every post. In short:
1. Every shot is its own full image that tells its own few words, under 2 seconds, cut at the voice pauses. No crops or reuse.
2. Plan table first → his OK → prompts in numbered files (a whole clip when he asks for one: scenes, then prompts, no OK per part). Style is never in the prompt: **`playbook/DESIGN.md`** is attached to each one.
3. In chat: short, simple English. For prompts give shot number, time, title and the prompt only.
4. Images in his ChatGPT tabs only when he asks (`playbook/long-form-workflow.md`); never download, publish or commit unasked.
5. Don't assume which post, clip or step he wants. Use his words; if he says "next" or "continue", read that post's `README.md`
   (*Status*) and carry on from there. Update *Status* at the end of each job.

## Read when needed
- `playbook/README.md` — map of the playbook
- `playbook/long-form-workflow.md` — every step of every long video (read this first)
- `playbook/long-form-images.md` — what worked and failed in prompts, words that mislead image models
- `playbook/DESIGN.md` · `DESIGN-ILLUSTRATION.md` · `DESIGN-VECTOR-EDITORIAL.md` — the style file attached to each prompt; the post's README says which one it uses
- `playbook/RULES-ANY-CHANNEL.md` — scene, prompt and image rules with no topic, to reuse on another channel
- `SUGGESTED_IDEAS.md` — do-not-repeat list; log every new idea there
- `PUBLISHED.md` — what's live, stats, lessons
- `tools/build/align.py` — phrase times from a voice clip
- `posts/<slug>/README.md` — that post's facts, sources, cast, places and status. Once a post is live, only `<slug>.mp4`,
  `thumbnail.png` and `upload.md` are kept (Anand's call, 2026-11-21)

## Keep it reusable
- Anything that helps beyond one post goes into the matching `playbook/` file. One post's facts stay in its README.
- Tool facts carry a "checked" date. Re-check only when something looks off.
