"""Rebuild the English index from the original EPROMs and reviewed translations."""
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
manifest = json.loads((ROOT / "manifest.json").read_text())
chips = manifest["details"]["chips"]
translations = {}
for line in (HERE / "translations.tsv").read_text(encoding="utf-8").splitlines():
    source, english = line.split("\t")
    assert source not in translations and english
    translations[source] = english

locations = defaultdict(lambda: defaultdict(list))
for i, chip in enumerate(chips, 1):
    if "file" not in chip:
        continue
    data = (ROOT / chip["file"]).read_bytes()
    item = next(r for r in manifest["images"] if r["file"] == chip["file"])
    assert hashlib.sha256(data).hexdigest() == item["sha256"]
    for match in re.finditer(rb"[ -~]{2,}", data):
        raw = match[0].decode("ascii")
        source = " ".join(raw.split())
        if source in translations:
            start = match.start() + len(raw) - len(raw.lstrip())
            locations[source][i].append(start)

assert translations.keys() == locations.keys(), translations.keys() - locations.keys()
count = sum(len(offsets) for group in locations.values() for offsets in group.values())
sections = [
    (1, 0x1680, "Calibration, silo assignments and moisture"),
    (1, 0x221C, "Mix designs and grading curves"),
    (1, 0x297D, "Weighing, dosing and consumption"),
    (1, 0x3D6B, "Customer, truck and material reports"),
    (1, 0x41AB, "Faults and printing"),
    (1, 0x49BD, "Batch records and laboratory results"),
    (1, 0x8000, "Consistency control and water correction"),
    (2, 0x5000, "Service and drive diagnostics"),
    (2, 0x5800, "Production reports and plant faults"),
    (2, 0x5C00, "Computer transfers, disk and order handling"),
    (2, 0x8000, "Calendar, delivery notes and dispatch"),
    (3, 0x1000, "Mixer display and printer status"),
    (3, 0x8000, "Mixer diagnostics and program steps"),
    (4, 0x8000, "Alternative wording on chip 4"),
    (5, 0x8000, "Alternative wording on chip 5"),
]
out = [f"""# Concrete batching ROMs in English

The five programmed chips contain **{len(locations)} distinct text entries**
at {count} locations. Chip 6 read entirely FF. Use Find to look up an English
term, an original label or a hexadecimal offset.

Each entry appears under the first chip containing it. The location column
lists every matching chip and the offset of its first non-space character
for each occurrence. For example, **2** at `5DFF` means chip 2, file offset
`0x5DFF`. See the [chip inventory](../../) for filenames.

## Reading the screens

- German **Rezept** means a concrete mix design. **Sollwert** is the target
  quantity and **Istwert** is the measured quantity.
- Estonian **hulk**, **vesi**, **niiskus** and **aeg** mean quantity, water,
  moisture and time. **Rida** and German **Zeile** both mean row.
- **LS** usually means a delivery note, **EDV** the computer system and
  **WTB** the plant log. Unresolved codes are retained. A parenthesized
  question mark flags a tentative interpretation.
- Slashes separate neighboring fields or messages. The original column
  preserves spelling and punctuation with spaces collapsed. Some printable
  control bytes appear as stray letters, especially an initial E.
  Repeated report headings are summarized in English.

The index covers recognizable printable text, including fragments.
It excludes binary tables, numeric patterns and short codes without clear
context. Run `python3 extract.py` in this directory to verify the source
images and rebuild this page from [the translation table](translations.tsv).
"""]
groups = defaultdict(list)
for source, by_chip in locations.items():
    i = min(by_chip)
    offset = by_chip[i][0]
    name = next(name for chip, end, name in sections if chip == i and offset < end)
    groups[name].append((offset, source))
for chip, _, name in sections:
    assert groups[name]
    out.extend([f"## Chip {chip} · {name}", "", "| English | Original | Chip and hex offset |",
                "|---|---|---|"])
    for _, source in sorted(groups[name]):
        where = "<br>".join(f"**{i}** " + ", ".join(f"`{x:04X}`" for x in offsets)
                            for i, offsets in locations[source].items())
        assert "|" not in source and "`" not in source
        out.append(f"| {translations[source]} | `{source}` | {where} |")
    out.append("")
(HERE / "README.md").write_text("\n".join(out), encoding="utf-8")
print(len(locations), "entries at", count, "locations")
