# ROSS FADER // RAVE 93
### JUNGLE TECHNOLOGY

![RAVE 93 128-step sequencer](docs/card.png)

**The sound of the underground.**

An independent hybrid jungle, hardcore and rave synthesiser for the M-VAVE FM-1, inspired by the early 1990s. Atmospheric pads, analogue-style chords, rave stabs and deep bass.

[Play in the browser](https://rossfader93.github.io/rave93/#emulator) · [Firmware releases](https://github.com/RossFader93/rave93/releases) · [User manual (PDF)](web/rave93-user-manual.pdf)

## Version 1.2.0 — hardware-tested public beta

- 160 factory presets across six sound banks; all existing v1.1.2 sounds retained.
- Stereo sample-based pads with smooth crossfade sustain; vintage-style rave stabs.
- Four-oscillator analogue-inspired synthesis, Reese, sub and acid bass.
- Four shared voices, envelopes, resonant filtering, stereo delay and modulation.
- Two-track sequencer: selectable 16–128 steps, four 32-step editing pages.
- Swing, step accents, note gates, probability, per-step cutoff locks and track mutes.
- Eight saved pattern slots; tone memory; legacy 32-step pattern migration.
- Aqua and pink interface and original Ross Fader branding.

| Bank | Category | Presets |
|---|---|---:|
| A | Atmospheres | 32 |
| B | Rave Stabs | 32 |
| C | Motion Pads | 32 |
| D | Motion Stabs | 32 |
| E | Analog Live | 16 |
| F | Bass Live | 16 |

[Sound library and provenance](SOUND_LIBRARY.md) · [Technical release notes and SHA-256](RELEASE_NOTES.md)

## Installation

Use Chrome or Edge and connect the FM-1 directly with a USB **data** cable. Close other MIDI apps. Back up your saved work and keep a known-good recovery file; the browser installer is not a flash backup tool. Firmware changes may overwrite settings. On the [Install tab](https://rossfader93.github.io/rave93/#install), use Check to identify the device, then install the selected RAVE 93 release. Wait for verification and restart; check for **FM-1_432**.

For a local installer, run `fm1.cmd dev` on Windows or `./fm1 dev` on macOS/Linux with the FOMA Docker toolchain.

## Sequencer quick start

Press SEQ. PLAY starts/stops. Press SEL to jump among the four 32-step pages; SELECT encoder moves by one step. ALGORITHM selects track A/B and PRESETS chooses its sound. Press a key to enter a note at the cursor. REC toggles a step; FX clears it. K1 tempo, K2 note, K3 gate, K4 accent. LFO opens Step FX. GLO opens Live Mix: K4 selects length (16–128); K1 swing; K2/K3 mutes. Stop playing and let notes fade before using SAVE: SELECT chooses slot 1–8, REC stores and FX recalls. Shortening a pattern hides its later steps, not deleting them.

## Recovery and compatibility

[Rescue tab](https://rossfader93.github.io/rave93/#rescue). Download the exact [M-VAVE official V15 recovery file](https://github.com/m-vave/fm1_open/blob/main/sdk/firmware/FM-1_015.fwsc) using **Download raw file**. The general manufacturer's download may now offer V16 instead. The rescue page accepts only the checked V15 package. Verify FM-1_015 after installation.

If a direct V15 restore refuses the package before writing, check that RAVE 93 is still running. Do not bypass verification. A tested alternative is to install [Felucca v1.8.5](https://github.com/hugelton/Felucca/releases/tag/v1.8.5) using the Another firmware file section, verify FM-1_918, then restore the checked V15 package. Direct V15 restore initially refused on the developer's unit but subsequently succeeded after this route. RAVE 93 installed directly from both V15 and Felucca. Switching firmware may erase project data.

If the device will not start, hold OCT- during power-on to enter FOMA USB RESCUE, if supported by the installed firmware. If an install was interrupted, finish it with the exact intended verified package. If USB rescue does not respond, see the [FM-1-transporter](https://github.com/kurogedelic/FM-1-transporter) and the Rescue tab. Deliberate interrupted-write recovery has not been physically tested for this build.

Only the original flash variant was physically tested; the newer flash chip ID 0xB36014 is accepted in app and loader source, but newer hardware is not physically verified. The v1.2 settings format can read valid older patterns and retains their 32-step length; saving new-format settings makes them unreadable by older firmware. Migration from old hardware settings has not been independently tested. Do not downgrade with irreplaceable settings unbacked-up.

## Development and credits

Built on [FOMA](https://github.com/konsumer/foma), developed by David Konsumer; see [FOMA development instructions](FOMA-README.md). Credits to Felucca (Leo Kuroshita / Hügelton Instruments), SLOOP, Dinghy, X0X and their upstream contributors. RAVE 93 creative direction, sound design and branding by Ross Fader; AI-assisted programming using ChatGPT.

GPL-3.0-only. See [LICENSE](LICENSE), [LICENSING.md](LICENSING.md) and upstream notices. No warranty. M-VAVE, FM-1, Roland and Moog are trademarks of their respective owners. This independent project is not endorsed by them. Artist artwork and branding are subject to their own rights.

[Ross Fader Music — YouTube](https://www.youtube.com/@RossFaderMusic) · [Buy music — Kniteforce Revolution](https://kniteforcerevolution.com/store)
