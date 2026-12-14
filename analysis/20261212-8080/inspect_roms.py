"""Reproduce the two ROM investigations with Python 3."""

import zlib
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]


def load(tag):
    data = (ROOT / "unknown" / ("8080-" + tag) / (tag + ".bin")).read_bytes()
    assert len(data) == 8192 and zlib.crc32(data) == int(tag, 16)
    return data


printer = load("3cc2f3fd")
second = load("47eb955a")


def word(data, i):
    return data[i] + 256 * data[i + 1]


def report(s5, s6, model):
    """Execute only the 3C70 report builder. Abstract the return stack and I/O."""
    mem = bytearray(65536)
    mem[0x2000:0x4000] = printer
    pc = 0x3C70
    stack = []
    ports = {0x86: s5, 0x85: s6, 0x80: model}
    for _ in range(5000):
        op = mem[pc]
        pc += 1
        n = mem[pc]
        addr = word(mem, pc)
        if op == 0x01:
            bc, pc = addr, pc + 2
        elif op == 0x11:
            de, pc = addr, pc + 2
        elif op == 0x21:
            hl, pc = addr, pc + 2
        elif op == 0x3E:
            a, pc = n, pc + 1
        elif op == 0x16:
            de, pc = n * 256 + de % 256, pc + 1
        elif op == 0x36:
            mem[hl], pc = n, pc + 1
        elif op == 0x0A:
            a = mem[bc]
        elif op == 0x77:
            mem[hl] = a
        elif op == 0x23:
            hl += 1
        elif op == 0x03:
            bc += 1
        elif op == 0x1B:
            de -= 1
        elif op == 0x7B:
            a = de % 256
        elif op == 0x5F:
            de = de // 256 * 256 + a
        elif op == 0xB2:
            a |= de // 256
            zero = a == 0
        elif op == 0x15:
            de -= 256
            zero = de // 256 == 0
        elif op == 0xDB:
            a, pc = ports[n], pc + 1
        elif op == 0xD3:
            pc += 1
        elif op == 0x0F:
            carry, a = a & 1, (a >> 1) | ((a & 1) << 7)
        elif op == 0xC2:
            pc = pc + 2 if zero else addr
        elif op == 0xDA:
            pc = addr if carry else pc + 2
        elif op == 0xD2:
            pc = pc + 2 if carry else addr
        elif op == 0xC3:
            pc = addr
        elif op == 0xCD:
            stack.append(pc + 2)
            pc = addr
        elif op == 0xC9:
            pc = stack.pop()
        elif op == 0x22 and addr == 0x7404:
            assert hl == 474 and not stack
            return mem[0x6000 : 0x6000 + hl].decode("iso8859_5")
        else:
            raise ValueError(hex(pc - 1), hex(op))
    raise RuntimeError("step limit")


def tables():
    states = [word(second, i) for i in range(0x24B, 0x281, 2)]
    handlers = [word(second, i) for i in range(0x281, 0x2B5, 2)]
    rows = []
    for state, ptr in enumerate(states):
        start = ptr - 0xA000
        end = states[state + 1] if state < 26 else 0xA436
        count = (end - ptr - 3) // 4
        assert ptr + 3 + count * 4 == end
        assert second[start] == (0 if state == 25 else count)
        for j in range(count + 1):
            i = start + 1 + j * 4
            if j == count:
                value = mask = None
                dest, action = second[i : i + 2]
            else:
                value, mask, dest, action = second[i : i + 4]
            assert dest < len(states)
            rows.append((state, value, mask, dest, action, handlers[action]))
    print(
        "states, actions, rows including defaults",
        len(states),
        len(handlers),
        len(rows),
    )
    return handlers, rows


def trace(data, base, entries):
    """Follow direct branches from selected entry points, assuming CALL returns."""
    calls = Counter(word(data, i + 1) for i in range(len(data) - 2) if data[i] == 0xCD)
    todo = list(entries) + [
        pc for pc, n in calls.items() if n >= 2 and base <= pc < base + len(data)
    ]
    seen, external, ports = set(), Counter(), set()
    while todo:
        pc = todo.pop()
        if pc in seen:
            continue
        i = pc - base
        if not 0 <= i < len(data):
            external[pc] += 1
            continue
        seen.add(pc)
        op = data[i]
        branch = op in (0xC3, 0xCD) or op & 0xC7 in (0xC2, 0xC4)
        if branch:
            todo.append(word(data, i + 1))
        if op in (0xC3, 0xC9, 0xE9, 0x76):
            continue
        if op in (0xDB, 0xD3):
            ports.add(data[i + 1])
        if branch or op in (1, 17, 33, 49, 34, 42, 50, 58):
            size = 3
        elif op & 0xC7 in (6, 0xC6) or op in (0xDB, 0xD3):
            size = 2
        else:
            size = 1
        todo.append(pc + size)
    print(
        hex(base),
        len(seen),
        "instruction starts, external targets",
        " ".join("%04X" % x for x in sorted(external)),
        "ports",
        " ".join("%02X" % x for x in sorted(ports)),
    )
    return external


def scan(data, base):
    """Report contiguous alphabetic runs. Expect false positives in machine code."""
    import re

    for codec in (
        "ascii",
        "iso8859_5",
        "cp866",
        "koi8_r",
        "cp1251",
        "mac_cyrillic",
        "koi7",
    ):
        if codec == "koi7":
            letters = "ЮАБЦДЕФГХИЙКЛМНОПЯРСТУЖВЬЫЗШЭЩЧЪ"
            text = "".join(letters[b - 96] if 96 <= b <= 127 else " " for b in data)
        else:
            text = data.decode(codec, errors="replace")
        for match in re.finditer(
            "[A-Za-z]{5,}" if codec == "ascii" else "[А-Яа-яЁё]{5,}", text
        ):
            print("%04X" % (base + match.start()), codec, match.group()[:64])


if __name__ == "__main__":
    import sys

    handlers, rows = tables()
    if "--rows" in sys.argv:
        for row in rows:
            print(*row[:-1], "%04X" % row[-1])
    if "--scan" in sys.argv:
        scan(printer, 0x2000)
        scan(second, 0xA000)
    for s5, s6, model in [(0xC7, 0x20, 1), (0, 255, 0)]:
        print(repr(report(s5, s6, model)))
    rates = [report(n * 32, 0, 1).split("ОБМЕНА\t")[1][:4].strip() for n in range(8)]
    assert rates == ["150", "300", "600", "1200", "2400", "4800", "9600", ""]
    assert "СМ6337.02" in report(0, 0, 0) and ".02" not in report(0, 0, 1)
    for i, msg in [(0x1637, b"OCCUPIED"), (0x1648, b"--FULL--")]:
        assert second[i : i + 17] == b"\x10" + b" " * 8 + msg
    a = trace(printer, 0x2000, [0x2001, 0x202E, 0x207A, 0x2670, 0x2695, 0x2BD2, 0x3C70])
    b = trace(second, 0xA000, handlers + [0xA81F, 0xA86F, 0xAB19, 0xAEFB, 0xB5AB])
    assert not any(0xA000 <= x < 0xC000 for x in a)
    assert not any(0x2000 <= x < 0x4000 for x in b)
