#!/usr/bin/env python3
"""Crib-dragging helper for a two-time pad (reused keystream).
Usage: python3 -I cribdrag.py <c1.hex> <c2.hex> "<crib>"
Prints, for each offset where the crib (assumed in ONE plaintext) yields all-
printable bytes in the OTHER plaintext, the offset and the recovered fragment."""
import sys

def load(p):
    with open(p) as f:
        return bytes.fromhex(f.read().strip())

def main():
    c1, c2, crib = load(sys.argv[1]), load(sys.argv[2]), sys.argv[3].encode()
    n = min(len(c1), len(c2))
    x = bytes(a ^ b for a, b in zip(c1[:n], c2[:n]))   # P1 ^ P2
    print(f"[*] len c1={len(c1)} c2={len(c2)} common={n}  crib={crib!r} (len {len(crib)})")
    hits = 0
    for off in range(0, n - len(crib) + 1):
        frag = bytes(x[off + i] ^ crib[i] for i in range(len(crib)))
        if all(32 <= b < 127 for b in frag):   # printable ASCII => plausible
            print(f"  off {off:3d}: other-text = {frag.decode()!r}")
            hits += 1
    if not hits:
        print("  (no all-printable positions — try a different crib)")

if __name__ == "__main__":
    main()
