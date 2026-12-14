# RAVE 93 — Sound source addendum

Recovered development material for v1.1.2 (14 December 2026).

This directory preserves the historical algorithmic synthesis scripts available in the original development archives. The v0.2 and v0.3 generators use NumPy/SciPy; the v0.4 script generates analogue-style stabs. They are archived as originally supplied and are not a one-command build of v1.1.2. Their original relative paths, intermediate files and dependency versions may need reconstruction. The historical v0.6 C source is stored as `main.c.txt` to avoid accidentally compiling it alongside the current instrument. The current firmware is built from the repository's `src/main.c`.

## Exact current PCM export

From the repository root, run `python sound-source/export_pcm.py` (Python 3, standard library only). The script extracts the 20 stored source waveforms from current `src/main.c` into editable 16-bit WAV files and writes a manifest of raw PCM checksums. The 12 stereo pads use the firmware lookup table at 9 kHz; the eight mono stabs are decoded losslessly at 16 kHz. This exports the stored sample values, not the rendered instrument performance or pre-quantisation originals. Live synthesis, preset recipes, interpolation, crossfades, effects and sequencer remain in the current C source.

The exporter was checked against the supplied v1.1.2 source archive: all 12 encoded pad arrays and their lookup table equal the archived v0.6 data; all eight decoded stabs equal the v0.6 signed 16-bit arrays.

## Known gap

The exact offline v0.6 processing/regeneration script and any intermediate pre-quantisation masters have not been recovered. Historical README describes the pad resampling/quantisation and new stab render. The available scripts and exporter improve provenance and editability but do not establish a fully reproducible generation chain or certify complete GPL corresponding source. If original missing materials are recovered, include them. Preserve upstream licence notices; verify rights and applicable licensing before public distribution.
