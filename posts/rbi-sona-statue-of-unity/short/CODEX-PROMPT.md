# Codex image generation prompt — RBI Gold Reserve vs. Statue of Unity

Paste the block below into Codex with `posts/rbi-sona-statue-of-unity/short` (or the repo root) open:

```text
Walk through posts/rbi-sona-statue-of-unity/short/shots/01-vault-gold.md through 25-subscribe.md in numerical order.

For each file:
1. Read the `Save as:` line to get the exact output PNG path inside `posts/rbi-sona-statue-of-unity/short/generated-images/`.
2. If that PNG file already exists, skip it and move to the next shot.
3. Otherwise, send the fenced ```text prompt block word for word to image generation, requesting a 9:16 vertical portrait at the largest supported resolution.
4. Save the generated image to the exact `Save as:` PNG path.
5. If a shot is refused or fails, log the shot number and reason into `posts/rbi-sona-statue-of-unity/short/generated-images/FAILED.md` and continue to the next shot. Do not edit any other file.

When finished, report how many PNGs exist and remind me to check spelling on the 5 badge shots:
- 08-880-tonnes.png -> 880 T
- 12-19x-water.png -> 19X
- 14-nineteen-tonnes.png -> 19 T
- 16-gold-cube.png -> 11.7 FT
- 18-full-statue.png -> 182 M
```
