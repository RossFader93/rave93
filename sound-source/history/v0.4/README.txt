JUNGLE ROM-1 v0.4 — ANALOG CHORDS / SEQ
Experimental FOMA source, not flashable firmware.

INSTALL: back up your v0.3 src/main.c outside src. Copy this archive's src/main.c into FOMA/src, replacing the file. Keep .\fm1.cmd dev running, check the compiler output, then Ctrl+F5 at http://localhost:8000. Test in browser before flashing. No other files needed.

SOUND: all twelve v0.3 pad samples retained byte-for-byte (stereo IMA ADPCM). Eight new original mono 16-bit 16 kHz PCM stabs rendered from four oscillators, nonlinear four-pole resonant filter, pitch/drift/PWM and amplitude envelopes. The Matriarch-like signal path is rendered offline, not a real-time Matriarch emulation. Four shared sample voices. Lower mix gain, soft output limiting, decaying tails on stolen voices, optimized interpolation/cache lookup, per-voice effects send, and end fades. Stereo cross-delay on playback.

HOME: PRESETS selects any of 20 sounds; K1 cutoff, K2 attack, K3 release, K4 space; OCT changes live keyboard octave. PLAY starts/stops the sequence from step 1. SEQ opens/closes editor.
SEQ: 32 sixteenth-note steps (two bars), independent pad and stab tracks. SELECT selects step; ALGORITHM switches track; PRESETS selects sound for that track; K1 BPM (60–220), K2 MIDI note (also enables selected step), K3 gate (1–32 sixteenths), keyboard enters a note at selected step; REC toggles on/rest; FX clears step; HOME returns to live playing. OCT affects entered keyboard note. Track sound settings use preset defaults; home knobs affect live sound only. Demo pattern loads at boot. Patterns are RAM-only; no save/load, external MIDI sync, swing, or live record yet. No automatic step advance.

TESTING: all 20 presets rendered nonzero audio; host C compilation with warnings as errors and undefined-behavior sanitizer. Tested sequence clock, start/stop, step entry, track/preset selection, dense retrigger stress. Actual ARM/WASM compilation, real-time performance, UI and subjective sound not tested here. ROM sample bank 501904 bytes (~490 KiB). FOMA overhead must be checked in local build. Crackling may still occur due to compressed pad source, device/emulator performance or audio configuration. Keep existing working firmware until verified.

Source GPL-3.0-only, original generated sound samples. make_matriarch.py is the offline stab renderer; it references the prior v0.3 source-generation workspace, and is included for reference, not required for building main.c.
