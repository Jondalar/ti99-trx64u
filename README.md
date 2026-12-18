# TI-99/4A for TRX64U-MultiCore

TI-99/4A core for the "TRX64U-MultiCore" host by Alex Damhuis (Jondalar) on the C64 Ultimate / U64 Elite II, ported from
[zeldin/Mega99](https://github.com/zeldin/Mega99) (LGPL-3.0) by OldMan2525. Design notes: [`cores/ti99/README.md`](cores/ti99/README.md).

From host 0.3.3 the TI-99/4A lives here, as a **large core** with its own app (Jondalar/TRX64U-MultiCore#372); MultiCore's DFX TI-99/4A
(0.3.0 to 0.3.3) is retired. **Status: experimental.**

## Install
Download `ti99.cor` from the [Releases](../../releases/latest) page and copy it to the stick's cores folder, in place of any earlier TI-99/4A
test build. Host 0.3.3 or later.

## ROMs (not included)
No ROM is in this repository or in the `.cor`. Put your own in `/cores/ti99/roms/` on the stick, with the names of MAME's sets:

| File | Size | Needed for |
|---|---|---|
| `994a_rom_hb.u610`, `994a_rom_lb.u611` | 4 KB each | the console (required) |
| `994a_grom0.u500`, `994a_grom1.u501`, `994a_grom2.u502` | 6 KB each | the console (required) |
| `fdc_dsr.u26`, `fdc_dsr.u27` (MAME set `ti99_fdc`) | 4 KB each | disks (optional; without them DSK1-3 don't exist) |

## What it does
- Cartridges `.rpk` (MAME), `.m99` (MiSTer) and `.bin` sets, up to 2 MB of ROM (FinalGROM-sized images), kept in DDR2 behind a 4 KB cache.
- Disk drives DSK1-DSK3: V9T9 `.dsk` images (90-360 KB), read and write; "Create blank TI disk".
- Cassette CS1: plays `.tap` and `.wav`; `SAVE CS1` is recorded and "Tape: Save recording" writes a `.tap`.
- Video system setting: NTSC (60 Hz, default) or PAL (50 Hz) on HDMI; the A/V port's menu is 60 Hz either way.
- Joysticks: the C64U's two DB9 ports and USB pads (Xbox-style; "Pad map", "Map buttons" in the Input tab).

Known limits: cartridges over 2 MB are refused; no GROM-emulating boards (`gromemu`), nothing written back to a cartridge's flash; no F18A;
"CPU speed: Fast" breaks tape loading and saving.

## Building
This repository is an overlay, not a full checkout. You need a [TRX64U-MultiCore](https://github.com/Jondalar/TRX64U-MultiCore) checkout at tag
`v0.3.3` and the host's build tools (Vivado 2024.1), then, from the root of that checkout:

```
cp -r <this repo>/cores/ti99 cores/                 # the core, its own app (cores/ti99/app) and its large-core build (cores/ti99/mono)
python3 cores/ti99/tools/register_ti99.py           # turns v0.3.3's DFX TI-99/4A into this large core; idempotent
cores/ti99/mono/build.sh                            # bitstream (see its header for --pack-cor and the .cor)
```
`cores/ti99/mono/host/` is a copy of the host's large-core files (`cores/vc20/mono/host` of v0.3.2, unchanged in v0.3.3; see its `FROM`);
it keeps the host's terms.

## Versioning
Tag `vX.Y.Z` = built and tested against host `X.Y.Z`.

## Credits and licence
See [PROVENANCE.md](PROVENANCE.md) and [NOTICE](cores/ti99/rtl/NOTICE) (upstream URL and commit, changes, sha256 of every vendored file).
The machine (`cores/ti99/rtl/src`) is zeldin's Mega99 under LGPL-3.0 (`cores/ti99/rtl/src/LICENSE-Mega99.txt`). The rest of the repository
(the port, its app, the copy of the host's large-core files) is GPL-3.0-or-later ([LICENSE](LICENSE)), the host project's terms.
No ROM is part of this repository: rights holders who see a problem with any part listed here, please contact us and we remove it.
