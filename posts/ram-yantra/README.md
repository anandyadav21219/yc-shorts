# Jaipur’s Ram Yantra

**Status:** Revised map-to-cutaway edit ready to upload. [Final Short](revised/ram-yantra-map-to-cutaway.mp4) · [All 26 shot images](revised/ram-yantra-full-images.zip) · [Upload copy](short/upload.md) · [Voiceover script](short/script.txt)

## Artwork and edit

The revised edit starts with a Jaipur locator map and pushes into an illustrated aerial of the Walled City. It approaches the Ram Yantra from the courtyard and opens the same exterior to reveal the pillar and radial stone slabs. Location and stone-detail plates are original illustrations. The diagrams render the documented shadow geometry and the 45-degree reading. [Revised shot plan](revised/full-shot-plan.md) · [Revised overlay plan](revised/captions.md) · [Additional artwork prompts](revised/full-image-prompts.md)

The 9:16 location scenes use original 2D plates based on Jaipur’s real Ram Yantra. The two open enclosures, radial stone platforms and central pillars come from the site reference. An illustrated observer gives the courtyard a sense of scale. Simplified radial cross-sections follow the reading from the wall to the floor. [Jaipur exterior reference](https://commons.wikimedia.org/wiki/File:Jaipur-Jantar_Mantar-Ram_Yantra-20131016.jpg) · [Central pillar reference](https://commons.wikimedia.org/wiki/File:Rama_Yantra_gnomon,_Jantar_Mantar,_Jaipur,_20191218_0928_9029.jpg)

The warm stone and pale daylight establish the location. Teal and mint signal the shadow tip and the angle reading. The edit uses separately typeset Hindi captions, animated reading markers and quiet cues keyed to the supplied Morgan narration. [Shot plan](short/shots-00-42s.md) · [Measured voice breaks](short/timings.txt) · [Overlay plan](short/captions.md)

To rebuild the artwork and final cut, run `python3 short/illustrate.py` followed by `python3 short/finish.py` from this post’s directory. The final cut uses Pillow, macOS Swift/Core Text, and FFmpeg.

## Facts and sources

- Jaipur’s Ram Yantra has two complementary circular structures open to the sky. Each has a central pillar and graduated surfaces on the floor and inside wall. The script follows a reading in one structure. [Jantar Mantar instrument guide](https://jantarmantar.org/learn/observatories/instruments/rama/index.html) · [IGNCA monument record](https://ignca.gov.in/asi_reports/RJJPR_400.pdf)
- The tip of the pillar’s daytime shadow points to the Sun’s position. A low Sun puts the tip on the wall. A Sun more than 45 degrees above the horizon puts the tip on the floor. The floor-wall junction corresponds to 45 degrees because the pillar height equals the radius. [Instrument guide and diagram](https://jantarmantar.org/learn/observatories/instruments/rama/index.html)

## Hook research

Public Hindi search surfaced a general site tour and coverage of the Samrat Yantra sundial. The direct Ram Yantra result was a site video. The pitch here focuses on a single shadow crossing from wall to floor. The comparison used public titles and descriptions. Viewer comments and opening footage were unavailable in the sampled results. [Hindi site tour](https://www.youtube.com/watch?v=fdPw7dfbaoQ) · [Ram Yantra site video](https://www.youtube.com/watch?v=FND1GBUey6o)

## Why this shape

The opening puts the answer on a wall and leaves the viewer wondering how it got there. The narration follows the shadow from the wall to the marked floor. The 45-degree reading makes the reveal concrete. The comment question lets viewers try reading a second shadow position themselves. The companion structure, direction readings and nighttime observations are outside this story.
