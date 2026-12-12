# TVGA Low — Trident VGA BIOS

The 16 KiB EPROM labeled **TVGA Low** appears to contain the even bytes
of a 32 KiB Trident VGA option ROM. The card model and BIOS revision remain
unknown. The high-byte companion is needed to reconstruct the BIOS and
check its checksum.

## Identification

The first two bytes, `55 40`, fit offsets 0 and 2 of a `55 AA 40`
option ROM header. The value 40h specifies 64 blocks of 512 bytes.
Alternating letters of the Trident Microsystems copyright line survive
at offset 0029h.

No exact match was found in the [86Box ROM collection](https://github.com/86Box/roms/tree/9c5bd18ffca82cefae0d9f7b9adf55d6b766448c).
The comparison searched for the full capture in each file and in its
even and odd byte streams.

## Acquisition

On 2026-12-12 the owner identified chip 8 as a 27128 marked TVGA Low.
MiniPro used the T48 with the 27128@DIP28 profile, pin checks enabled
and chip ID checks skipped. Both contact checks passed and both 16,384-byte
reads matched byte for byte. The two 8 KiB halves differ.
