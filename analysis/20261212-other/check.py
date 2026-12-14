"""Read-only checks for three December ROM sets. All offsets are file offsets."""

from pathlib import Path
from collections import Counter
import re

root = Path(__file__).resolve().parents[2] / "unknown"
logic = (root / "2716-9f8dd6f0/9f8dd6f0.bin").read_bytes()
sat = (root / "satellite-807-2401/807-2401.bin").read_bytes()
vga = (root / "tvga/tvga.bin").read_bytes()

pc = 0x21
ops = Counter()
calls = Counter()
indices = []
while pc < 0x5A0:
    op = logic[pc]
    ops[op] += 1
    if op == 0x36:
        pc += 1
    elif op == 0xBD:
        target = int.from_bytes(logic[pc + 1 : pc + 3], "big")
        calls[target] += 1
        if target != 0x7006:
            assert logic[pc - 2] == 0xC6
            if target == 0x7012:
                indices.append(logic[pc - 1])
        pc += 3
    else:
        assert op in (0x96, 0x94, 0x97, 0xA4, 0xA6, 0xC6, 0x9A, 0xAA)
        pc += 2
assert pc == 0x5A0 and logic[pc:] == b"\x7e" * 608
assert sorted(indices) == list(range(17))
assert calls == {0x7006: 71, 0x700C: 4, 0x700F: 4, 0x7012: 17, 0x7015: 4}
print(sum(ops.values()), "instructions in candidate 6800 block")
for group, (start, dest) in enumerate(
    [(0x57, 0x8D), (0x57, 0x8E), (0x4F, 0x8B), (0x4F, 0x8C)]
):
    block = bytes([0xC6, group * 8, 0xBD, 0x70, 0x0F])
    for n in range(8):
        block += bytes([0x96, start + n, 0x94, 0xC4 + 8 * group + n])
        if n == 4:
            block += b"\xbd\x70\x06" * 4
        if n < 7:
            block += b"\x36"
    block += b"\xbd\x70\x06" * 3 + bytes([0x97, dest])
    assert logic.count(block) == 1
    print("group", group, "at", hex(logic.index(block)))

for n in range(6):
    pos = 0x49E4 + n * 0x3E9
    print(hex(pos), sat[pos : pos + 45].decode("ascii"))
assert sat.count(b"\x20\xed\xef") == 1217
assert sat[0x97AE:0x97B0] == b"\x0f\x9a" and sat[0x9A0F:0x9A17] == b"Russian\0"

assert vga[::2] == (root / "tvga/tvga-low.bin").read_bytes()
assert vga[1::2] == (root / "tvga/tvga-high.bin").read_bytes()
assert sum(vga) % 256 == 0
assert vga[3:5] == b"\xeb\x48" and vga[0x4D:0x50] == b"\xe9\x75\x10"
for offset, height in [(0x48F0, 8), (0x50F0, 14), (0x6000, 16)]:
    assert b"\xbb" + offset.to_bytes(2, "little") in vga[0x1852:0x1887]
    font = vga[offset : offset + 256 * height]
    assert not any(font[:height] + font[-height:])
    print("A at", hex(offset + 65 * height))
    for row in font[65 * height : 66 * height]:
        print(format(row, "08b").replace("0", " ").replace("1", "#"))

for data in (logic, sat, vga):
    for codec in ("iso8859_5", "cp866", "koi8_r", "cp1251", "mac_cyrillic"):
        for match in re.finditer("[А-Яа-яЁё]{9,}", data.decode(codec, "replace")):
            if len(set(match.group())) >= 6:
                print(len(data), codec, hex(match.start()), match.group()[:32])
