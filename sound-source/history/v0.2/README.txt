JUNGLE ROM-1 v0.2 — PCM CHORD SAMPLER (source only)
Replace FOMA src/main.c with the included src/main.c (keep your v0.1 backup outside src).
Leave Docker running, watch the terminal rebuild, then Ctrl+F5 at http://localhost:8000.
PRESETS selects 5 sounds. K1 cutoff; K2 attack; K3 release; K4 added cross-delay; OCT shifts pitch.
All five sounds are original rendered stereo chord samples, 16 kHz signed 8-bit PCM.
C4 (MIDI 60) is the original sample pitch. Play ONE key at a time for sampled chord transposition.
The 3 pads loop after their initial attack; stabs are one-shots with gate release.
Deep Orbit: Cm9 colour (C G D Eb Bb); Blue Horizon: Cmaj9 (C G B D E); Ghost Station: Csus2 (C G C D).
Warehouse: Cm; Rave Organ: Cm7. Chorus and diffuse ambience are rendered into pads, not real-time reverb.
Four concurrent sample voices; samples take 412800 bytes of read-only data. Actual FM-1 memory placement,
code budget and audio performance must be confirmed by FOMA build and physical testing.
No MIDI input, sample import or Roland ROM content. Keep LOAF BREAKER on device for now.
Source-only, not a flashable firmware. Same default FOMA identity until separately configured.
GPL-3.0-only code. generate.py recreates original PCM data (Python, NumPy, SciPy); no need to run it to build.
