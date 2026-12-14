# Two matched control paths in 9f8dd6f0

The best-supported interpretation is a compiled cyclic control program with
two similar channels sharing signals. The strongest clues are the repeated
equations and the indexed feedback around helper 7012h. There is no evidence
yet for a specific machine or controller brand.

Run `python3 lift.py` to reproduce [the ordered equations and tests](equations.txt).
All offsets at the left are file offsets of stores or calls. Dnn means
direct-page byte nn. Xnn means memory at the 6800 index register plus nn.
The two forms are kept separate. The program never sets X in this block.
Helper code and the caller would establish the actual X mapping.

## What repeats

Of 64 direct stores, 50 fall into 25 matched pairs under the signal swaps
listed in the script. The swaps were inferred from this ROM. They are a
description of its structure, not an independent hardware test. Of these
pairs, 23 have identical expression order after renaming. D7A/D7C exchange
the order of two AND operands and D69/D6A exchange two OR operands under
the proposed model. Both pass a comparison that flattens and sorts like
operations. The paths share signals, and each sometimes reads the other.

| Function in the code | First path | Second path |
| --- | --- | --- |
| Early chain of self-referencing stores | 80–84, 8F | 85–89, 90 |
| Eight-term reductions feeding the chains | 8B, 8D | 8C, 8E |
| Further self-referencing stores | 93–95 | 96–98 |
| Copies of 9B and 9C | 70 | 71 |
| Copies of 9D and 9E | 2B | 2C |
| Three-way OR | 72 | 73 |

One result survives even if the missing helpers have very different
semantics. Between offsets 04CC and 04F9 there are only direct loads,
ORs and stores. With stable reads and distinct RAM locations, these
identities hold bit for bit.

```
D72 = D9F | DA4 | D8F       D73 = DA0 | DA5 | D90
D74 = D9F | DA0             D75 = D8F | D90 | DA4 | DA5
D2D = D72 | D73 = D74 | D75
```

D2D is computed independently from all six sources. The two partitions
group the same signals by channel and by signal type. At 0331/0337 the
code also reads D6B/D6C before it assigns them at 0522/0528. Likewise the
early chains read D8B–D8E before their reductions. A repeated scan would
let these earlier expressions see results from a preceding pass, assuming
the runtime preserves them.

## 7012h likely operates on 17 timer-like states

For each call with immediate B = i, test whether the next store or
non-7006h call expression reads offset base + i in direct or indexed form.
Of all 240 non-wrapping bases EC is uniquely best, with 15 of 17 hits.
The runners-up have four each. No direct stores in the block target EC–FC.
The exceptions are 09 and 0F, whose candidate slots appear just before
their calls in two otherwise strikingly similar pairs.

```
0502  7012[08] receives XF5      0592  7012[0E] receives XFB
0509  7012[09] receives DF4      0599  7012[0F] receives DFA
                                 059E  D7E receives DFA
```

If indexed reads provide inverted signals, each pair feeds the second
state back inverted into the first. That would make sense for a pulse
generator with delayed responses. DF4 also gates multiple late expressions.
The first 17 bytes, in decimal, are a candidate preset table.

```
5 5 10 10 0 0 0 0 10 10 60 60 60 60 133 133 1
```

This fits the paired index pattern, but adjacent duplicates continue past
byte 16. The table boundary, time units, meaning of bit 7 and timer
interpretation all require the helper body or other independent evidence.

## How much depends on missing code

* The lift models 7006h as OR with one stacked operand. The eight-term
  reductions and repeated expressions of the form (start OR (old AND
  hold)) motivate this choice. Stack accounting alone cannot establish OR.
* Assuming fixed consumption of zero to three pushed bytes per other
  helper, no underflow and balance at every store, the 83 pushes and
  71 calls to 7006h leave two possible splits. Each 700C/700F pair takes
  either 1+2 or 0+3 stacked bytes. The listing uses 1+2, which leaves an
  empty stack after 700C. Calls to 7012 and 7015 take no stacked arguments
  under either solution. For 700F the stack arguments are shown top first.
* Each 700F receives a multiple of eight in B and precedes a reduction
  using the corresponding eight bytes at C4+B. The repeated D00 OR X00
  argument would be all ones if X accesses complementary bytes. This is
  another testable prediction, not proof of the mapping.
* The five entry addresses lie on a three-byte grid at 7000h. A companion
  ROM with jumps there would be especially useful. The trailing 7E bytes
  can decode as JMP 7E7Eh, but the memory map is unknown. They do not
  establish a return path or a load address.
