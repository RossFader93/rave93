# RAVE 93 v1.2.0 — 128-step sequencer

**Hardware-tested public beta** · 19 December 2026

## What's new
- Two tracks, up to 128 steps (eight bars in 4/4) with 16-step length increments.
- Four navigable 32-step pages, selected step outline and playback page marker.
- Eight pattern memory slots; save and recall each pattern's length.
- Existing v1.1.2 saved-pattern migration to its original 32-step length.
- Existing 160 presets, sustained pads, stabs, analogue and bass sounds retained.
- Updated handbook and corrected V15 recovery download link.

## Hardware validation (developer-reported)
- Hardware build: XIP 561/567 KiB; RAM 65/96 KiB; pool 127/336 KiB.
- All 10 v1.2.0 feature checks passed, including 128-step looping, slot 8 persistence, clean pads/stabs, analogue/bass, controls and USB identity.
- Official V15 → RAVE 93 v1.2.0: passed.
- RAVE 93 v1.2.0 → Felucca v1.8.5: passed.
- Felucca v1.8.5 → RAVE 93 v1.2.0: passed.
- Felucca v1.8.5 → official V15: passed.
- RAVE 93 → official V15: initial package verification refused; subsequent direct restoration passed after returning through Felucca and V15. Documented fallback in the manual and site; boot-area validation is unchanged.
- Host tests: migration, step 128, all pages, selectable length, slot 8 and swing timing. Original presets and voice DSP unchanged.

Original flash hardware tested; newer flash recognised in source, not physically tested. Deliberate interrupted-write recovery not verified. New settings cannot be read by earlier firmware after saving. Firmware files do not back up saved work. Beta: use at your own risk; no warranty.

## Tested build
File: `rave93-1.2.0.fwsc`  
Identity: `FM-1_432`  
SHA-256:

```
7734576BAFC6CD8EAFB03CA4B71F9CDBF36F3385FD88220A2552B528D737341F
```

[Read the manual](web/rave93-user-manual.pdf) before flashing. Source licensed GPL-3.0-only, with original upstream notices retained.
