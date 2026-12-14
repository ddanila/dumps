# Trident TVGA BIOS C2.1

The complete 32 KiB VGA option ROM identifies itself as `TRIDENT TVGA BIOS C2.1`.
It carries the date string `12/03/90` and copyright notices for Trident
Microsystems and Quadtel. The exact card model is unknown.

## Images

Use [tvga.bin](tvga.bin) for the combined BIOS. The original EPROM images
are [TVGA Low](tvga-low.bin) and [TVGA High](tvga-high.bin). Low supplies
even offsets and High supplies odd offsets, starting at offset zero.

The header begins with `55 AA 40`, specifying 64 blocks of 512 bytes.
The byte sum over the declared 32 KiB is zero modulo 256. The combined
CRC32 is `A12308DD`.

## Initialization and fonts

The entry at 0003h jumps to 004Dh and then 10C5h. The initializer saves
registers, compares CS with C000h and E000h and skips three writes to
CS-relative locations for either segment. The font selector at 1852h–1886h
loads BX with offsets 48F0h, 50F0h or 6000h. These point to 256-glyph
8×8, 8×14 and 8×16 bitmap fonts respectively. The banner begins at 785Bh.
The header also contains `740007zx` at 0005h. Its meaning is unresolved.

[Reproduce the byte checks](../../analysis/20261212-other/check.py).

## Acquisition

On 2026-12-12 the owner identified chips 8 and 9 as 27128 EPROMs,
TVGA Low and TVGA High respectively. MiniPro used the T48 with the
27128@DIP28 profile, pin checks enabled and chip ID checks skipped.
All four contact checks passed. Each chip produced two identical
16,384-byte reads.

Neither half nor the combined image matched the raw or alternating byte
streams searched in the [86Box ROM collection](https://github.com/86Box/roms/tree/9c5bd18ffca82cefae0d9f7b9adf55d6b766448c).
