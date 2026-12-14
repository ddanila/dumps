"""Lift the straight-line 6800 fragment. The helper model is conditional."""

from pathlib import Path
from hashlib import sha256
import re
import ast
from itertools import product

rom = (Path(__file__).resolve().parents[1] / "9f8dd6f0.bin").read_bytes()
assert (
    sha256(rom).hexdigest()
    == "3fa917409af72acbdb66422dbbdbb9d1771816b3ff6464c1dc6241312bb7f0a7"
)


def lift():
    """Model a single pass in order. Keep calls with unknown effects explicit."""
    pc = 0x21
    stack = []
    rows = []
    a = b = None
    while pc < 0x5A0:
        here = pc
        op, arg = rom[pc : pc + 2]
        pc += 2
        if op in (0x96, 0xA6, 0x94, 0xA4, 0x9A, 0xAA):
            term = ("X" if op & 0x20 else "D") + f"{arg:02X}"
            if op & 15 == 6:
                a = term
            else:
                symbol = "&" if op & 15 == 4 else "|"
                a = f"({a} {symbol} {term})"
        elif op == 0x97:
            rows.append((here, f"D{arg:02X}", a))
        elif op == 0xC6:
            b = arg
        elif op == 0x36:
            pc -= 1
            stack.append(a)
        elif op == 0xBD:
            assert arg == 0x70
            target = rom[pc]
            pc += 1
            if target == 6:
                a = f"({stack.pop()} | {a})"
            else:
                assert rom[here - 2] == 0xC6
                args = [a]
                if target == 0xC:
                    args = [stack.pop(), a]
                if target == 0xF:
                    args = [stack.pop(), stack.pop(), a]
                else:
                    assert target in (0xC, 0x12, 0x15)
                rows.append((here, f"70{target:02X}[{b:02X}]", ", ".join(args)))
                a = b = None
        else:
            raise ValueError(hex(here))
        assert not any("None" in term for term in stack)
    assert pc == 0x5A0 and not stack and len(rows) == 93
    assert "None" not in str(rows)
    return rows


def canonical(expr):
    """Flatten and sort only like operations, preserving AND/OR precedence."""

    def visit(node):
        if isinstance(node, ast.Name):
            return (node.id,)
        assert isinstance(node, ast.BinOp) and isinstance(
            node.op, (ast.BitAnd, ast.BitOr)
        )
        kind = type(node.op).__name__
        terms = []
        for child in (node.left, node.right):
            part = visit(child)
            terms.extend(part[1:] if part[0] == kind else [part])
        return (kind, *sorted(terms))

    return visit(ast.parse(expr, mode="eval").body)


def stack_models():
    # Assume each helper consumes a fixed number of previously pushed bytes.
    # Require balance at ordinary stores and the end, not between calls.
    for c, f, t, u in product(range(4), repeat=4):
        if 71 + 4 * c + 4 * f + 17 * t + 4 * u != 83:
            continue
        pops = {6: 1, 12: c, 15: f, 18: t, 21: u}
        pc, depth = 0x21, 0
        while pc < 0x5A0:
            op = rom[pc]
            if op == 0x36:
                depth += 1
            if op == 0xBD:
                depth -= pops[rom[pc + 2]]
            if depth < 0 or (op == 0x97 and depth):
                break
            pc += {0x36: 1, 0xBD: 3}.get(op, 2)
        else:
            if depth == 0:
                yield c, f, t, u


def compare(rows):
    # Candidate channel swaps. Keep shared signals unchanged.
    swap = {}
    for first, second, width in [
        (3, 4, 1),
        (7, 8, 1),
        (0x2B, 0x2C, 1),
        (0x42, 0x44, 2),
        (0x46, 0x47, 1),
        (0x4B, 0x4C, 1),
        (0x5F, 0x65, 2),
        (0x61, 0x63, 2),
        (0x69, 0x6A, 1),
        (0x6B, 0x6C, 1),
        (0x6D, 0x6E, 1),
        (0x70, 0x71, 1),
        (0x72, 0x73, 1),
        (0x76, 0x77, 1),
        (0x78, 0x79, 1),
        (0x7A, 0x7C, 2),
        (0x80, 0x85, 5),
        (0x8B, 0x8C, 1),
        (0x8D, 0x8E, 1),
        (0x8F, 0x90, 1),
        (0x91, 0x92, 1),
        (0x93, 0x96, 3),
        (0x9B, 0x9C, 1),
        (0x9D, 0x9E, 1),
        (0x9F, 0xA0, 1),
        (0xA2, 0xA3, 1),
        (0xA4, 0xA5, 1),
        (0xC4, 0xCC, 8),
        (0xD4, 0xDC, 8),
        (0xE4, 0xE5, 1),
        (0xE6, 0xE7, 1),
        (0xEC, 0xED, 1),
        (0xEE, 0xEF, 1),
        (0xF0, 0xF1, 1),
        (0xF2, 0xF3, 1),
        (0xF6, 0xF7, 1),
        (0xF8, 0xF9, 1),
    ]:
        for i in range(width):
            assert first + i not in swap and second + i not in swap
            swap[first + i] = second + i
            swap[second + i] = first + i

    def mirror(text):
        return re.sub(
            r"([DX])([0-9A-F]{2})",
            lambda m: m[1] + format(swap.get(int(m[2], 16), int(m[2], 16)), "02X"),
            text,
        )

    stores = {dest: (pc, expr) for pc, dest, expr in rows if dest.startswith("D")}
    assert len(stores) == 64
    for dest, (pc, expr) in stores.items():
        other = mirror(dest)
        if dest < other:
            pc2, expr2 = stores[other]
            assert canonical(mirror(expr)) == canonical(expr2)
            yield dest, other, mirror(expr) == expr2, pc, pc2


def feedback(rows):
    # Compare each possible non-wrapping base for the 17 indices.
    scores = {}
    for base in range(240):
        hits = []
        for i, (_, dest, expr) in enumerate(rows):
            if dest.startswith("7012"):
                slot = base + int(dest[5:7], 16)
                if re.search(f"[DX]{slot:02X}", rows[i + 1][2]):
                    hits.append(dest)
        scores[base] = len(hits)
    return sorted(scores.items(), key=lambda x: -x[1])[:5]


if __name__ == "__main__":
    rows = lift()
    for pc, dest, expr in rows:
        print(f"{pc:04X}  {dest:8} <- {expr}")
    print("\nPaired stores (same expression order after channel swap)")
    pairs = list(compare(rows))
    assert len(pairs) == 25 and sum(pair[2] for pair in pairs) == 23
    assert feedback(rows)[0] == (0xEC, 15)
    for a, b, exact, p, q in pairs:
        print(f"{a} {b}  {p:04X} {q:04X}  {exact}")
    print("\n7012 candidate bases and next-expression hits")
    for base, hits in feedback(rows):
        print(f"{base:02X} {hits}")
    print("Stack models (700C,700F,7012,7015)")
    for model in stack_models():
        print(model)
