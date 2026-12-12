# Unidentified 2716 firmware (9f8dd6f0)

This 2 KiB image appears to contain Motorola 6800-family code. The originating
device is unknown. The sequence `BD 70 06` occurs 71 times and decodes as
a subroutine call to 7006h on the 6800. Several instances are followed by
`97 xx`, a store of accumulator A to a direct address. The final 609 bytes
are all 7Eh.

## Acquisition

The owner identified chip 6 as a 2716 on 2026-12-12. The T48 used the
standard single-supply, read-only t48-2716-read profile with explicit pin
control. Both contact checks passed, the two full reads matched byte for
byte, and the reader reported that it reset the pin drivers.
