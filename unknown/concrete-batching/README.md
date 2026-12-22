# Concrete batching system ROMs

Five of six loose 27256 EPROMs from one batch contain German and Estonian
screens and code for a concrete batching plant. The strongest lead is a
Dorner PDS 8 or PDS 80 controller. The exact model and board assignments
remain unknown. See the [identification and code analysis](analysis/) for
the PDS references, likely 8085 processor and address alignment issues.

See the [English translation index](analysis/english/) for the original
German and Estonian text, translations and offsets across all five images.

## Chip 1 (bf61d792.bin)

- At `0x03F3` the screen headings group silo assignments, dosing and
  chemical additives. A batch report appears at `0x054E`.
- At `0x178C` a recipe screen mixes German `KONSISTENZ` and
  `NACHBEHANDLUNG` with Estonian `BETOONISORT` (concrete type).
- The consistency controls at `0x54B8` include moisture probe readings
  and water corrections, using both `VESI` and `WASSER`.

The final non-FF byte is at `0x56CF`. The image retains the entire FF tail.

## Chip 2 (ad9c9c40.bin)

A production report at `0x526B` uses German `REZEPT` alongside Estonian
`HULK` (quantity) in cubic metres. The messages at `0x5DBF` and `0x5DFF`
refer to cement from a recipe and an overloaded vehicle. A delivery
note at `0x5F2E` records whether plasticizer was added on site or at
the plant.

## Chip 3 (fe1adebf.bin)

The mixer screen at `0x01E0` reads `M I K S E R     O F F`. The four
labels that follow are `W1 LISAAINE`, `W2 ZEMENT`, `W3 VESI` and
`W4  KEEMIA`. The headings at `0x059E` and `0x0622` pair `REZEPT`
with `HULK`, as in chip 2's production report. The last non-FF byte
is at `0x7E75`.

## Chip 4 (0e94bff4.bin)

This appears to be a variant of chip 1. The images differ at 581 offsets
from `0x035B` through `0x568E`. At 577 of those offsets both bytes are
printable ASCII. The exceptions are `0x19B4–0x19B5` and `0x1EAC–0x1EAD`.
Both images have the same FF tail beginning at `0x56D0`.

The language changes go both ways. Where chip 1 has `BETOONISORT`,
chip 4 has `BETONSORTE`. Near `0x1CA9`, chip 1 uses `ZEILE` for six
numbered rows and chip 4 uses `RIDA`. The revision order is unknown.

## Chip 5 (0336a5d9.bin)

All 108 byte differences from chip 4 are German labels in place of
Estonian ones. The 20 occurrences of `RIDA ` become `ZEILE`, accounting
for 100 bytes. The other eight differences are in the date and time
fields at `0x40D7` (`KUUP::` versus `DATUM:`) and `0x40E9` (`AEG` versus
`ZEIT`). Chip 5 differs from chip 1 at 609 offsets.

## Comparison

No match surfaced in the local MAME source and software lists or web
searches for the image hashes and distinctive text.

## Acquisition

On 2026-12-22 the owner described chip 1 as a 27256 of unknown origin.
An initial MiniPro ID query with the M27256 profile returned `0x208D`
(expected `0x8904`), which MiniPro mapped to M27C256B. Both T48 reads
used `M27C256B@DIP28 -x -z` with ID checking disabled. Both passed
the pin test and returned identical 32 KiB images. The reader warned
that T48 support was incomplete and firmware 00.1.03 was older than
expected. The logs and session record cover the two data reads of chip 1.

The owner also identified chip 2 as a 27256. Two initial contact tests
failed on pins 1, 5, 8, 12 and 16. After reseating, both pin tests passed
and two reads with `M27256@DIP28 -x -z` matched byte for byte. The same
T48 firmware warnings appeared. Files prefixed with `chip2-` document
the successful reads. No electronic ID was requested for chip 2.

The owner identified chip 3 as another 27256 from the same batch.
Two initial contact tests failed on pins 5 and 12. After reseating,
both pin tests passed and the T48 returned two identical 32 KiB images
using `M27256@DIP28 -x -z` with ID probing disabled. The same firmware
warnings appeared. The successful reads are in `evidence/chip3-*`.

The owner identified chip 4 as a 27256 from the same batch. Both
T48 reads with `M27256@DIP28 -x -z` passed the pin test and returned
identical 32 KiB images. ID probing was disabled. The same firmware
warnings appeared. See `evidence/chip4-*` for both reads.

The owner identified chip 5 as another 27256 from the same batch.
Contact tests failed twice on pin 5 and twice on pin 8 after reseating.
The next four reads passed contact tests but disagreed on data bit D4.
Those captures remain in local sessions. After another reseat, both T48
reads with `M27256@DIP28 -x -z` passed contact tests and matched byte
for byte. The same firmware warnings appeared. The archived image is
an unmodified copy of the first matching read. See `evidence/chip5-*`.

The owner reported corrosion on the legs of chips with contact problems.
Chip 6 from the same batch appears blank. Three T48 reads with
`M27256@DIP28` before cleaning and three after cleaning and reseating
returned only FF. Three additional reads with `M27C256B@DIP28` gave the
same result. All nine pin tests passed with ID probing disabled. This
does not rule out a chip fault. The 32 KiB captures and logs remain in
local sessions listed in the manifest.
