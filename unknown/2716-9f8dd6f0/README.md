# Unidentified 2716 firmware (9f8dd6f0)

This 2 KiB image appears to contain Motorola 6800-family code. The originating
device is unknown. The sequence `BD 70 06` occurs 71 times and decodes as
a subroutine call to 7006h on the 6800. Several instances are followed by
`97 xx`, a store of accumulator A to a direct address. The final 609 bytes
are all 7Eh.

## Control logic

[Equation reconstruction](analysis/) pairs 50 of the 64 direct stores
across two control paths. Calls to 7012h appear to use feedback bytes
ECh–FCh, possibly timers.

Starting at file offset 0021h, 695 consecutive 6800 instructions decode
through 059Fh with no local branches. The final store uses 7Eh as its
operand, leaving 608 more copies of 7Eh. The load address is unknown.

The code calls just five addresses. Every call to 7012h has an immediate
B argument, covering 0 through 16 exactly once. Calls to 700Ch use 0–3.
Four blocks following calls to 700Fh combine direct-page bytes in pairs.

| Block offset | B at 700Fh | First range | Second range | Result |
| --- | --- | --- | --- | --- |
| 014A | 00 | 57–5E | C4–CB | 8D |
| 01B0 | 08 | 57–5E | CC–D3 | 8E |
| 024D | 10 | 4F–56 | D4–DB | 8B |
| 02EA | 18 | 4F–56 | DC–E3 | 8C |

Each block ANDs eight pairs, pushes seven intermediate values and calls
7006h seven times. This looks like generated Boolean control logic, possibly
a PLC application. The helper bodies are missing, so the combining operation
and physical I/O assignments remain unknown.

[Reproduce the byte checks](../../analysis/20261212-other/check.py).

## Acquisition

The owner identified chip 6 as a 2716 on 2026-12-12. The T48 used the
standard single-supply, read-only t48-2716-read profile with explicit pin
control. Both contact checks passed, the two full reads matched byte for
byte, and the reader reported that it reset the pin drivers.
