# Unidentified 8080-compatible firmware (47eb955a)

This 8 KiB 8080-compatible image contains a state machine, service codes
and the messages `OCCUPIED` and `--FULL--`. Telephone equipment is plausible.
See the [dispatcher and message analysis](../../analysis/20261212-8080/).

The first 587 bytes are FF. The table includes A87Dh and A881h, which
correspond to adjacent routines at offsets 087Dh and 0881h if the image
starts at A000h. The first routine calls A6B2h and returns.

## Acquisition

The owner identified the second chip on 2026-12-12 as a 2764. Two T48
reads using MiniPro's 2764@DIP28 profile with ID checks skipped (-x)
completed successfully and matched byte for byte. MiniPro reported older
programmer firmware. The full image includes the leading FF bytes.
