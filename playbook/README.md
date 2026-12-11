# Playbook — long 16:9 videos and 9:16 shorts

Reusable know-how collected while making posts, so each new video starts here instead of re-researching.
The channel makes long 16:9 videos from still images with a Hindi voice, and from 1 Dec 2026
standalone 9:16 shorts as well. The Shorts-era
files (NICHE.md, image-shorts.md, story-formula.md, post-template.md, thumbnail.md, threejs-video.md) and the
`thumbnail-prompt` skill were removed on 1 Dec 2026; anything still worth keeping from them lives in the files
below. A video still needs a thumbnail — write its prompt the same way as the shots, 16:9, using the post's
design file.

| File | Read it when |
|------|--------------|
| [long-form-workflow.md](long-form-workflow.md) | **Start here for every video:** idea, script, voice, shot plan, prompts, images, naming, edit, chat style |
| [short-form-workflow.md](short-form-workflow.md) | **Start here for every 9:16 short:** script, measured cuts, Codex image run, image-to-video MP4 clips, `make_short.py` merge + low-volume bg audio, captions, upload |
| [short-process.html](short-process.html) | **The ten steps as a zoomable picture** — open in a browser. Kept in step with the two files above it (10 Dec 2026) |
| [CAPTIONS-SHORTS.md](CAPTIONS-SHORTS.md) | **Caption design for every 9:16 short** — pill, type, colours, motion, safe zones (6 Dec 2026) |
| [DESIGN.md](DESIGN.md) | The default style file attached to every image prompt |
| [DESIGN-ILLUSTRATION.md](DESIGN-ILLUSTRATION.md) | The illustration style, when a post picks it |
| [DESIGN-VECTOR-EDITORIAL.md](DESIGN-VECTOR-EDITORIAL.md) | The editorial vector style — **every short uses this**, and long videos that pick it |
| [RULES-ANY-CHANNEL.md](RULES-ANY-CHANNEL.md) | Scene, prompt and image rules without any topic, to copy into another channel or use for another script (25 Nov 2026) |

## New video, start to finish
Full detail is in [long-form-workflow.md](long-form-workflow.md). The shape of it:
1. **Pick the idea.** Exclude everything in [../SUGGESTED_IDEAS.md](../SUGGESTED_IDEAS.md), then add the new one there.
2. **Research the facts** with the method below and write the fact sheet, with its simplifications and source
   links, into `posts/<slug>/README.md`.
3. **Write the Hindi script** (`script-voice.txt`), cut into voice parts under 3,500 characters each.
4. **Anand makes the ElevenLabs voice** → `clip-N/voice.mp3`, then
   `python3 tools/build/align.py posts/<slug>/clip-N` for the phrase times.
5. **Shot plan table first**, his OK, then one numbered prompt file per shot in `clip-N/shots/`. The style file
   is attached to each prompt, never written into it.
6. **Images** in his ChatGPT tabs, only when he asks. Save them named by shot number, clip time and title.
7. **Edit** in the Edits app, cut at the voice pauses, then the thumbnail and `upload.md`
   (title, description, chapters at the real voice times, tags).
8. **Upload:** Anand does it. Then move the idea to *Published* in SUGGESTED_IDEAS.md and add a row to
   [../PUBLISHED.md](../PUBLISHED.md). Once it is live, keep only `<slug>.mp4`, `thumbnail.png` and `upload.md`.

## Researching a mechanism or a history (cheap and reliable)
- **Go to the primary source where one exists** — a letter, a translation, a patent, a museum or library page.
  Say in the README which claims rest only on a search summary or a Wikipedia article.
- **Note where sources disagree**, and let the script hedge instead of picking a side silently.
- **Write down what you simplify.** The video can't show everything. List what it leaves out, so the
  simplification is a choice and not a mistake.
- **Fact-check the twist hardest.** It becomes the title and the line people quote.
- **Write it down once.** Facts and sources at the top of the post README; anything that applies beyond one
  post goes into this playbook instead.
- **Standard web search is enough.** Use extended search only when standard results are thin.
- **For natural processes** (rain, rust, tides), use a science agency or textbook source (USGS, NOAA, NASA, IMD).
