#!/usr/bin/env python3
"""Two-time-pad recovery. Give a guessed template for ONE message (aligned at
offset 0, '*' = unknown); prints that message and the DERIVED other message.
Usage: python3 -I recover.py <c1.hex> <c2.hex> <which:1|2> "<template>"
"""
import sys

def load(p):
    with open(p) as f:
        return bytes.fromhex(f.read().strip())

def main():
    c1, c2, which, tmpl = load(sys.argv[1]), load(sys.argv[2]), sys.argv[3], sys.argv[4]
    n = min(len(c1), len(c2))
    x = bytes(a ^ b for a, b in zip(c1[:n], c2[:n]))     # P1 ^ P2
    shown, other = [], []
    for i in range(n):
        g = tmpl[i] if i < len(tmpl) else '*'
        if g == '*':
            shown.append('.'); other.append('.')
        else:
            shown.append(g)
            o = x[i] ^ ord(g)
            other.append(chr(o) if 32 <= o < 127 else '~')
    tag1, tag2 = ("GUESS ", "OTHER ") if which == '1' else ("OTHER ", "GUESS ")
    msg1 = ''.join(shown) if which == '1' else ''.join(other)
    msg2 = ''.join(other) if which == '1' else ''.join(shown)
    print(f"[*] common={n}  (guess is message {which})")
    print(f"M1: {msg1}")
    print(f"M2: {msg2}")

if __name__ == "__main__":
    main()
