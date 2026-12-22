# A likely Dorner PDS concrete batching controller

The five nonblank EPROMs contain operator screens, production reports
and controller code. The best lead is the **Dorner Electronic PDS 8 or
PDS 80 family**. The batching application is clear. The particular
manufacturer, model, customer and installation are still unconfirmed.

## Identification

Chips 1, 4 and 5 all say `DATENUEBERTRAGUNG ZU ANDEREM PDS` at
`0x0A95`, meaning “data transfer to another PDS”. This identifies PDS
as a peer system in the operator interface. It is one clue repeated
across variants of the same screen table. None of the five images
contains the ASCII name Dorner in any letter case.

[Betonwerk Zams](https://www.tb-zams.at/unternehmen/uber-uns/)
records installing a Dorner PDS 8 in 1989. A
[Dorner case study](https://www.yumpu.com/de/document/view/115545/dorner-electronic)
documents a PDS 80 at a concrete producer. A
[history of the PDS console](https://kbd.news/Dorner-PDS-320-1212.html)
associates the earlier PDS 8 and 80 with Intel processors and dates the
PDS 320 to 1992. These are comparison systems. No evidence connects
the loose chips to either named plant.

The final three bytes of each eight-byte header have a plausible
packed-decimal day/month/year interpretation. No calendar routine has
been shown to read these fields, so they cannot establish release dates.

| Chip | CRC32 | Bytes at 5–7 | Possible date | Evidence for role |
|---|---|---|---|---|
| 1 | BF61D792 | 06 12 89 | 1989-12-06 | Recipes, silos, moisture correction |
| 2 | AD9C9C40 | 08 06 91 | 1991-06-08 | Program code, production reports, order handling, truck loading and disk messages |
| 3 | FE1ADEBF | 23 03 91 | 1991-03-23 | Reset and interrupt vectors, mixer status, water and cement weighing |
| 4 | 0E94BFF4 | 06 12 89 | 1989-12-06 | Variant of chip 1, 581 bytes different |
| 5 | 0336A5D9 | 06 12 89 | 1989-12-06 | Variant of chip 4, 108 bytes different |

The screen variants suggest partial Estonian localization. All differences
between 4 and 5 reduce to 20 row labels and the date and time labels.
Even chip 5 retains Estonian `NIMETUS` and `HULK`. The images do not tell
us which was edited first. Three alternative copies of the same screens
make it unsafe to assume all five chips were installed simultaneously.

## Processor and address alignment

Chip 3 starts with `F3 C3 B3 0D` (disable interrupts and jump to
`0x0DB3`). It has vectors at `0x0024`, `0x002C`, `0x0034` and `0x003C`,
matching [8085 TRAP and RST 5.5, 6.5 and 7.5](https://76h.org/MCS-80/Intel8085.pdf#page=35).
At file offset `0x0B59` the bytes `20 17 DA 58 0B` fit an 8085
RIM, RAL, JC loop polling the serial input bit. The SIM instruction
at `0x0B6A` follows a mask update. This combination strongly favors
an 8085-compatible CPU. Chip 2 contains 8080-family code, but its
exact CPU and relationship to chip 3 are unknown.

There is an important alignment problem. Chip 3's reset jump would
land on a RET in a flat mapping. One byte later, at file offset
`0x0DB4`, a routine clears 256 bytes at `0x7000`, writes to port
`0x3A` and sets SP to `0x7040`. The same one-byte adjustment makes
the loop at `0x0B59` branch to its own RIM instruction. It also makes
the RST 7.5 jump to `0x0B9F` reach PUSH PSW at file offset `0x0BA0`
instead of RET. The vector table itself is already aligned.

For chip 2, the conditional jump at file offset `0x3027` targets
`0x503B`, which corresponds to DI at `0x303B` with a base of
`0x2000`. Later, a jump to `0x8080` begins at `0x5FFE`, two bytes
before the expected start of the next block. The image ends in two FF
bytes. Local branches in that region favor the same two-byte shift.

The following test counts candidate branch and call targets preceded
by a return or three-byte control transfer. It scans bytes, so operands
and data can contribute false positives. For each range it tries
file offset = target − base + adjustment, from −8 to +8 bytes.

| Chip | File range | Base | Candidates | Hits at zero | Best adjustment | Hits |
|---|---|---|---:|---:|---:|---:|
| 3 | 0B41–442F | 0000 | 1595 | 131 | +1 | 1073 |
| 2 | 0C00–2B7F | 2000 | 807 | 605 | 0 | 605 |
| 2 | 3000–4F6D | 2000 | 689 | 482 | 0 | 482 |
| 2 | 6000–77FF | 2000 | 467 | 1 | −2 | 249 |

These are local alignment estimates. The cause and exact boundaries
remain unknown. Repeat reads establish what was on the EPROMs.
They cannot establish that the code boots. No bytes have been moved.

## Public matches and reproduction

On 2026-12-22, MAME 0.285 returned NO MATCH for all five images.
The script also found no CRC32 or SHA-1 matches in MAME source and
software lists at commit `5c9b7aa55b298439941e8f75a07c685d2f5bd73c`.
It tests raw bytes, trailing FF or zero removal, even and odd lanes,
doubling and padding to 64 KiB with FF or zero.

Web searches for the hashes, distinctive strings and Dorner PDS
firmware found documentation but no comparable ROM set. Internet
Archive metadata searches for the five SHA-1 values and for Dorner
PDS firmware returned no items. Metadata searches cannot inspect
every file in archived collections. Public uniqueness is unproven.

From the set directory run the following commands. The MAME checkout
argument is optional and uses the checkout's committed HEAD.

```sh
python3 analysis/check.py /path/to/mame
mame -romident .
```

The script verifies the archived images, compares every pair, prints
the header fields and a sample of 66-byte display rows, and calculates
the alignment scores. It writes no files.
