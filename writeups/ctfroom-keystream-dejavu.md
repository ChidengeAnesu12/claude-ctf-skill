# CTFRoom — "Keystream Déjà Vu" (Crypto / Two-Time Pad)

Worked example for `references/crypto-two-time-pad.md`. Practice challenge; flag redacted.

## Challenge
Two English announcements about Global Encryption Day were XORed with the **same keystream**.
Files: `c1.hex` (188 B), `c2.hex` (176 B), plus hints. Recover both; one contains the flag.

## Recon
- The first download was a byte-identical duplicate of an unrelated challenge (same MD5) —
  verify the file before starting. The real data was in `Keystream.zip`.
- Overlap = 176 bytes. The flag sits in the overlap (c1's 12-byte tail has no keystream
  counterpart, so anything there would be unrecoverable).

## Vulnerability & method
`C1 ⊕ C2 = P1 ⊕ P2` (keystream cancels). Then crib-drag:
1. Short crib `flag{` → all noise. Long themed crib **"Global Encryption Day"** → clean hit at
   offset 13, revealing `"s at ISOC Kenya and C"` in the other message. Anchor found.
2. Extend iteratively; correct guesses yield clean English in the counterpart, wrong ones yield
   garbage. Converge on both messages, then read the flag.

## Recovered plaintexts
- M1: "We celebrate Global Encryption Day by learning from mistakes. Reusing a stream cipher
  keystream across messages is dangerous. St..."
- M2: "The organizers at ISOC Kenya and CTFROOM wish you happy hacking! Your prize is hidden
  here: flag{REDACTED}"

## Flag
`flag{REDACTED}` — retrieved and submitted by hand.

## Lessons / fix
- Never reuse a keystream/OTP key; use a fresh nonce per message (AES-CTR) or an AEAD
  (AES-GCM, ChaCha20-Poly1305).
- A known phrase (theme, flag prefix) is the crib that unravels the whole thing — long cribs win.
