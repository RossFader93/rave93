JUNGLE ROM-1 v0.3 — RAVE ROM (source only)

INSTALL: Back up the working v0.2 main.c OUTSIDE FOMA's src folder. Replace
FOMA/src/main.c with the supplied src/main.c. No other files are required.
Leave Docker dev running; wait for 'ok', then Ctrl+F5 at http://localhost:8000.
If build exceeds the flash limit or fails, restore v0.2 and keep the error log.
Do not flash physical hardware yet; FOMA package identity is unchanged.

CONTROLS: PRESETS wraps through 32 sounds. Turning left from 01 gets 32.
K1 cutoff, K2 attack, K3 release, K4 stereo cross-delay, OCT pitch shift.
Each key triggers a sampled chord or interval; try one finger at a time.
Pads: hold for looping sustain. Stabs: tap; minimum initial playback around
50 ms at original pitch, then gate release. For longer stabs hold a key.
C4 = original sample pitch. Try pitching down 1 octave for sampler grit.

12 PADS: 01 Deep Orbit, 02 Blue Horizon, 03 Ghost Station, 04 Pacific Dawn,
05 Liquid Sky, 06 Angel Dust, 07 Deep Current, 08 Polar Light, 09 Night Flight,
10 VHS Dream, 11 Rain Forest, 12 Afterglow.
20 STABS: 13 Warehouse, 14 Rave Organ, 15 Hoover 92, 16 Orchestra Hit,
17 Belgian Stab, 18 Detroit Chord, 19 Piano Rush, 20 Darkside, 21 Acid Rave,
22 Hardcore Brass, 23 Euphoria, 24 Mentasm Style, 25 UK Piano, 26 Jungle Jazz,
27 Metal Factory, 28 Dub Chord, 29 Vocal Rush, 30 Hyper Organ, 31 Rave Siren,
32 Sub Stab.
All samples are original synthesized renderings, not commercial ROMs or
recordings. First three use v0.2 source waves encoded with ADPCM; other pads
are shorter stereo loops, stabs mono or stereo. 16 kHz source sample rate.
492624 bytes of encoded data (481.1 KiB); estimated fit, not confirmed on FM-1.
Block-independent IMA-style ADPCM with two block caches per voice. Four voices.
Host C compile and simulated playback test across all 32 passed with UBSan;
not an FM-1 build, not hardware tested, no subjective listening test performed.

REGENERATE (optional): Python with numpy and scipy. Run generate.py then
build_source.py. The provided main.c already contains the bank and engine.
GPL-3.0-only source. No MIDI input, WAV import or real-time hall reverb yet.
