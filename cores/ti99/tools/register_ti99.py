#!/usr/bin/env python3
"""Turns the TI-99/4A of a TRX64U-MultiCore 0.3.3 tree (tag v0.3.3, 4bcf94c0; there a DFX core, T280) into the LARGE core of this overlay
(Jondalar/TRX64U-MultiCore#372: the TI-99/4A goes back to its author as a large core in its own repository; the large-core form is T284, issue #321).
Run from the root of the tree the overlay was copied into:  python3 cores/ti99/tools/register_ti99.py
Idempotent: an edit already made is skipped; otherwise it must match exactly once (else the script stops naming the file and the text, and writes nothing).
The TI-99/4A is already registered in v0.3.3 (check_core_id, logos, release notes, LICENSING, PROVENANCE, manual): those rows stay. Edits:
  1. remove cores/ti99/core.toml (the DFX descriptor; the overlay's cp -r cannot delete it): cores/ti99/mono/core.toml is the core's only
     descriptor (delivery cfw, lane large-ti99). cores/ti99/core_sources.tcl stays (build_mono.tcl and tests/rtl_check read it).
  2. host/layers.txt   ignore: cores/ti99/sim -> cores/ti99 (a large core is in no layer key, as cores/vc20)
  3. ci/sims.lane      the benches ti99 and ti99_core: core:ti99 -> large:ti99; the new benches ti99_reset and ti99_cartcore in
     ci/sims.lane, ci/sims.txt and ci/sims.deps
  4. host/app/lib/romreq_table.inc   the disk controller's two DSR ROMs (optional), the rows the core's app makes (ti99_romreq unit)
cores/ti99/mono/host is a copy of cores/vc20/mono/host of v0.3.2 (= v0.3.3, unchanged): see its FROM."""
import os
import sys

ME = "register_ti99"
PENDING = {}
REMOVE = []


def cur(path):
    if path in PENDING:
        return PENDING[path]
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def sub(path, old, new):
    t = cur(path)
    if new in t:
        return
    if t.count(old) != 1:
        sys.exit("%s: %s: %r matched %d times (want 1)" % (ME, path, old, t.count(old)))
    PENDING[path] = t.replace(old, new)


if not os.path.isfile("tools/core_toml.py") or not os.path.isfile("host/layers.txt"):
    sys.exit("%s: run from the root of the TRX64U-MultiCore tree (v0.3.3)" % ME)
for p in ("cores/ti99/mono/core.toml", "cores/ti99/mono/build_mono.tcl", "cores/ti99/mono/host/FROM", "cores/ti99/app/sdk.toml",
          "cores/ti99/layer2_ti99.v", "cores/ti99/rtl/trx/ti99_crom_cache.v"):
    if not os.path.isfile(p):
        sys.exit("%s: missing %s (overlay not copied in?)" % (ME, p))

if os.path.exists("cores/ti99/core.toml"):
    REMOVE.append("cores/ti99/core.toml")
sub("host/layers.txt", "\ncores/ti99/sim\n", "\ncores/ti99\n")
sub("ci/sims.lane", "\nti99: core:ti99\nti99_core: core:ti99\n",
    "\nti99: large:ti99\nti99_core: large:ti99\nti99_reset: large:ti99\nti99_cartcore: large:ti99\n")
sub("ci/sims.txt", "\n1|ti99_core|300|sh cores/ti99/sim/run_core.sh\n",
    "\n1|ti99_core|300|sh cores/ti99/sim/run_core.sh\n1|ti99_reset|300|sh cores/ti99/sim/run_reset.sh\n"
    "1|ti99_cartcore|300|sh cores/ti99/sim/run_cartcore.sh\n")
sub("ci/sims.deps", "\nti99_core: cores/ti99/sim cores/ti99/rtl\n",
    "\nti99_core: cores/ti99/sim cores/ti99/rtl\nti99_reset: cores/ti99/sim cores/ti99/rtl\nti99_cartcore: cores/ti99/sim cores/ti99/rtl\n")
G2 = '    { "TI-99/4A", "ti99", "GROM 2 (BASIC)", "994a_grom2.u502|994a_grom2.bin|994a_grom2", { 6144, 0, 0 }, 1, 0 },\n'
sub("host/app/lib/romreq_table.inc", G2,
    G2 + '    { "TI-99/4A", "ti99", "Disk controller DSR (low)", "fdc_dsr.u26|fdc_dsr_u26.bin", { 4096, 0, 0 }, 0, 0 },\n'
    '    { "TI-99/4A", "ti99", "Disk controller DSR (high)", "fdc_dsr.u27|fdc_dsr_u27.bin", { 4096, 0, 0 }, 0, 0 },\n')

for p in REMOVE:
    os.remove(p)
for p in sorted(PENDING):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(PENDING[p])
done = REMOVE + sorted(PENDING)
print("changed:" if done else "no changes", *done, sep="\n  ")
