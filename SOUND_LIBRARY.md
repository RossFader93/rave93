# ROSS FADER // RAVE 93
## Sound library and provenance

RAVE 93 v1.2.0 Hybrid retains the 160 factory presets from v1.1.2:

- 64 atmospheric and motion pad presets
- 64 rave and motion stab presets
- 16 live analogue synthesis presets
- 16 live bass synthesis presets

The sample-based presets share 20 synthesised PCM sound sources: 12 stereo pads and eight mono stabs. The reviewed development sources use original algorithmic sound generation, oscillators, filtering, modulation, chord voicing and digital signal processing rather than imported commercial ROM samples. The hosted audio demonstration was rendered from the firmware sound engine.

See [sound-source](sound-source/) for preserved generation history and the PCM exporter. The current PCM tables are embedded in `src/main.c`; the historical generator archive is not a claim that every historical generation process can be reproduced exactly. The firmware source is GPL-3.0-only; original upstream licences and copyright notices remain applicable.

The sound library is inspired by the aesthetics of early 1990s jungle, hardcore, rave and analogue synthesis. References to other instruments and artists describe creative influences only and do not imply affiliation or endorsement.

Sound design and creative direction: Ross Fader.

[Ross Fader Music](https://www.youtube.com/@RossFaderMusic) · [Kniteforce Revolution](https://kniteforcerevolution.com/store)
