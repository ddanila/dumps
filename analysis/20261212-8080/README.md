# Two 8080 ROMs acquired on 12 December 2026

Treat these as separate firmware fragments. One builds a СМ6337 printer
configuration page. The other processes digits and service codes and looks
like telephone equipment. Neither contains a complete boot path at its
inferred address. All addresses below are CPU addresses in hex.

## 3cc2f3fd at 2000–3FFF

At 3C70 the firmware copies 474 bytes from 3DB7 to 6000. It reads ports
80, 86 and 85, edits the RAM copy, then stores the length at 7404.
The report begins with printer controls including ESC D, ESC P and ESC x.
Its heading at 3DC6 reads **СОСТОЯНИЕ ПЕРЕКЛЮЧАТЕЛЕЙ РЕЖИМОВ РАБОТЫ СМ6337**
(operating mode switch settings). When port 80 bit 0 is clear, the code
at 3C8D replaces three NULs at 603D with `.02`. The ROM therefore supports
both names. The physical variant cannot be read from this image alone.

The Cyrillic letters decode with ISO-8859-5. This describes the byte mapping,
not the date or exact standard used by the printer. The buffer label literally
decodes as `ОБ"№М ВХОДНОГО БУФЕРА`, evidently intended as ОБЪЁМ ВХОДНОГО
БУФЕРА. The script preserves these bytes and embedded NULs. There is also
a KOI-ordered alphabet at 2897. At 2695 the code masks B to seven bits,
subtracts 40h for characters at or above 40h and indexes this table.
For example, 41h maps to D0h (а) and 61h to B0h (А).

| Input | Effect on the printed page |
| --- | --- |
| 86 bit 0 | ИРПР-М or С2 |
| 86 bits 1–4 | 7/8 data bits, parity enable, odd/even parity, 1/2 stop bits |
| 86 bits 7–5, values 0–7 | 150, 300, 600, 1200, 2400, 4800, 9600 bit/s, blank |
| 85 bits 0–2 | 1/4 Кбайт, 2,117/2,54 mm horizontal pitch, УШ/НШ font |
| 85 bits 3–5 | Automatic line feed, automatic form feed, paper sensor |

The [СМ6337 printer description, p. 7](https://sarfti.ru/wp-content/uploads/2014/05/pavlov-v.a.-pechatayushhee-ustrojstvo-sm6337.pdf#page=7)
independently lists both interfaces. The model evidence comes from the ROM.

## 47eb955a at A000–BFFF

At B5AB the code starts an empty counted string at C69C. C683 selects
the message. Zero takes another path, 1 selects B637 and other nonzero
values select B648. Each record starts with 10h, then eight spaces and
`OCCUPIED` or `--FULL--`. BBCF appends counted strings. This establishes
that both are messages. No convincing Russian prose surfaced here.

* AB19 builds a record at C26F containing `157`, an optional `*33*` field
  and a field for `*21*`, `*24*`, `*61#` or `*61*`. The code writes
  characters individually with MVI M. AD59 queues the record when enabled.
* AEFB processes seven decimal digits, inserts a decimal point and writes
  M, I, N at descending addresses C0A1 through C09F. AF4A copies the
  buffer backwards, putting `MIN` in reading order. These clues support
  a telephone or call-duration function. The manufacturer, model and
  precise meaning of the codes remain open.
* A81F indexes 27 state pointers at A24B using C1A0. The comparison is
  `(C0A3 byte & mask) == value`. A match supplies the next state and an
  index into 26 handler slots at A281. A86F dispatches indirectly via
  C1A3. The records occupy A2B5–A435. There are 76 four-byte test slots
  and 27 two-byte fallback pairs by layout. State 25 at A420 has a zero
  count despite space for one test. The loop tests before decrementing,
  so its fallback is not guaranteed. The extracted rows describe storage,
  not proof that all paths run.

## Reproduction and limits

Run `python3 analysis/20261212-8080/inspect_roms.py` from the repository root.
Add `--scan` for candidate letter runs or `--rows` for state, value, mask,
next state, action and handler address (last field in hex). The scan checks
ASCII, ISO-8859-5, CP866, KOI8-R, Windows-1251, Mac Cyrillic and the KOI-7
upper-case range. Code produces many false positives. Short, compressed and
custom glyph strings can be missed.

The script checks image CRCs, executes the report builder through the length
store with synthetic port values and prints two escaped reports. It does
not emulate a whole printer. The branch walk starts at selected routines,
handler addresses and repeated in-range CALL targets. It follows both
conditional paths and assumes calls return. It finds 708 instruction starts
in the printer and 1,503 in the second ROM. External direct targets are
0C5B, 0E16, 0F54, 17C5 and 17CC for the printer and 89C7 for the second.
Neither set points into the other ROM. The printer uses RAM around 6000
and 7400, the other uses C0xx–C7xx. This is supporting evidence only.
Data can resemble instructions, and indirect jumps, restart vectors,
bank switching and unreachable code are outside the comparison.
