# Long video workflow — for every post

From 24 Nov 2026 every video is a long 16:9 video made from still images with a Hindi voice. These steps fit any topic and any clip.

## 1. Idea and script
- Suggest ideas in batches of 10–20 (YouTube-checked, not in `SUGGESTED_IDEAS.md`). Anand picks.
- Research first. Every fact has a source in the post README; unsure facts are hedged or cut. Bust popular myths instead of repeating them.
- Hindi script, 12–30 minutes, about 2.7 words per second (measured on ElevenLabs). Strong hook, a person's story, questions that pull forward, ending that
  returns to the first picture. Hindi sentences, English only for words people say in English.
- Save the full script and cut it into voice parts under 3,500 characters, breaking between chapters.

## 2. Voice
- Anand makes the MP3s. Save each as `clip-N/voice.mp3` with its text as `clip-N/script.txt`.
- `python3 tools/build/align.py posts/<slug>/clip-1` writes `timings.txt` (phrase times from the pauses; it does not listen to words).

## 3. Shot plan (one part of about 25–45 s at a time, when he asks)
- Claude is the director. **Every shot is its own full image and tells its own few words. Each stays under 2 seconds.** The number is
  not fixed; cut at the voice pauses. No crops or reuse of one image.
- Mute test: without sound the picture must still tell its words. Vary distance and angle; let each shot raise the next question.
- Show a table: shot number, start second, words, picture. Save `clip-N/shots-<from>-<to>s.md`. Wait for his OK.
- **Whole clip at once** (Anand, 25 Nov 2026): when he asks for a clip, write every scene and then every prompt to its end, no OK per part.
  Check that the words match `script.txt`, every measured pause has a cut and no shot reaches 2 seconds. In chat give a short summary and the links.

## 4. Prompts
- All style rules are in `playbook/DESIGN.md`. He attaches it to every prompt, so **never repeat style in a prompt**.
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
- Period objects need a check (carriages, lamps, clothes). Words that mislead image models are in `long-form-images.md`.
- In chat he wants: shot number, time, title, prompt. Nothing else. "Next" means the next new prompt.

## 5. Images
- He generates them himself, or asks Claude to run ChatGPT in his Chrome: his ChatGPT tabs, a few at a time. No downloading unless he asks.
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
