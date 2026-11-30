# Two-Time Pad / Keystream Reuse — Technique Note

Deep-dive for the "Stream — recover generator state" row in `crypto.md`. When a stream
cipher / OTP reuses the **same keystream** for two (or more) messages. For authorized CTF
practice only (see SKILL.md scope check).

## When to suspect it
Two (or more) ciphertexts of similar length, a prompt mentioning "stream cipher", "OTP",
"keystream", "nonce reused", or "same key". Hex/base64 blobs that are NOT valid under a
block-cipher assumption (length not a clean multiple, no padding structure).

## Why it breaks
`C1 = P1 ⊕ K`, `C2 = P2 ⊕ K`. XOR the ciphertexts and the keystream cancels:
```
C1 ⊕ C2 = P1 ⊕ P2
```
You never recover K directly at first — you recover `P1 ⊕ P2`, then peel the plaintexts apart.

## Crib-dragging (the core method)
Guess a word (crib) you expect in ONE plaintext; XOR it into `P1 ⊕ P2` at each offset. The
result is the OTHER plaintext at that offset. If it reads as English, your crib+position were
right, and you now know a slice of BOTH messages.
- **Long, specific cribs beat short ones.** `flag{` (5 bytes) yields noise everywhere; a
  themed phrase from the prompt (a product name, event, "the organizers") pins a real offset.
- **Bootstrap, then extend.** Each confirmed slice lets you guess adjacent words; a correct
  guess in one message shows clean English in the other, a wrong one shows garbage. That
  English-vs-garbage feedback is your oracle — converge one or two characters at a time.
- **Space trick (alternative/automatic):** XOR of English text with a space (0x20) tends to
  flip ASCII letter case, which lets you statistically guess where each plaintext has spaces.

## Gotchas
- Only the **overlapping length** is recoverable. If one ciphertext is longer, its tail has no
  counterpart keystream — so a flag placed there is unrecoverable. Authors keep the flag in the
  overlap; look there.
- More than two messages under one keystream makes it far easier (more cribs, more cross-checks).

## Tools (bundled in this skill's `tools/`)
- `tools/cribdrag.py <c1.hex> <c2.hex> "<crib>"` — slide a crib across C1⊕C2, print candidates.
- `tools/recover.py <c1.hex> <c2.hex> <1|2> "<template>"` — give a guessed template for one
  message, print it and the derived other message. Iterate to full recovery.
Worked example: `writeups/ctfroom-keystream-dejavu.md`.

## Defense (for the write-up's fix note)
Never reuse a keystream/OTP key. Use a unique nonce per message (AES-CTR with a fresh random
nonce) or an AEAD (AES-GCM, ChaCha20-Poly1305) that makes nonce reuse fail loudly.
