# Scene and image prompt rules

For any channel, any script and any topic. One recorded voice, and one still picture for every few spoken words.
The rules speak to the AI that does the work: "you" is the AI, "the owner" is the person who owns the video.

**The rules in short**
1. One new picture for every few words. Each stays on the screen under 2 seconds and changes at a pause in the voice.
2. A picture shows what is being said at that moment. It must be understood without sound.
3. Scenes come first, as a table. Prompts come after.
4. The look lives only in `DESIGN.md`. A prompt says only what to draw.
5. One main thing, three things at most, wide empty space, one plain background.
6. The lowest fifth of every picture stays free for the caption.
7. People and objects that come back are described in full every time, and their first picture is attached.
8. No text, numbers, logos, copied faces, blood or nudity in a picture.
9. Every picture is looked at before it is used. Weak ones are made again.
10. Never say that something is checked or tested when it is not.

---

## Part 1. How to use this file (for the owner)

1. Copy this file into the new project. Read the settings in Part 2. The defaults work as they are.
2. Save the block in Part 7 as its own file, `DESIGN.md`. It is attached to every image prompt.
3. Give the AI this file, the final script and the start time of each phrase in the voice. Send one of these messages.

Scenes first, then stop:
```text
Follow every rule in the attached rule file. Here are my script and the phrase times.
Make the scene plan for [this clip / 0:00 to 0:45]. Show me the table and wait for my OK. Do not write prompts yet.
```
Prompts, after the OK:
```text
The plan is OK. Write one prompt for every shot, to the end of the plan. Then run the checks in Part 8 and tell me the result.
```
A whole clip without stopping:
```text
Follow every rule in the attached rule file. Here are my script and the phrase times.
Do the whole clip: every scene first, then every prompt, to the end. Do not stop for my OK. Then run the checks in Part 8 and tell me the result.
```
Pictures, with an AI that can make and save images:
```text
Make the pictures for the attached prompt files, one picture for each prompt. Follow Part 6 and Part 8.3 of the rule file. Make the "make first" shots first. For each picture attach DESIGN.md and the pictures named in its Attach line. Do not change the prompts. At the end tell me the missing numbers and the weak pictures.
```
One picture by hand: open a new chat in the image tool, attach `DESIGN.md` and the pictures named in the *Attach* line, and paste only the
text inside the prompt block. If the tool cannot take files, paste the text of `DESIGN.md` first and the prompt under it.

---

## Part 2. Settings

| Setting | Default |
|---|---|
| Format | 16:9 landscape, 4K |
| Look | clean 3D animated movie picture, natural colours |
| Mood | serious and calm |
| Time of one shot | under 2 seconds, and not under about 0.7 second |
| Things in one picture | three at most, and exactly one of them is the main thing |
| Caption space | the lowest fifth of the picture |
| Words in the table | copied exactly from the script, in the script's own language |
| Language of the prompts | simple English, whatever the script language is |
| Never in a picture | text, numbers, logos, real brands, copied characters, copied faces, blood, wounds, nudity |
| Order of work | scenes, then the owner's OK, then prompts. "Whole clip" means no stop |
| Answers in chat | short and simple. Scenes as a table. Prompts as number, time, title and the prompt, or a link to its file |

- **Another look or mood:** change the first line of the prompt block (Part 5) and `DESIGN.md` (Part 7), nothing else.
- **Another format:** change it in the first line of the prompt block and in `DESIGN.md`. If the caption sits elsewhere, also change every
  place that names the lowest fifth (Part 5 and `DESIGN.md`).
- **The owner's own face, mascot or product:** allowed when the owner gives the picture and says so. Attach it like a *make first* picture.
- After a change of look or format, make three test pictures before the rest: a full figure, a face and one object.

---

## Part 3. Before you start

You need three things:
- **The final script**, word for word. Never change, add or drop a word.
- **The start time of every phrase** in the recorded voice: a subtitle file with times, or a list such as `12.4 the phrase`. With the voice
  file and ffmpeg you can find the pauses yourself and match them to the script:
  `ffmpeg -i voice.mp3 -af silencedetect=n=-38dB:d=0.12 -f null -`
- **The settings** in Part 2.

No voice yet: write the table and leave Start and Length empty. Do not invent times. Fill them in when the voice is ready.
Count on about 40 to 45 pictures for one minute of voice. Work on one voice clip at a time, up to about five minutes.

Read the whole script first and note:
- who, where, when, and which objects come back;
- what is a fact, and what is only said, guessed or claimed;
- what must not be shown directly;
- which clothes, tools, machines, buildings or animals you must check before drawing them.

If something is missing, ask once. Do not guess the owner's script, part or wish.

---

## Part 4. Scenes

You are the director. The viewer hears one voice and sees only still pictures, so the pictures must tell the story.
A **shot** is one picture on the screen. A **scene** is a group of shots about one place or one idea.
In a whole clip, decide for yourself and list at the end the decisions the owner may want to change.

### 4.1 Cut the voice
1. Cut at every pause in the voice.
2. The first shot starts at 0.0. A shot lasts from its first word to the first word of the next shot. The pause belongs to the shot before it.
   If a long pause would bring that shot to 2.0 seconds, the pause gets its own quiet picture or pictures, with `[pause]` in the Words column.
3. Every shot is shorter than 2.0 seconds. Split a longer phrase between two groups of words. Keep a name, a number or a fixed expression
   in one piece if you can.
4. A cut inside a phrase has no measured time. Estimate it by syllables and write `~` before it, so that it is checked by ear in the edit.
   Expect about half of the starts to be estimates.
5. A shot under about 0.7 second joins the shot next to it, as long as both together stay under 2 seconds.
6. Most shots hold 2 to 5 spoken words. The usual length is about 1.3 seconds.
7. Every word of the script is used once and in order.
8. Shot numbers run on through the whole video. Times start again at 0 in each new voice clip.

### 4.2 Choose the picture
1. Every shot gets its own new picture, made for those few words. No crops of another picture and no reuse.
2. Be literal first. If the words name a thing, show the thing. A person: the person. An action: its clearest moment. A feeling: the face.
3. **Mute test:** without sound, after the shots before it, the picture still tells its words.
4. One idea in one picture. Two ideas: make two shots, or choose the stronger one.
5. Never show the answer before the voice gives it.
6. Let each picture make the viewer want the next one: a look to the side, a hand that reaches out, a door that is still closed.
7. Change the distance, the angle or the subject from shot to shot. Try not to use the same view more than twice in a row.
8. Open a new place with a wide picture. Show a new person's face when the name is first spoken.
9. Twin pictures are allowed: the same view with one change, for before and after.
10. If the script comes back to its beginning, let the last pictures come back to the first one.

### 4.3 Words that are hard to draw

| The words are about | Draw |
|---|---|
| a person's name | that person's face, looking at us |
| "you" | one ordinary person of today, the same face every time |
| a place | a wide picture of it, with nobody or one small person |
| a real famous place | only if the script names it; describe its main shapes and check them against a photo |
| an action | one clear moment, just before or just after the main movement |
| a feeling | the face, or the hands and the posture |
| a question | raised eyebrows and open hands, or a thing that is still closed or covered |
| no, not, never, nothing | the empty place where the thing should be, a closed door, a hand that says stop |
| a small number | that many equal things in one even row, up to seven |
| a big number or a percentage | one symbol for a lot, half, or almost nothing; the digits are added in the edit |
| a list | one picture for each item, in the same view on purpose |
| a date or a year | the season, the light or an object of that time; the digits are added in the edit |
| time passing | a candle, a sand timer, a shadow, a season or a plant, earlier and later |
| two things compared | both side by side with a wide gap, or twin pictures |
| how something works | a clean simple model, or an everyday thing that works the same way |
| an idea (luck, power, risk) | one object or posture that stands for it |
| a rumour, a legend, a guess | something clearly not real: paper figures on a toy stage, or a person who tells the tale |
| something that is said | the speaker's face and hand; no speech bubble and no words |
| a sound | the one who makes it or the one who hears it |
| small linking words (and then, but, think about it) | a reaction, a look at us, or the next small step |
| a memory | the remembered place or face, with the words "a memory" in the prompt |
| something missing or not invented yet | an empty gap in a row, or a faint see-through outline |
| a hurt, a death, a crime | a face, a hand, an object left behind, an empty chair, a closed door |
| a brand, an app, a product | a plain thing of that kind, without name or logo, with a blank display |
| a real living or famous person | an invented face, or seen from behind, or only the hands or an object |
| many people | one row or a small group that reads as one thing |

### 4.4 Care and truth
- Draw only what the script says. If the script says "it is said" or "maybe", the picture shows a tale or a guess and not a fact.
- Check the shape of clothes, tools, machines, buildings and animals for that place and time. Write down what you could not check.
- Every face is invented. Never copy a portrait, photo, actor, celebrity, character, film, game or brand.
- Children and teenagers are fully clothed, safe and never hurt.
- No blood, wounds, nudity or cruelty. Tension comes from faces, hands, light and empty places.
- Treat every person, group, religion and country with respect. Leave out religious signs, flags and maps, unless the script needs them
  and they are checked.

### 4.5 The plan file
````markdown
# Clip 1 · 0.0–45.2 s · shots 1–34
Status: scenes written, waiting for OK. Prompts: none. Images: none.

## A. [title of the scene] · 0.0–12.6 s
| Shot | Start | Length | Words | Picture | View |
|---|---|---|---|---|---|
| 1 | 0.0 | 1.4 | [exact words] | [what we see, in one short sentence] | wide |
| 2 | ~1.4 | 1.1 | [exact words] | [what we see] | close |

## Cast, places, objects
- [Person or animal]: [age, skin or fur, hair, face, clothes with sleeves and colours]. Make first: shot [n] or R1.
- [Place]: [walls, floor, light, time].
- [Object that comes back]: [shape, material, colour]. Make first: shot [n].

## Care and truth
- Not shown directly: [what], shown by: [what].
- Checked, with source: [what]. Not checked: [what].
- Count these shots: [numbers]. Hard to draw: [numbers]. Check by ear: every start with ~.
````
Keep the Status line up to date, so that the work can go on later or in another chat. Never renumber finished shots. A shot added later is
12a or 12b, and when one shot changes, change only its row and its prompt.

---

## Part 5. Prompts

### 5.1 Rules
1. One prompt for one shot. It is complete on its own, because it is pasted into a new chat. Never write "as before" or "the same man".
2. The look stays out of the prompt. Only the fixed first line names it.
3. Write only what can be seen. Short sentences, simple English.
4. At most three things, and exactly one is called *the main thing*. For a very short shot one thing is best. A row or a pair counts as one
   thing (`THE TWO CUPS, left and right, wide clear gap, the main thing`). Do not give a crowd a number.
5. Left and right are the viewer's left and right.
6. Every thing gets a place in the picture, a size and a clear gap to the next thing.
7. Nothing is cut by the edge of the picture unless the prompt says so ("from the waist up", "coming from the right edge on purpose").

### 5.2 The prompt block
```text
Follow every rule in the attached design file. Create one clean 3D animated movie image, not a photo, 16:9 landscape.

SCENE: [place, year or "today", time of day]. [What happens, in one or two short sentences.]

[NAME OF THE MAIN THING], [where in the picture], the main thing: [what it is and how it looks]. [How much of it is seen, from which side, how big.] [Pose, hands, face, what it does.]

[SECOND THING], [where, near or far, clear gap]: [what it is and how it looks].

BEHIND: [one plain background].

SPACING: [distance and camera]. [Where the empty space is.] [What fills the lowest fifth.]

Nothing important overlaps or is cut off unless stated. The lowest fifth of the picture is plain and empty. Correct hands with five fingers. No text or numbers, nothing else in the scene.
```
When a person or an arm is cut by the edge of the picture, the last line is:
```text
Nothing important overlaps or is cut off unless stated. The lowest fifth shows only what the SPACING line names. Correct hands with five fingers. No text or numbers, nothing else in the scene.
```

### 5.3 Line by line

**First line.** Always the same. For each attached picture add one sentence to it:
- a person: `If a picture of the man with the grey beard is attached, use his face and clothes only.`
- a thing: `If a picture of a red box is attached, use the same box.`
- the same view: `If a picture of a street is attached, use the same street and the same view.`

**SCENE.** Place, time and what happens. Add when needed:
- something from another time, or impossible: `with one exception: …`
- a symbol: `as a picture of …` (for example: as a picture of a long wait)
- a real person: `An invented face, not a copy of any portrait or photo.`

**People.** Age, skin or origin, hair, beard, clothes with colour, sleeves and length, how much of the body is seen, from which side, where
each hand is, what the face shows.
- Copy the description word for word from the cast list into every prompt.
- Describe the face itself ("eyebrows up, lips closed") and not only a mood word.
- Children and teenagers: fully clothed. Name a shirt with sleeves, and trousers or a skirt.
- Extra jewellery, face marks and patterns appear on their own. Write "no jewellery, no marks on the face, plain cloth" when it matters.

**Hands and arms.** Whose hand, what it holds, and where the arm comes from: `coming from the right edge on purpose`.
Let arms come from a side or from the top. A hand never fades out.

**Animals, machines and objects.** Kind, colour, material, shape, size, pose, "complete". For an unusual thing describe its parts and shape,
because the name alone can be drawn as something else.
- Counts: write the number, put the things in one even row, and count them in the picture.
- Clock or watch: `white dial completely blank, only two thin black hands`.
- Paper, book, sign, display: `completely blank`.

**BEHIND.** Exactly one plain background, pale or cool, and in another colour than the main thing. When wall, floor and things are all warm
brown, the whole picture turns orange.

**SPACING.** The distance and the camera, the empty space, a clear gap above the head or hat, and what fills the lowest fifth. Say what must
not be there only when it is likely to appear ("No people.").

### 5.4 Views

| View | Good for | SPACING starts with |
|---|---|---|
| very wide | a new place, a journey, time | very wide shot, straight and level camera. Wide empty sky. |
| wide | full figures, who is where | wide shot, straight and level camera. Wide empty space on both sides. |
| medium | a person from the waist or knees up, two people | medium shot, straight and level camera. Empty space on both sides and a clear gap above the head. |
| close | a face, one object | close shot, straight and level camera. Empty space on both sides and a clear gap above the head. |
| very close | a hand, an eye, a small thing | very close, straight and level camera. Empty space on all sides. |
| from above | things on a table or a cloth | camera exactly overhead, looking straight down. Wide empty surface all round. |

Other angles: from behind, from the side, over the shoulder, camera slightly low, camera slightly high. "Exactly overhead" works for things
on a table. With people and rooms it often comes out as a high angle.

### 5.5 The lowest fifth (caption space)
No face, hand or important object goes there. Every SPACING line contains one of these:

| In the picture | Write |
|---|---|
| people or furniture on a floor | All feet and legs are above the lowest fifth, which is only plain floor. |
| a thing on a table or shelf | It stands above the lowest fifth, which is only the plain table front. |
| a person cut at the chest, waist or knees | His plain grey shirt fills the lowest fifth and runs off the bottom edge. |
| a person behind a desk, rail or counter | The plain front of the desk fills the lowest fifth. |
| a person lying down, seen close | The plain blanket fills the lowest fifth. |
| a hand above a table | The plain table fills the lowest fifth. |
| hands that come up from below | Only the plain sleeves are in the lowest fifth. |
| things seen from above | All things are above the lowest fifth, which is only the plain cloth. |
| a landscape | The lowest fifth is only plain ground / road / water. |

For a person who is cut, never write floor, ground, grass or "empty". The body then looks sunk into the ground or cut off by a flat band.
Name one thing and leave no choice: "plain clothing or plain floor" lets the tool pick the floor.

### 5.6 Sizes that worked

| What | Size |
|---|---|
| one full figure | 50 to 60% of the picture height |
| two or three full figures | about 45 to 55% of the picture height |
| a person cut at the chest, waist or knees | 60 to 65% of the picture height |
| head and shoulders | 65 to 70% of the picture height |
| one object | 40 to 60% of the height, or of the width when it is long |
| a hand | 40 to 55% of the height |

A size is a wish and not a measure. Check it in the picture.

### 5.7 The same face and the same object
1. For every person and object that comes back, choose one shot as its **make first** picture: calm face, seen from the front, good light,
   plain background. Not crying, shouting or turned away. If no shot fits, make one extra picture only for reference and call it R1, R2 …
2. Make it first. Attach it to every later shot of that person or object, and name it in the *Attach* line.
3. Still write the full description every time. The attached picture is for the face; clothes can change on their own.
4. Steps of one process: attach the finished picture of the step before as well. Otherwise shapes change from step to step.
5. Another age, other clothes or another state is a new entry in the cast list with its own make first picture.

### 5.8 Words to be careful with
Seen in our pictures:
- Motion lines look like a cartoon. Show movement by the pose and write "no motion lines, no blur".
- A thin cloth became plastic or a veil. Write "soft cotton fabric, not plastic, not a veil".
- A wet brown patch looked like blood. Use clear water on a pale surface.
- A person far away looked like a doll. Write "a full-size adult, farther back on the same floor".
- Only the end of a thing in a gap was drawn as something modern. Show a thing whole or leave it out.
- A thing named but not described came out as another thing.
- An old pen came out with a metal tip, and an old lamp came out as a newer kind. Describe old things by their parts.
- "Not golden, not orange" helps only when the things named are not all brown.

Expected, not tested: a famous city name can bring its landmark, a job name can bring modern work clothes, "frame", "panel", "border",
"margin" or "collage" can bring borders or a split picture, and words in quotation marks can be written into the picture. Use plain words for
the kind of place, the clothes and the year.

Do not ask for: words, digits, arrows, speech bubbles, split pictures, named artists, studios, films or games, camera brands, more than three
things, exact counts above seven.

### 5.9 The prompt file
One file for one shot, named `012-short-name.md` (three digits, so that files sort in order). If you cannot make files, print the same thing
in the chat, one after the other.
````markdown
# Shot 12 · 14.6–15.9 s · short-name
Voice: [the exact words]
Attach: DESIGN.md, the finished shot 10 (the woman's face)
```text
[the prompt block]
```
````

---

## Part 6. Making the images
Make, download or publish pictures only when the owner asks.

1. Make the *make first* pictures and look at them. Then make the rest, four or five chats at the same time.
2. One new chat or request for one picture: attach `DESIGN.md`, attach the named pictures, send only the prompt block.
3. Set the format and the largest size in the tool. The word "4K" in a prompt does not set the size.
4. Look at every picture with the list in Part 8.3.
5. Repair in the same chat, one change at a time: "Keep everything the same, but …". If it still fails, make the idea simpler: fewer things,
   another angle or another picture for the same words.
6. Save as `012_14.6s_short-name.png`: shot number, start second, short name. Never overwrite or delete a picture unless the owner says so.
7. After every 20 to 25 pictures look at them side by side, in order: same faces, same clothes, same objects, changing views.
8. Tell the owner the missing numbers and the weak pictures, with the reason.
9. Enlarge pictures that are smaller than the video before the export. In the edit, each picture starts at the second in its name and stays
   until the next one.

---

## Part 7. DESIGN.md (the look)
Save this block as its own file. Attach it to every image prompt.

````markdown
# Image design rules

Use these rules for every image. They set the style only. The scene message says what to draw. Draw only what the scene message names.

## Format
- One single continuous scene, 16:9 landscape, 4K (3840 x 2160).
- No text, letters, numbers, signs, logos, watermarks, borders or split pictures.
- Fully original designs, not based on any existing film, cartoon, game, brand or celebrity.

## 3D style
- Clean 3D animated movie still. Not a photo, not a painting, not flat 2D.
- People, clothes, objects, buildings and ground all share one 3D style.
- Smooth rounded shapes, simple forms, soft matte surfaces, almost no texture.
- Metal may be smooth and polished. Cloth looks soft, never like plastic.

## People
- Stylized 3D people, slightly large heads and eyes, clear expressive faces, natural skin.
- Adult proportions and real ages. Serious, never childish or comic.
- Correct hands with five fingers, matching eyes, natural poses.

## Colour
- Natural colours of a real clear day, soft and balanced.
- Main colours: cream, sage green, light brown, dusty blue, light grey, soft black, clean white.
- Small accents only: warm brown, dusty rose, dark green.
- Not golden, not orange, not neon, not oversaturated.

## Light
- Soft even daylight, usually from the left. Neutral white balance.
- Light soft shadows. No harsh contrast, fog, haze, glow or lens flare unless the scene message asks.

## Spacing, like a big cinema picture
- At most three important things. The viewer understands at once what is where.
- The main thing is the biggest and clearest. Wide empty space around it.
- Nothing overlaps unless the scene message asks. Nothing important is cut off or close to an edge.
- The main subject stays in the upper four fifths. The lowest fifth is plain and empty.
- Plain, simple background. No clutter.

## Quality
- Everything important is sharp, clean and easy to recognise, also on a small phone.

## World
- The scene message names the place and time. Clothes, rooms, streets and tools must fit it exactly.
- Nothing from another time unless the scene message asks.
- Calm and respectful. No blood, wounds, injury or nudity. Tension comes from faces, hands and light.
````

For another look you may change: **Format**, **3D style**, the second line of **People**, **Colour** and **Light**. Keep **Spacing**,
**Quality** and **World**, and keep the line about text and the line about original designs.

If cut people still end in a flat band, replace the line "The main subject stays in the upper four fifths…" with this one and test it on
three pictures (not tested yet):
`Faces, hands and important objects stay in the upper four fifths. The lowest fifth shows only plain floor, ground, sky, a table front, or the plain clothes of a person who is cut.`

---

## Part 8. Checks
Run them and report the result. Say "not checked" for anything you did not check.

### 8.1 Scenes
- [ ] The Words column, joined in order, is the script: same words, same order, nothing missing. (Compare without spaces,
  punctuation and `[pause]`.)
- [ ] Every measured pause has a cut, unless two were joined because of 0.7 second. List those.
- [ ] Every length is the next start minus this start. No shot reaches 2.0 seconds. The last shot ends with the voice.
- [ ] Estimated starts have `~`.
- [ ] Every picture passes the mute test, has one idea, and does not show the answer early.
- [ ] The same view does not run more than twice in a row, or there is a reason.
- [ ] New places open wide. New names show the face.
- [ ] Cast, places, objects, make first shots, and the care and truth list are written.

### 8.2 Prompts
- [ ] One prompt for every shot, no number missing or double, the title the same as in the plan.
- [ ] The first line is word for word, plus one sentence for each attached picture. The last line is word for word, and it is the second one
  when a person or an arm is cut.
- [ ] Exactly one main thing, three things at most, each with a place and a size.
- [ ] One plain background in another colour than the main thing.
- [ ] SPACING names what fills the lowest fifth, and it fits the picture (Part 5.5). For a cut person it is never floor, ground or grass.
- [ ] People and animals are described in full, with the same words as in the cast list. Children and teenagers are fully clothed.
- [ ] Attached pictures are named in the *Attach* line and in the first line.
- [ ] No style words after the first line, no names from films, games, brands or artists, no "as before".
- [ ] It still says what the voice says, and nothing more.

### 8.3 Images
- [ ] It shows its words at first sight, also small.
- [ ] Only the named things are there: no extra people, windows, jewellery, marks, patterns, letters or numbers.
- [ ] The main thing is complete, with a gap above the head. Nothing important is in the lowest fifth.
- [ ] People who are cut run off the edge or stand behind something. No body ends in the ground. No hand fades out.
- [ ] Hands have five fingers, eyes match, counts are right.
- [ ] Same face, hair, clothes, skin and object as in the shots before. Right time and place.
- [ ] One look, as in `DESIGN.md`. For the default look: not a photo, no plastic cloth, no orange or neon colours.
- [ ] Nothing looks like blood, a wound, an attack, a weapon used on a person, or a copy of a real person.

### 8.4 Report
Tell the owner in a few lines: number of shots, average and longest shot, how many starts are estimates, what to make first, which shots need
counting or are hard to draw, which facts are not checked, and that no prompt is tested until its picture has been seen.

---

## Part 9. A full example

Voice: "She opened the old box. It was empty. But who took the key? The house had been locked for twenty long years."
Phrase times: 0.0, 1.9, 3.1, 4.6. The voice ends at 7.3.

| Shot | Start | Length | Words | Picture | View |
|---|---|---|---|---|---|
| 1 | 0.0 | 1.9 | She opened the old box. | A woman lifts the lid of an old wooden box | medium |
| 2 | 1.9 | 1.2 | It was empty. | Looking down into the open box: nothing inside | from above |
| 3 | 3.1 | 1.5 | But who took the key? | She looks at us with raised eyebrows; beside her an empty hook | close |
| 4 | 4.6 | 1.4 | The house had been locked | A plain front door with a closed padlock | wide |
| 5 | ~6.0 | 1.3 | for twenty long years. | The same door, and a young tree has grown beside it | wide, twin of 4 |

The last phrase is 2.7 seconds long, so it is split. Its second start is an estimate and has `~`.

Cast: THE WOMAN: about 45, light-brown skin, straight black hair to the chin, plain dark-green long-sleeved cardigan over a plain cream blouse,
no jewellery. Make first: R1, an extra picture only for reference, because no shot shows her calm and from the front.

A person who is cut:
````markdown
# Shot 3 · 3.1–4.6 s · empty-hook
Voice: But who took the key?
Attach: DESIGN.md, R1 (the woman's face)
```text
Follow every rule in the attached design file. Create one clean 3D animated movie image, not a photo, 16:9 landscape. If a picture of the woman in the green cardigan is attached, use her face and clothes only.

SCENE: A plain living room, today, daytime. A woman has found that a key is gone. She looks straight at us with a question.

THE WOMAN, left of centre, the main thing: about 45, light-brown skin, straight black hair to the chin, plain dark-green long-sleeved cardigan over a plain cream blouse, no jewellery. From the chest up, front, about 65% of the picture height. Eyebrows up, lips a little open, eyes looking at us.

THE HOOK, right, wide clear gap: one plain small brass hook on the wall, empty, complete, about 15% of the picture height.

BEHIND: one plain light-grey wall.

SPACING: close shot, straight and level camera. Wide empty wall between the woman and the hook, and a clear gap above her head. Her plain dark-green cardigan fills the lowest fifth and runs off the bottom edge.

Nothing important overlaps or is cut off unless stated. The lowest fifth shows only what the SPACING line names. Correct hands with five fingers. No text or numbers, nothing else in the scene.
```
````

Things that are complete, and a twin picture:
````markdown
# Shot 5 · 6.0–7.3 s · tree-at-the-door
Voice: for twenty long years.
Attach: DESIGN.md, the finished shot 4 (same house, door and view)
```text
Follow every rule in the attached design file. Create one clean 3D animated movie image, not a photo, 16:9 landscape. If a picture of a locked door is attached, use the same house, the same door and the same view.

SCENE: Outside a plain old house, today, daytime, many years later. A young tree has grown beside the locked door.

THE TREE, right of centre, the main thing: one thin young tree with green leaves, complete, about 60% of the picture height.

THE DOOR, left of centre, clear gap: one plain grey-blue wooden front door with one closed iron padlock, complete, about 55% of the picture height.

BEHIND: one plain cream house wall.

SPACING: wide shot, straight and level camera. Wide empty wall on both sides. The door and the trunk stand above the lowest fifth, which is only plain pale ground. No people.

Nothing important overlaps or is cut off unless stated. The lowest fifth of the picture is plain and empty. Correct hands with five fingers. No text or numbers, nothing else in the scene.
```
````

---

## Part 10. What is tested and what is not (25 November 2026)

The rules come from one long 16:9 video with this look: 843 planned shots, 833 prompts and 350 finished pictures, all looked at in small size.
The lengths and words per shot were measured on 786 of those shots, the sizes on the prompts of the finished pictures.

**Worked:** one main thing with a place and a size; plain backgrounds; blank clocks and papers; counts up to seven in an even row; symbols;
"with one exception"; paper figures for a tale; a cut person whose own clothes are named for the lowest fifth (36 of 37 pictures); people
behind a desk, rail or table; the same face and object through a long row of shots.

**Did not work:** grass or ground named for a cut person (in 2 of 4 pictures the body ended in the ground); an open choice such as "plain
clothing, furniture or floor" for a cut person (wrong in 2 of the first 3 pictures); arms or faces that fade out;
motion lines; a process in many steps without the picture of the step before; an unusual thing named without its parts; clothes described
without sleeves.

**Not tested:** other formats and looks; a voice in another language than that one video; phrase times from a subtitle file; tools that cannot
take an attached file; the second last line in Part 5.2; the words "and runs off the bottom edge"; extra reference pictures (R1); counts above
seven; the pictures of the example in Part 9. The scene rules were also tried on three short scripts about other things, in two languages, without making pictures.
