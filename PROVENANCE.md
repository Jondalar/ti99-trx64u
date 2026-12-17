# Provenance

| Part | From | Terms |
|---|---|---|
| `cores/ti99/rtl/src` | [zeldin/Mega99](https://github.com/zeldin/Mega99) commit `82ce2157f62688eb0cd58332b52eba0eeed77538`; changes in `cores/ti99/rtl/mega99-trims.patch`, per-file sha256 in `cores/ti99/rtl/NOTICE` | LGPL-3.0 |
| `cores/ti99` (rtl/trx, app, sim, mono, tools, layer2) | the TI-99/4A port by OldMan2525 in his fork of TRX64U-MultiCore, branch `ti99-peripherals` commit `aad4aecb` (test build 5), moved onto host tag `v0.3.3` (`4bcf94c0`) | GPL-3.0-or-later |
| `cores/ti99/mono/host` | TRX64U-MultiCore `cores/vc20/mono/host` (release v0.3.2, identical in v0.3.3), edits listed in its `FROM` | GPL-3.0-or-later (host project) |

Changes for v0.3.3: `cores/ti99/tools/register_ti99.py` (registers the large core in a v0.3.3 tree); the app's unit tests merged with v0.3.3's
(Power cycle / Power off in F8, T305) and their goldens regenerated; `mono/core.toml` version 0.3.3.
