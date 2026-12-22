# LA S3000XL

Extended operating system for the **Akai S3000XL**, loaded from a SCSI disk image at power-on. New record page with selectable rate and bit depth, zone assignment from a MIDI keyboard, hit detection, reverb and delay printed into samples.

<p align="center"><img src="docs/img/tour.gif" alt="A tour of the LA S3000XL screens" width="504"></p>

> **Disclaimer.** Third-party software, not made, tested or supported by Akai Professional. No warranty of any kind, no liability for damage or loss of data. Use is entirely at your own risk. Keep copies of your sounds.

## Download

| | |
|---|---|
| **[⬇ OS Patcher v2.10 (HTML)](../../releases/latest/download/LA-S3000XL-OS-Patcher.html)** | Makes the disk image from your own copy of OS 2.00, in the browser |
| **[⬇ Quick Start (PDF)](../../releases/latest/download/LA-S3000XL-Quick-Start.pdf)** | Installation and first steps |
| **[⬇ Operator's Manual v2.10 (PDF)](../../releases/latest/download/LA-S3000XL-Manual-v2.10.pdf)** | Full reference |

The Akai OS is not distributed here. Your own copy of S3000XL OS 2.00 is required: the image of a disk on which a 2.00 unit has saved its operating system, or a 512 KB ROM image.

## Install

1. **Patch.** Open `LA-S3000XL-OS-Patcher.html`, drop the file with OS 2.00 on it, save `HD50.img` (128 MB). Processing is local.
2. **Back up.** If the SD card of the ZuluSCSI already has an `HD50.img`, copy it to a computer. The new file replaces it, with all volumes in it.
3. **Copy** `HD50.img` to the root of the SD card. **Do not rename it:** the 5 is the SCSI ID, and the sampler looks for its OS at ID 5.
4. **Start.** Switch on the drive, then the sampler, without an OS floppy disk in the drive.

**Return to the factory OS:** remove `HD50.img` or disconnect the drive. The ROM in the sampler is never written.

## Functions

| | |
|---|---|
| Recording | 7.00 to 44.10 kHz; 4, 8, 12 or 16 bits; pitch 0 to +24 semitones; no preset record time; automatic names |
| Zones | Up to 64, set by playing MIDI keys along with the sound; moved to the nearest hit; editable; makes the samples and a program with each zone on its key; mono and stereo |
| Trim | Start and end move from hit to hit, switchable |
| Sample pages | Open on the sample of the edited keygroup; a MIDI key selects the sample it plays in the active program |
| Print Effect | Hall reverb and stereo delay after the Ensoniq ASR-10, four presets each, all parameters; preview; undo; no EB16 board necessary |
| Start | One blank program |

Everything else works as in OS 2.00, including file formats.

## Screens

<table>
<tr>
<td align="center"><img src="docs/img/main.png" width="260" alt="Programs after power-on"><br><sub>Programs after power-on</sub></td>
<td align="center"><img src="docs/img/record.png" width="260" alt="Record set-up: rate, bits, pitch"><br><sub>Record set-up: rate, bits, pitch</sub></td>
<td align="center"><img src="docs/img/recording.png" width="260" alt="Recording"><br><sub>Recording</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/samples.png" width="260" alt="Samples, with ZONE on F7"><br><sub>Samples, with ZONE on F7</sub></td>
<td align="center"><img src="docs/img/zone_start.png" width="260" alt="Zone page"><br><sub>Zone page</sub></td>
<td align="center"><img src="docs/img/zone_play.png" width="260" alt="Assigning zones by MIDI"><br><sub>Assigning zones by MIDI</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/zone_edit2.png" width="260" alt="Editing a zone"><br><sub>Editing a zone</sub></td>
<td align="center"><img src="docs/img/zone_make.png" width="260" alt="Making samples and program"><br><sub>Making samples and program</sub></td>
<td align="center"><img src="docs/img/trim.png" width="260" alt="Trim, hit to hit"><br><sub>Trim, hit to hit</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/print_hall.png" width="260" alt="Print Effect: hall reverb"><br><sub>Print Effect: hall reverb</sub></td>
<td align="center"><img src="docs/img/printing.png" width="260" alt="Printing"><br><sub>Printing</sub></td>
<td align="center"><img src="docs/img/print_delay.png" width="260" alt="Print Effect: delay"><br><sub>Print Effect: delay</sub></td>
</tr>
</table>

## Verification status

- Start from disk: confirmed on hardware with ROM 1.50 and a ZuluSCSI.
- Version 2.10: tested in emulation (MAME), hardware test open.
- Recording: MAME does not emulate the inputs, so it was tested with a simulated input signal only.
- Not tested: units with an EB16 board, drive emulators other than ZuluSCSI.

## Repository

| | |
|---|---|
| `LA-S3000XL-OS-Patcher.html` | Patcher, release build |
| `tools/build_patcher.py`, `tools/patcher.template.html` | Patcher generator. The output is encoded as copies from the user's own OS plus LA S3000XL data |
| `docs/manual/manual.html`, `docs/quickstart.html`, `tools/build_docs.py` | Manual and Quick Start sources, PDF build |
| `docs/img`, `tools/shots.py` | Screens |

SHA-256 of `HD50.img`: `3c6a8470abcd1d6c2e3b1408139b7b6b2bd3b492286fa0d717d05ba03abbc362`.

## Contact

Lanny C (LA). Questions and error reports: doctorbnetwork@gmail.com

Video: [youtube.com/@DoctorbNetwork](https://www.youtube.com/@DoctorbNetwork)

Akai and S3000XL are trademarks of their owner. Ensoniq and ASR-10 are trademarks of their owner. This project is not affiliated with or endorsed by them.
