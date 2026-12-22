"""Reproduce the ROM comparisons. No image is modified or reconstructed."""
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess
import sys
import zlib

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "manifest.json").read_text())
chips = manifest["details"]["chips"]


def load(chip):
    record = next(r for r in manifest["images"] if r["file"] == chip["file"])
    data = (ROOT / record["file"]).read_bytes()
    assert len(data) == 32768
    assert hashlib.sha256(data).hexdigest() == record["sha256"]
    return data


rom = {i: load(c) for i, c in enumerate(chips, 1) if "file" in c}
for i, j in itertools.combinations(rom, 2):
    diff = [k for k, (a, b) in enumerate(zip(rom[i], rom[j])) if a != b]
    print(f"{i}/{j}: {len(diff):5} differences, {min(diff):04X}..{max(diff):04X}")
assert rom[4].replace(b"RIDA ", b"ZEILE").replace(
    b"KUUP::", b"DATUM:").replace(b"AEG  :", b"ZEIT :") == rom[5]
for i, data in rom.items():
    print(i, "header", data[:8].hex(" "), "PDS", [hex(m.start()) for m in
          re.finditer(b"PDS", data)], "Dorner", data.lower().find(b"dorner"))
    assert not any(data[:n] * (len(data) // n) == data for n in (8192, 16384))

assert all(rom[i][0xA95:].startswith(b"DATENUEBERTRAGUNG ZU ANDEREM PDS") for i in (1, 4, 5))
for chip, offset, expected in [
    (3, 0, "F3 C3 B3 0D"), (3, 0x2C, "F5 C3 41 0B"), (3, 0x34, "F5 C3 80 0B"),
    (3, 0x3C, "C3 9F 0B"), (3, 0xB9F, "C9 F5"), (3, 0xB59, "20 17 DA 58 0B"),
    (3, 0xDB3, "C9 21 00 70 06 00 36 00 23 05 C2 B8 0D"),
    (2, 0x3027, "CA 3B 50"), (2, 0x303B, "F3"), (2, 0x5FFE, "C3 80 80")
]:
    assert rom[chip][offset:].startswith(bytes.fromhex(expected))

print("Chip 3 mixer text, 66 bytes per row, nonprintable bytes shown as dots")
for start in range(0x59e, 0x59e + 9 * 66, 66):
    print(f"{start:04X}", "".join(chr(c) if 32 <= c < 127 else "."
                                for c in rom[3][start:start+66]).rstrip())

# A branch often lands just after another branch, CALL or return.
# Count byte patterns, including possible embedded data, not executed opcodes.
ops = (0xC2, 0xCA, 0xC3, 0xDA, 0xD2, 0xCD)
for chip, base, lo, hi in [(3, 0, 0xB41, 0x4430), (2, 0x2000, 0xC00, 0x2B80),
                           (2, 0x2000, 0x3000, 0x4F6E), (2, 0x2000, 0x6000, 0x7800)]:
    data = rom[chip]
    targets = [int.from_bytes(data[i+1:i+3], "little") - base
               for i in range(lo, hi) if data[i] in ops]
    local = [t for t in targets if lo <= t < hi]
    scores = {d: sum(data[t+d-1] in (0xC9, 0xC8, 0xC0) or data[t+d-3] in ops
                     for t in local) for d in range(-8, 9)}
    print(f"Chip {chip} {lo:04X}..{hi-1:04X}, {len(local)} candidates,"
          f" zero {scores[0]}, best two", sorted(scores.items(),
          key=lambda pair: -pair[1])[:2])

# Optional MAME source and software-list comparison, including common padding
# and byte-lane conventions. A checksum hit would still need confirmation.
if len(sys.argv) > 1:
    tree = Path(sys.argv[1]).resolve()
    keys = {}
    for i, data in rom.items():
        for name, blob in [("raw", data), ("trim FF", data.rstrip(b"\xff")),
                           ("trim 00", data.rstrip(b"\0")), ("even", data[::2]),
                           ("odd", data[1::2]), ("mirror", data * 2),
                           ("pad FF", data.ljust(65536, b"\xff")),
                           ("pad 00", data.ljust(65536, b"\0"))]:
            for key in (hashlib.sha1(blob).hexdigest(), f"{zlib.crc32(blob):08x}"):
                keys.setdefault(key, (i, name))
    result = subprocess.run(["git", "grep", "-i", "-F", "-f", "-", "HEAD",
                             "--", "src/mame", "hash"], cwd=tree, text=True,
                            input="\n".join(keys) + "\n")
    if result.returncode == 1:
        print("No MAME matches for", len(keys), "distinct checksum strings")
    elif result.returncode:
        result.check_returncode()
