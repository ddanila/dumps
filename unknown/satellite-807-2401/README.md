# Satellite receiver firmware with part number 807-2401

This 64 KiB image appears to be firmware for a satellite receiver with
MAC decoding and pay-per-view controls. The manufacturer and model are unknown.

## Identification

The text at 0xC5E0 reads `Part Number     807-2401`, followed by a bit
error rate label. Menu strings include CASS Control (0x4A12), MAC Install
Menu (0xCCB8), and Satellite (0xD882). Tuning and external decoder options
appear in English and Scandinavian languages.

The last six bytes decode as 6502-family vectors E300h, F1DAh and F400h.
The reset target at F1DAh begins with `CLD; LDX #$FF; TXS` and includes
loops that clear pages of RAM.

## Acquisition

The owner identified chip 7 as a 27512 on 2026-12-12. MiniPro used the
T48 with the 27512@DIP28 profile, pin checks enabled and ID checks skipped.
Both pin checks passed and the two complete reads matched byte for byte.
All eight 8 KiB blocks have distinct CRC32 values.
