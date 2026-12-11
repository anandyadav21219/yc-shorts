# Short-form workflow — for every 9:16 short

From 1 Dec 2026 the channel makes **standalone 9:16 shorts** as well as long 16:9 videos. A short is not a cut-down
long video and does not need one behind it — `cctv-se-pehle-police` and `cement-se-pehle-imarat` both stand alone.
Same niche ("पहले कैसे चलता था?"), same accuracy rules, much tighter.

> **Picture of this whole process:** [short-process.html](short-process.html) — open it in a browser and zoom
> into any step. Anand reads that page, not this file.
>
> **Keep them in step (Anand, 6 Dec 2026).** This file, [CAPTIONS-SHORTS.md](CAPTIONS-SHORTS.md) and
> `short-process.html` say the same thing in three forms. **Change one and change the others in the same job** —
> a rule that is only in the HTML, or only in the markdown, is a bug.

This file is the short-form twin of [long-form-workflow.md](long-form-workflow.md). Read that one for the
research method and the prompt-writing rules; everything below is what differs for a short.

## 1. Idea and script
- Same do-not-repeat list: [../SUGGESTED_IDEAS.md](../SUGGESTED_IDEAS.md). Log the new idea there.
- **Research is two jobs, not one** (Anand, 6 Dec 2026). Do both before writing a line.

### 1a. The facts
- Facts and sources into `posts/<slug>/README.md`, same as a long video. A short is shorter, not looser.
  Park anything you can't source cleanly in a *not used in the short* section for a long video later.
- Primary sources where they exist. Say in the README which claims rest only on a search summary.
- **Fact-check the surprise hardest.** It becomes the hook, the title, and the line people repeat in the
  comments. If it does not survive checking, the short does not get made.

### 1b. The audience
**We are making this for an Indian audience, in Hindi, on a phone.** A fact that lands in English on a
desktop may land nowhere here. Before writing the hook, go and look:

- **Search the topic on YouTube in Hindi**, the way a viewer would type it, and watch what the first screen
  of Shorts actually does. Not to copy them — to know what that audience has already been shown, which
  openings they have scrolled past a hundred times, and which angle is still unclaimed.
- **Read the hooks, not the videos.** Write down the first line of the strongest ones. What makes the viewer
  stay is almost always the *shape* of the opening — a question whose answer feels impossible, a claim that
  contradicts what you assumed, a number that is wrong-sized. Note which shape is working on this subject
  right now, then build ours from our own story.
- **Break down 3 strong Shorts shot by shot** (added 11 Dec 2026). Pick the three best on this subject or in
  this kind of story, and note for each: the first line, how long each beat runs, how often the picture
  changes, where the turn lands, and how the last line ends. This is about the *rhythm and shape*, not the
  look and not the story — ours still comes from our own material.
- **Check the comments** on the ones that did well. Comments say what the audience actually found surprising,
  which is often not what the video thought was the point. That is free testing.
- **Use the channel's own numbers.** [../PUBLISHED.md](../PUBLISHED.md) records which of our shorts held
  viewers and which did not. The 21 Nov reading still stands: the winners were **everyday things with a
  surprising claim**, whatever the visual style.
- **Write what you found into the README**, in a *Hook research* section: what already exists in Hindi on
  this, which opening shapes are working, what the audience is clearly already tired of, and why our angle
  is not that. A hook written without this step is a guess.

- **Write Hindi the way it is spoken.** Hindi sentences, English only for the words people genuinely say in
  English. A sentence that no one would say out loud is a bad sentence however correct it is.
- **No fixed length** (Anand, 6 Dec 2026). **The story decides it, not a word count.** If a story needs 40 seconds to land, it gets 40. If it is done in 25, it stops at 25. Do not pad a thin story to reach a number, and do not cut a good beat to fit one.
  - **The only hard limit: under 60 seconds**, or YouTube stops treating it as a Short. `matar-wala-alarm` ran the full 60.
  - To estimate before the voice exists, count at **~2.7 words/s** — roughly 80 words to a 30-second short, 160 to a 60-second one. That is a ruler for guessing the runtime, never a target to write toward.
  - Judge a draft by whether every line earns its place. A short that could lose a sentence should lose it, whatever the clock says.
- **Shape the script for the story — there is no template** (Anand, 6 Dec 2026). Read the research, then
  decide what goes where. Do not fit a story to a fixed running order, and do not copy the shape of an
  earlier short.
  - **Find what is actually surprising** in this story. Not the best-known fact — the one that changes how a
    viewer sees the thing.
  - **Build the hook out of that surprise.** The opening line comes from this story's own material. Its job
    is to make the next line feel necessary.
  - **Decide what is held back, and until when.** If the hook gives everything away there is nothing to stay
    for. Pick the moment the answer lands and keep it shut until then.
  - **Keep only the facts that earn a place.** A date, a number or a name goes in when it makes the story
    land harder. A fact that is merely true gets cut.
  - **Land the ending as hard as the hook** (added 11 Dec 2026). The last story line, just before the
    subscribe line, pays something off: the twist, the held-back answer, or a line that flips the opening.
    A short that just runs out loses the replay and the comments.
    - One shape that keeps working: **hook in line one, a few fast beats, the twist in the last line.** Use it
      when the story really has a twist. It is an option, not the template.
  - **Read it like a viewer before the voice.** Mark anything slow — a run of dates, a repeated point, a
    sentence that sounds flat out loud — and cut it or let the picture carry it.
  - **Write the thinking down first.** Before the script, put a short **Why this shape** note in the post
    README: what the surprise is, what the hook is doing, where the answer lands, how it ends, what was left out. The
    reasoning can be reviewed and argued with; a template cannot.
  - **Only two things are fixed:** the script opens on a hook, and it closes on the subscribe line. No
    chapters, no cast, no detours.
- End every script with a spoken line asking viewers to subscribe to Why Bhai. Count it toward the runtime.
  The line in use: “ऐसी और कहानियों के लिए व्हाय भाई चैनल को सब्सक्राइब करो!” — the one fixed sentence in the script.
- Hindi sentences, English only for words people say in English (cement, crack, carbon dioxide).
- Save as `posts/<slug>/short/script.txt`. One file — a short is never cut into voice parts.

## 2. Voice
- Anand makes the MP3 and drops it in. Save it as `posts/<slug>/short/voice.mp3`.

## 3. Measure the voice
The one step with no judgement in it. The numbers come out of the audio, never out of an estimate:
```
ffmpeg -i voice.mp3 -af silencedetect=noise=-40dB:d=0.15 -f null -
```
-40 dB works for ElevenLabs; if it finds nothing, try -45 or -50.

- **`timings.txt` is not a list of numbers.** Write each speech block with **the words it carries**, so the file
  reads as *these words, here* and the shot plan can be built straight off it.
- **Carry the thinking across.** Mark on it, from the *Why this shape* note: which block is the hook, which
  blocks hold the answer back, which one lands it, which is the subscribe line.
- **Separate real beats from breathing gaps.** A pause where the voice deliberately leaves room is a place a
  picture can change meaningfully. A gap under ~0.2 s is just breath, and only ever carries a continuity cut.
- **Mark the list runs.** A stretch where the voice enumerates — step one, step two, step three; three
  reasons; three ingredients — is written in `timings.txt` as **one run** with its items and their start
  times, not as unrelated blocks. A run becomes a single held shot in the plan (see step 4), so it has to be
  spotted here, before any shot is drawn.
- Check the measured length against the script. If the voice came out far from what the draft suggested, say so
  before planning shots.

## 4. Shot plan
Claude is the director. **Every shot is its own full image, tells its own few words, and stays under 2 s.**
No crops, no reuse. The one exception is the **held shot** below, for a list.

- **No fixed number of scenes, and no fixed number of shots** (Anand, 6 Dec 2026). Both fall out of the script.
  Don't decide "seven scenes" and then fill them.
- **One shot per ~1.5 s of voice is a rhythm, not a quota.** Use it to check the pacing once the plan is
  written. If a plan comes out far denser or thinner than that, look again at why.
- **Shots answer to the script, not to the clock.** A shot exists because of a phrase. If the plan cannot name
  the words a shot is serving, the shot is cut. The clock only decides *when* it lands, never *whether* it does.
- **Default: the picture changes in the pause**, before its words, never while a word is being spoken. That
  covers most shots and needs no comment in the plan.
- **Pulling a picture early is a choice, not a setting** (Anand, 6 Dec 2026). On a **reveal, a name, a number
  or the turn**, the picture lands **0.15-0.25 s ahead of the word**, so the eye is already there when it
  arrives. If a person is named at 3.00 s, that picture is on screen at about **2.80 s**.
  - **Claude decides which shots get it**, by reading the script, and the plan says why that one. Pull
    everything early and nothing feels early.
  - **Never on the word, and never after it.** Arriving with the word reads as a glitch; after it, as a mistake.
  - Write the real number, not a round one: `2.80`, not `3.00`.
- **The held shot - the one exception to "every shot is its own image"** (Anand, 6 Dec 2026). **The picture
  does not change.** One image is held for the whole stretch and the items are laid over it one at a time as
  the voice reaches them.
  - **When:** the voice runs a list, or says several things about one idea. Swapping to a near-identical
    picture for each item reads as a stutter; one picture with the items arriving over it reads as one idea.
  - **The 2-second limit does not apply.** A held shot runs as long as the stretch does - four, five, six
    seconds.
  - **It needs a stated reason** in the table. Held because no picture came to mind is not a held shot, it is
    a gap. **One or two per short at most.**
  - **In the table:** one row, carrying its full hold time. `make_short.py` needs no change - one row is one
    shot (still PNG or converted MP4) held for that row's whole duration. What goes over it is written at step 9.
- A phrase that runs over 2 s gets an extra cut at a **word boundary chosen so both halves stay under 2 s**.
  Work out the split time from the word count across that block. A long block may need two extra cuts, so the
  shot count is never the number of phrases - on `cement-se-pehle-imarat`, 15 speech blocks became 22 shots.
- **Group the shots into scenes as the story asks for**, and say for each **what it is doing** - not what is in it.
- **The plan opens on the hook and closes on the subscribe:**
  - The short opens on its **hook** - the strongest, oddest picture in it, never an establishing shot and never a
    title card. It takes as many shots as the hook needs, not a set number.
  - **Keep one thing unanswered** past the hook. Name in the plan which question is still open and which shot
    closes it.
  - **The turn** gets a brand-new picture, not a variation of the shot before it.
  - **The ending line** (the twist or payoff before the subscribe line) gets its own strong picture too —
    never the subscribe card doing double duty.
  - **The last shot is the subscribe card** - its own picture, with the spoken line over it. Mark it in the table.
- Say in the table which shot is the hook, which is the turn and which is the end card.
- Save the table as `short/shots-<from>-<to>s.md` with columns: #, start, on screen, words, picture, prompt
  file. **No caption column** — captions are not known yet. Add a *Director's notes* section: the mute test, the framing rhythm, which shots must share
  framing, which carry a badge, and anything the image model must not add.
- **Whole thing at once:** scenes, then every prompt to the end, no OK per part.
- Check before handing over: words match `script.txt`, the start times only rise, no shot reaches 2 s
  **except a held shot with a stated reason**, **every early arrival is a choice the plan explains**, and the
  last shot ends exactly at the voice length.

## 5. Prompts
- **Style is settled: every short uses the editorial vector look**, `DESIGN-VECTOR-EDITORIAL.md`
  (Anand, 2 Dec 2026). Don't ask which style a short uses. Only long videos still pick one per post.
- **9:16 vertical portrait**, not 16:9. First line of every prompt:
  ```
  Create one flat vector editorial illustration, 9:16 vertical portrait, 4K (2160 x 3840). One single continuous scene.
  ```
- Self-contained: a STYLE block and a PALETTE block before SCENE, **identical, word for word, in every shot
  of that post** so the pictures cut together. Nothing is attached.
- **The palette is chosen for this short, not copied from the last one** (Anand, 6 Dec 2026). There is no
  channel palette. Pick the base from the story's own world and one accent that points at what each line is
  about, then write those colours into the PALETTE block. Put the reasoning in the post README. The method
  is in the *Colour* section of [DESIGN-VECTOR-EDITORIAL.md](DESIGN-VECTOR-EDITORIAL.md).
- One file per shot, `short/shots/NN-name.md`, carrying the heading, the words, start and on-screen time, the
  badge word, a **`Save as:` line with the exact PNG path**, and then the prompt in one ```text block.
- Badges (the only text allowed in an image): top-left, 22% of the width and 5% of the height for 9:16.
  Digits and short English words only — **never Devanagari, image models cannot spell it.** One badge per
  image, five or so per short. Spell out digits in the prompt (`Spell it exactly 1 8 2 4`).
- **Full screen, never divided** (Anand, 6 Dec 2026). The scene runs to all four edges. **No band kept clear,
  no strip for captions, no safe area for YouTube's furniture, nothing set aside for anything.**
  - Drop the old "lowest fifth is plain and empty" sentence from the end of every prompt. Replace it with:
    `The picture fills the whole frame, edge to edge, with no empty band anywhere.`
  - **Compose it to work full screen.** A picture that only reads in its middle is a bad picture. The subject
    sits where the scene wants it, and the corners are part of the shot.
  - Captions are not planned here at all. They are elements laid over a finished picture at step 9.
- No arrowheads or diagram symbols — plain curved bands instead. Arrow shapes make the model add letters.
- Blank every sack, board and sign, or a brand name appears.

## 6. Images
**Anand's step, but it runs itself.** Claude writes `short/CODEX-PROMPT.md`: one block that makes Codex walk
`shots/01`...`NN` in order, send each ```text block word for word, skip any PNG that already exists, and save to
`short/generated-images/NN-name.png`. Write that file with every new short - copy the last one and change the
shot count.

- Anand pastes that one block into Codex with the folder open. Nothing else is asked of him.
- **Rerunning is safe.** It skips what is already there. To redo one shot, delete that PNG and run again.
- Images have come back **936 x 1664**, under the 2160 x 3840 the prompt asks for. That is still above the
  1080 x 1920 Shorts minimum, so it is usable. Ask for a larger size when it matters. (Checked 2 Dec 2026.)
- When they land: **look at every badge image** and check the spelling, then spot-check the rest for stray text
  and for anything the prompt never asked for.

## 7. Image-to-video clips (from the generated images)
**Every shot starts as an approved PNG; possible shots become image-based MP4 clips.**

- **Read the shot table (`shots-*.md`) and inspect `short/generated-images/`.** Check how many seconds each shot has on screen (`on screen` column).
- **Decide which shots to animate.** Pick the shots where motion from that same image adds clarity or life (camera push/pull, subtle movement inside the scene, scale reveal, held shots) and where the shot has enough seconds on screen to read cleanly. Shots that work better static stay as PNGs.
- **Convert from the exact same image — never from scratch.** Generate each clip directly from its `generated-images/NN-name.png` (image-to-video or scripted motion on that plate) so the style, framing, and palette stay identical to the still shots.
- **Match the shot's exact duration in seconds.** Save each clip as `short/generated-videos/NN-name.mp4` (same base name as the shot and PNG). Strip or mute any raw audio generated inside individual clips so it never clashes with the main voiceover.

## 8. Merge and cut the video
```
python3 tools/build/make_short.py posts/<slug>/short
```
- Reads the shot table in `shots-*.md`. For each shot, takes `generated-videos/NN-name.mp4` if present (fitted to that shot's exact measured duration) or falls back to `generated-images/NN-name.png`, merges all shots in order, and muxes `voice.mp3` over the top.
  Output: `<slug>-short.mp4`, 1080 x 1920, 30 fps, H.264 + AAC, padded in ink-navy if a shot is off-ratio.
- **Keep any background sound low.** If background music, ambience, or subtle SFX (`short/bg-audio.mp3` / `.wav` / `.m4a`) is mixed in, keep its level low (well below `voice.mp3`, e.g., ~`-22 dB` / `8%` gain) so the main Hindi voiceover is always clean and clearly audible.
- A missing shot (no MP4 and no PNG) is covered by holding the shot before it, and the missing numbers are printed at the end, so a part-finished set still cuts to something watchable. Rerunning overwrites the mp4, so fixing one clip or image is one command.
- **Verify, don't assume:** check the output length equals the voice length, check audio clarity if background sound was added, then pull frames at eight to ten points and compare each against the table.
  ```
  ffmpeg -ss <t> -i <slug>-short.mp4 -frames:v 1 frame.png
  ```

## 9. Captions
**Claude's step, from 6 Dec 2026.** Not Anand's, and not done in the Edits app any more. Read
**[CAPTIONS-SHORTS.md](CAPTIONS-SHORTS.md)** in full before starting; the short version:

- **Captions are decided here, never earlier.** Claude reads the **script**, the **images** and the **image
  prompts** - the prompts say what is in each picture and where, so the empty part of the frame is known
  rather than guessed.
- **Highlighted captions are required.** Short words that land on the picture **one at a time with a bounce**
  as the voice reaches them. They are what makes the short readable with the sound off and what gives a still
  picture something to do.
  - Each is a **transparent PNG element** in `short/caption-elements/`, laid over the picture in the cut.
  - **Rendered by a script, never generated by an image model** - models cannot spell Devanagari. See
    `render-text.swift` and `render.py` in the earlier posts.
  - Placed wherever that picture is empty. **No fixed position and no fixed look** - the style of each
    element is chosen from the picture it sits on, like everything else here.
  - One to three per shot, up to five on a held shot. Each lands **0.15-0.25 s before its own words**.
  - Appear with a bounce (scale 0.8 -> 1.06 -> 1.00 over ~260 ms), leave on a hard cut.
- **A continuous caption of the whole script is optional.** Plain running subtitles, clean and easy to watch.
  Skip it when the highlights already carry the short.
- Write `short/captions.md` first - one row per element: shot, element, text, in, position, colour, why there.
  *Why there* names the empty part of that picture, which is the proof Claude actually looked at the image.

## 10. Upload
**Anand uploads. Claude hands him the words.**

- `short/upload.md`: the **YouTube title** and the **YouTube description**, written out ready to paste, plus
  tags, settings and a pinned-comment line. Say in it whether the short stands alone or links to a long video.
- **Hinglish in Latin script**, the way the channel already writes it. **No emoji needed** (Anand, 6 Dec 2026) -
  the one-emoji rule from 26 Nov is dropped; add one only if it earns its place.
- Under 60 s and 9:16 posts as a Short on its own. Shorts use a frame, so **no separate thumbnail** - name the
  best frame instead.
- After it is live: move the idea to *Published* in [../SUGGESTED_IDEAS.md](../SUGGESTED_IDEAS.md), add a row
  to [../PUBLISHED.md](../PUBLISHED.md), then **clean the folder down to the mp4 and `upload.md`** (see
  *Post folder* at the bottom of this file).

## Post folder
```
posts/<slug>/README.md          facts and sources, status and next step
  short/script.txt              the Hindi script, as long as the story needs
       voice.mp3                the ElevenLabs MP3
       timings.txt              measured speech blocks and pauses
       shots-00-35s.md          scenes, shot table, director's notes
       shots/NN-name.md         one self-contained prompt per shot
       generated-images/        NN-name.png, one per shot
       generated-videos/        NN-name.mp4, image-based clips for animated shots
       bg-audio.mp3             optional low-volume background sound
       CODEX-PROMPT.md          the prompt that generates them
       <slug>-short.mp4         the merged and cut video
       upload.md                title, description, tags, settings
       captions.md              the caption plan, one row per element
       caption-elements/        transparent PNG overlays
       captions.srt             optional continuous subtitles
```
**After it is live, two files are kept and the rest of the folder is deleted** (Anand, 6 Dec 2026):

```
posts/<slug>/short/<slug>-short.mp4
posts/<slug>/short/upload.md
```

Everything else goes — `generated-images/`, `generated-videos/`, `bg-audio.*`, `caption-elements/`, `shots/`, `voice.mp3`, `script.txt`,
`timings.txt`, the shot table, `CODEX-PROMPT.md`, `captions.md`, `captions.srt`, **and the README**. That is
where the disk space actually is: the images, clips and the voice, not the text files.

**Before deleting, move the sources into `upload.md`.** Add a short *Sources* section at the bottom of it with
the links and the one-line facts the short rests on. The markdown costs nothing, and without it a claim in a
live video can never be checked again.
