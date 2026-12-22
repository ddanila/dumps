# Concrete batching system display data

This loose EPROM contains German and Estonian menu text for what appears
to be a concrete batching plant. The manufacturer and model are unknown.

## Contents

- At `0x03F3` the screen headings group silo assignments, dosing and
  chemical additives. A batch report appears at `0x054E`.
- At `0x178C` a recipe screen mixes German `KONSISTENZ` and
  `NACHBEHANDLUNG` with Estonian `BETOONISORT` (concrete type).
- The consistency controls at `0x54B8` include moisture probe readings
  and water corrections, using both `VESI` and `WASSER`.

The final non-FF byte is at `0x56CF`. The image retains the entire FF tail.
No match surfaced in the local MAME source and software lists or web
searches for the image hashes and distinctive text.

## Acquisition

On 2026-12-22 the owner described chip 1 as a 27256 of unknown origin.
An initial MiniPro ID query with the M27256 profile returned `0x208D`
(expected `0x8904`), which MiniPro mapped to M27C256B. Both T48 reads
used `M27C256B@DIP28 -x -z` with ID checking disabled. Both passed
the pin test and returned identical 32 KiB images. The reader warned
that T48 support was incomplete and firmware 00.1.03 was older than
expected. The logs and session record cover the two data reads.
