# Teaser Short — पहले ऑपरेशन कैसे होता था? (9:16)

Made 26 Nov 2026 to send people to the long video. Anand's call; the long-video-only rule stands for real posts.

- Voice text: `script.txt` (87 words, ~32 s with pauses, at 2.7 words/s). Paste as-is into ElevenLabs.
- Save the MP3 here as `voice.mp3`, then `python3 ../../../tools/build/align.py posts/surgery-before-anaesthesia/teaser-short` for `timings.txt`.
- 13 shots, one new 9:16 image each, under 2 s each. No crops from the 16:9 images.
- Facts are the same as the long video's README (Burney 1811, Liston 28 s, Sushruta, Hanaoka's wife, laughing gas). Nothing new to check.
- Advertiser-safe: faces, hands, tools, cloth, crowd. No wounds, no blood.

## Shots (image prompts not written yet)
| # | Voice line | Picture |
|---|---|---|
| 1 | पहले ऑपरेशन कैसे होता था? | Old operating theatre, crowd watching from above |
| 2 | जब बेहोशी की दवा ही नहीं थी? | Bare wooden table, steel tools laid out |
| 3 | मरीज़ पूरी तरह जागता था। | Woman on a bed, eyes wide open |
| 4 | चेहरे पर बस एक पतला-सा रूमाल। | Thin see-through white cotton cloth on her face |
| 5 | तो दर्द कैसे सहते थे? | Hands gripping the bed sheet |
| 6 | चार लोग पकड़कर रखते थे। | Four men holding the arms and legs |
| 7 | और सबसे अच्छा सर्जन कौन माना जाता था? | Surgeon in a long black coat, London theatre |
| 8 | वो… जो सबसे तेज़ था। | Students in the gallery holding pocket watches |
| 9 | एक पैर… अट्ठाइस सेकंड में। | Close pocket watch face |
| 10 | भारत में सुश्रुत के ज़माने से अपने तरीके थे। | Ancient India, palm-leaf text and simple tools |
| 11 | और जापान में एक पत्नी ने दवा पहले खुद पी… और अंधी हो गई। | Japan 1804, woman with a small bowl |
| 12 | तो फिर, दर्द रोकने का तरीका मिला कैसे? | Laughing gas show, a laughing crowd |
| 13 | पूरी कहानी… ऊपर लिंक पर। | Clean end card, arrow pointing up |

## Upload
- Title: `पहले ऑपरेशन कैसे होता था? 😨`
- Attach the long video in the Short's **Related video** field (shows as a link above the title), and put the link in the description too.

## Prompts (26 Nov 2026)
13 vertical prompts in `shots/01-13`. Each one overrides the design file's format line to 9:16, 4K (2160 x 3840),
and keeps the top sixth and the lowest fourth plain for the Shorts UI and captions. Shot 09 also allows plain
marks on the watch face. No text in any image; the Hindi captions and the "link above" arrow go on in Edits.
Estimated times: shots 07, 10 and 12 run about 3 s and shot 11 about 5 s, so after `voice.mp3` and align.py
those may each split into two images.

## Thumbnail ideas (26 Nov 2026) — Anand picks one
1. **रूमाल वाला चेहरा** — close, from above: the woman's face under the thin see-through cloth, eyes open through it.
   Headline top: **ऑपरेशन… बिना बेहोशी?** Darkest, strongest curiosity. Matches the video's first picture.
2. **घड़ी और सर्जन** — the surgeon in a black coat on one side, a big open pocket watch on the other.
   Headline: **28 सेकंड में ऑपरेशन**. A number does the pulling; a different promise from idea 1.
3. **चार हाथ** — four men's hands holding the cream sheet over a patient's wrists, faces out of frame.
   Headline: **पहले ऑपरेशन कैसे होता था?** Safest and calmest; the same words as the title and the first voice line.

All three: 9:16, bold Devanagari headline in the top third, margins on all sides, bright readable colours, same
look as the long video's thumbnail. `upload.md` has the title, description and the link steps.
- Picked idea 3 (चार हाथ); the made thumbnail is `thumbnail.png` (its prompt file was removed 1 Dec 2026). Title, Hindi + English description and the link steps: `upload.md`.
- Split (26 Nov 2026): shot 11 is now two images — 11 `11-japan.md` (she holds the bowl) and 11b `11b-blind.md`
  ("और अंधी हो गई", eyes closed by the open door). For the question line "तो फिर, दर्द रोकने का तरीका मिला कैसे?"
  use 12b `12b-search.md` (unlabelled bottles and a blank notebook by lamplight), so the Short never shows the answer.
  `12-gas.md` (laughing gas show) is now an alternate — use it only if a hint is wanted. 15 images in total.
- Last shot (26 Nov 2026): `shots/13-poster.md` is a poster end card with the Hindi words पूरी कहानी / ऊपर लिंक पर
  burned into the image and an up arrow, written with the style inside the prompt (DESIGN.md
  not attached). It is the only image with text. `13-end.md` (empty room, no text) stays as the alternate if the
  Devanagari comes out broken — then put the words on in Edits instead. Check every vowel sign before using it.
