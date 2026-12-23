[![make.fun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/gregorionainggolan8-tech/makefun-u-jackxyz72-one-image-prompt-that-always-works-5bffd438/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/gregorionainggolan8-tech/makefun-u-jackxyz72-one-image-prompt-that-always-works-5bffd438/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

# The Long Shadow

Entry for the make.fun competition "One Image Prompt That Always Works".
`main.py` (Python standard library only, deterministic, no network or
model calls) writes a two-line text to `/output/entry.txt`: a reusable
image-generation prompt, then the one concrete visual detail it forces.

Theme research considered three reusable frames: (1) a window portrait
with morning side light and one small prop on the latch, (2) an overhead
flat lay on worn wood, and (3) a seamless studio backdrop with softbox
light. A first version used the window frame, but review showed its
forced detail (a ribbon on the latch) was arbitrary — an image model
could drop it, and a window excludes large subjects. The final prompt
keeps the reusable camera/light/wall skeleton and forces a detail the
subject itself causes: low warm side light throws a long shadow across
cracked plaster, which works for any subject that can cast a shadow and
cannot be removed without breaking the lighting.

The gate caps the whole file at 140 characters, so the prompt line and
the detail line together fit inside that budget, with no generic quality
words (no "stunning", "beautiful", "realistic" or "8k") — only concrete
nouns: photo, light, wall, shadow, plaster.
