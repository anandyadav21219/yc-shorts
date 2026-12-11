# Long video workflow — for every post

Long 16:9 videos made from still images with a Hindi voice. These steps fit any topic and any clip.
For a 9:16 short, read [short-form-workflow.md](short-form-workflow.md) instead — the channel makes both.

## 1. Idea and script
- Suggest ideas in batches of 10–20 (YouTube-checked, not in `SUGGESTED_IDEAS.md`). Anand picks.
  **Start from what already worked:** read `PUBLISHED.md` first and lean the batch toward the topics and title
  shapes that held viewers, before adding new directions.
- Research first. Every fact has a source in the post README; unsure facts are hedged or cut. Bust popular myths instead of repeating them.
- Hindi script, 12–30 minutes. **Pace depends on the ElevenLabs voice** — measure it, don't assume:
  about 2.7 words/second on the earlier voice, but only **2.05 words/second** on "Morgan — Deep, Powerful and
  Confident" (checked 3 Dec 2026 on a 627-word script that came out 306 s instead of the expected 232 s). Strong hook, a person's story, questions that pull forward, ending that
  returns to the first picture. Hindi sentences, English only for words people say in English.
- Save the full script and cut it into voice parts under 3,500 characters, breaking between chapters.

### Chapters and the slow-parts pass (added 11 Dec 2026)
- **Fact sheet before script.** The whole story researched into the README with sources first; the script is
  written only from that sheet, so nothing is made up while writing.
- **Chapters of about 5–7 minutes.** A 12–30 minute video has 2–5 of them. **Each chapter opens on a question
  and answers it only at the end of that chapter** ("ये शहर यहीं क्यों बसाया गया?"). The answer then hands over to
  the next chapter's question, so there is always one thing still open.
- **Write the chapter questions down first**, as a short outline in the README (time, chapter, question), and
  get the order right before writing full sentences.
- **Slow-parts pass, before Anand records.** When the script is done, Claude reads it once as a viewer and marks
  every slow part: a run of dates or numbers, a long quote, a point already made, background nobody asked for.
  Each one is either **cut**, or **shown instead of said** — a run of dates becomes one map or timeline shot, a
  list becomes one held shot. Put the list of what was cut or turned into a picture in the README.
- **Read it aloud test.** A sentence that sounds flat or bookish when spoken gets rewritten in spoken Hindi.

### Hook, retention and CTA (Anand, 3 Dec 2026)
- **Cold open, not an intro.** Open inside one moment of the old world — a person, a year, something
  happening right now — and leave one question hanging. Never open with "आज हम जानेंगे".
  **Pick the most surprising moment of the whole story for it, not its beginning.** The hook lands inside the
  first 10 seconds; the story can go back to the start afterwards.
- Say the modern contrast straight after the hook (today it takes ten minutes), then ask the real question.
- **Promise a list** ("उसके पास तीन सुराग थे") and pay the last one off with the cold-open image, so the
  opening scene and the middle of the video are the same scene.
- One **retention line** before the heaviest section: a short standalone sentence that names what is coming
  without explaining it ("अब वो हिस्सा, जो सबसे ज़्यादा भारी पड़ता था").
- End by returning to the first picture, then ask a **comment question** the viewer's own family can answer.
  Put any sign-off before the final spoken line asking viewers to **subscribe to Why Bhai** for more stories
  about "पहले कैसे चलता था".
- Budget: hook plus CTA costs about 110–120 Hindi words, roughly 45 seconds. Add that to the story length
  when he asks for a video of a given length.

## 2. Voice
- Anand makes the MP3s. Save each as `clip-N/voice.mp3` with its text as `clip-N/script.txt`.
- `align.py` was deleted. Measure the pauses straight from the MP3 instead (checked 3 Dec 2026):
  `ffmpeg -hide_banner -i voice.mp3 -af "silencedetect=noise=-35dB:d=0.25" -f null -` , then place the script's
  phrases across the speech segments by character weight and write `clip-1/timings.txt`.
- Shot length follows the voice: cut on every pause, then split any phrase longer than about 4 s into two or
  three shots. On a slow deep voice that gives roughly 2.5 s per shot, not under 2 s.

## 3. Shot plan (one part of about 25–45 s at a time, when he asks)
- Claude is the director. **Every shot is its own full image and tells its own few words. Each stays under 2 seconds.** The number is
  not fixed; cut at the voice pauses. No crops or reuse of one image.
- Mute test: without sound the picture must still tell its words. Vary distance and angle; let each shot raise the next question.
- **Slow parts the script kept as pictures** (see the slow-parts pass) get their shot here: a run of dates is
  one map or timeline shot, a list is one held shot, held as long as that stretch of voice. Say why in the table.
- **Each chapter's opening question gets a strong new picture**, not a continuation of the last shot, so the
  viewer feels the new chapter start.
- Show a table: shot number, start second, words, picture. Save `clip-N/shots-<from>-<to>s.md`. Wait for his OK.
- **Whole clip at once** (Anand, 25 Nov 2026): when he asks for a clip, write every scene and then every prompt to its end, no OK per part.
  Check that the words match `script.txt`, every measured pause has a cut and no shot reaches 2 seconds. In chat give a short summary and the links.

## 4. Prompts
- **Self-contained prompts (Anand, 1 Dec 2026): he does not want to attach anything.** Write the style rules
  *inside* every prompt — a STYLE block and a PALETTE block before SCENE, copied from the post's design file and
  identical in every shot of that post, so the pictures still cut together. The design files stay the source of
  truth for what those blocks say; they are just no longer attached.
  (Older posts followed the opposite rule: style lived only in the attached `DESIGN.md`.)
- One file per shot, `clip-N/shots/NN-name.md`, with this block:
```text
Follow every rule in the attached design file. Create one clean 3D animated movie image, not a photo, 16:9 landscape.

SCENE: [place, year, time of day. What happens, in one or two sentences.]

[MAIN THING], [where], the main thing: [how big in % of the picture, look, pose, what it does, complete or cropped on purpose.]

[SECOND / THIRD THING], [where, near or far]: [look.]

BEHIND: [one plain background].

SPACING: [camera]. [Where the empty space is.]

Nothing important overlaps or is cut off. The lowest fifth of the picture is plain and empty. Correct hands with five fingers. No text or numbers, nothing else in the scene.
```
- Repeat each person's full description every time (age, hair, face, clothes). `DESIGN.md` keeps the style, not faces, so attach that person's best image
  when the face matters and say "use the face and clothes only".
- Modern or impossible things in an old scene: "with one exception: …" in the first line.
- A person cut by the edge: SPACING names their own clothes (or the desk, rail or blanket in front) for the lowest fifth, never floor, ground or grass.
- For another channel or script: [RULES-ANY-CHANNEL.md](RULES-ANY-CHANNEL.md).
- Period objects need a check (carriages, lamps, clothes).
- In chat he wants: shot number, time, title, prompt. Nothing else. "Next" means the next new prompt.

## 5. Images
- He generates them himself, or asks Claude to run ChatGPT in his Chrome: his ChatGPT tabs, a few at a time. No downloading unless he asks.
- **Or by Codex, for a whole clip at once (Anand, 3 Dec 2026).** Write `clip-N/CODEX-PROMPT.md`: one prompt that
  makes Codex walk `shots/001`…`NNN` in order, send each fenced ```text block word for word, ask for 16:9 at the
  largest size, skip any PNG that already exists so the run is resumable, save to `clip-N/final-images/NNN-name.png`
  (same base name as the shot file — the cut depends on it), log refusals to `final-images/FAILED.md` and change no
  other file. Copy the last post's file and change the folder, the shot count and the badge list.
- After he downloads: look at every picture, then rename in `~/Downloads` to `NN_SS.Ss_name.png` (shot, start second, name). Keep a list of old names. Delete
  nothing. Say first that renaming breaks links in CapCut projects that already use the files.
- Report weak images (photo look, plastic cloth, cut-off things, changed faces). Copy finals to `clip-N/final-images/`.
- ChatGPT images are 1672 px wide: upscale before export.

## 6. Edit
- He edits in the **Edits** app. Add images and voice to a project only when he asks; never change his existing projects, back up the library first.
- Motion and transitions: set aside until he asks (25 Nov 2026).

## Chat style
Short answers, simple English, exact Hindi lines. Say what is tested and what is not. Nothing is committed unless he asks.

## Post folder
```
posts/<slug>/README.md   facts and sources, cast and places, status and next step
  script-voice.txt, voice-part-N.txt
  clip-N/  script.txt, voice.mp3, timings.txt, shots-*.md, shots/NN-*.md, final-images/
```
Anything learned that helps every post goes into the playbook; anything about one story stays in its README.
