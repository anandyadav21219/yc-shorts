# Long-form images — rules so far

Started 24 Nov 2026 with [surgery-before-anaesthesia](../posts/surgery-before-anaesthesia/). Long videos are 16:9, one still per
few seconds of voice. Anand makes each image himself from a prompt that works in any image model.

## Look (Anand, 24 Nov 2026)
- Clean 3D art with natural daylight colours. Characters, buildings and ground all in the same smooth 3D style.
- 16:9, 4K, no text, no logos, no named studio, artist or film.
- **Movie-screen spacing:** think of a big cinema screen where the viewer must see at once what is where. At most three things per
  shot, empty space between them, nothing overlapping or cut off, the main character complete and easy to see.
- Bottom fifth empty for the Hindi caption. Very slow moves (about 5%), so nothing leaves the screen.

## What we saw (Gemini, 24 Nov 2026)
- A list of many coloured objects ("burgundy, emerald, royal blue, mustard") came out oversaturated and crowded. Name a few natural
  colours and ask for neutral daylight, "not golden, not orange".
- "Realistic cloth, leather, wood and stone" gave 3D people in a photo-like street. Ask for one 3D style for everything.
- "Knees up" and "not overlapping" still gave overlapping people cut at the edges. Give full body, a height in % and empty space.
- "Two-wheeled carriage" came out four-wheeled; "oil lantern" came out as a later kerosene lantern. Check period objects.
- The Gemini app gave 2752×1536 although the prompt said 4K, plus its sparkle mark. Size is a tool setting, not a word in the prompt.

## What worked (scene 1, version 2, 24 Nov 2026; files 1672×941, tool not recorded)
- "ONLY THREE THINGS, FAR APART", a place and a distance for each thing, "nothing is cut off", and one style sentence that names
  every object gave clean spacing, natural colours and one 3D style in both tries. Two-wheeled carriage and one horse came out right.
- Still missed: the man came out about 60% tall instead of 40%, so his boots sat in the caption area, and the roof was cut off.
  Check the bottom fifth every time.
- 1672×941 is smaller than Full HD (1920×1080). Upscale before the edit.

- Prompts in the workflow block (one SCENE line, up to three named things, each with place and % of height) gave clean first tries for shots 51–58 of surgery-before-anaesthesia (25 Nov 2026, seen small).
- "Feather pen" came out with a metal tip. Say "goose feather, its own end cut to a point, no metal tip".

## What 341 pictures showed (surgery-before-anaesthesia 1–341, all seen small, 25 Nov 2026)
- Cut people: own clothes named for the lowest fifth came out right in 36 of 37. Grass or ground named: in 2 of 4 the body ended in the ground (251, 253).
  An open choice ("plain clothing, plain furniture or plain floor", clips 3–5) went wrong in 2 of the first 3 pictures (343, 349; 370 was fine).
- Attach the finished step before, or shapes change (wax, outline and leather in 309–312). Clothes need sleeves and length (253 and 254 differ).
- Unusual objects need their parts described (273: a mask drawn like a drip). Counts up to seven in an even row were right.
- "Exactly overhead" worked for things on cloth; with people and rooms it was often a high angle (157, 172, 215).
- Brown wall, floor and things together make the whole picture orange (254–270). Extra beads, stripes, a forehead mark and a window appeared unasked.
- Motion lines were drawn because the prompts asked for them (36, 46, 129): leave them out.

## Year badge, new and untested (1 Dec 2026)
Anand's call: a teacher-at-a-blackboard look, so each new time or place gets a text badge (see DESIGN.md). Untested so far.
Watch for: a misspelt word, a second badge appearing, the badge drifting to the middle, the badge reading as a border or a split picture,
and the amber-navy badge pulling the whole picture's colours. Devanagari is not attempted at all.

## Words to leave out
Expected traps, not tested: "Paris" (Eiffel Tower), "doctor" (white coats), "cabriolet" (a car), "frame", "panel", "screen" and "margin"
(borders or split pictures).
