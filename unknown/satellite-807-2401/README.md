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

## Menu records and startup

Six access-menu blocks spaced 03E9h bytes apart start at 49E4h (English),
4DCDh (Swedish), 51B6h (Danish), 559Fh (Norwegian), 5988h (German) and
5D71h (French). Each opens with three 15-character fields. The separate
language list includes Estonian and Russian. A pointer at 97AEh leads to
the ASCII word `Russian` at 9A0Fh. This does not establish a Russian UI.

Reset jumps to 83C7h. After CLI the code repeatedly calls EFEDh with
two inline bytes, initially 2F B0. The helper pulls the return address,
adds two, pushes the adjusted address and reads the intervening word
through zero page. Its PHX at F001h and LDA ($00) at F029h point to
a **65C02-compatible** CPU. There are 1,217 raw occurrences of the JSR
EFEDh signature. A disassembler should skip the inline word at confirmed
calls. The raw count may include data.

[Reproduce the byte checks](../../analysis/20261212-other/check.py).

## Acquisition

The owner identified chip 7 as a 27512 on 2026-12-12. MiniPro used the
T48 with the 27512@DIP28 profile, pin checks enabled and ID checks skipped.
Both pin checks passed and the two complete reads matched byte for byte.
All eight 8 KiB blocks have distinct CRC32 values.
