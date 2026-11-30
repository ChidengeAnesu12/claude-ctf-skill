# Crypto — Approach Guide

Derived from *Handbook for CTFers* Ch.7. The primitive is rarely broken — look for the **misuse**.

## Workflow
1. **Rule out encoding first.** Base family and other encodings are not "crypto." Check charset.
2. **Identify the scheme.** Classical vs block vs stream vs public-key — by structure, charset,
   block size, and parameters.
3. **Select the attack from the parameters**, then write the math as `solve.py`.

## By scheme
- **Classical** — linear maps, fixed substitution, shift ciphers; identify by structure/frequency.
- **Block ciphers** — identify the **mode** (ECB/CBC/OFB/CFB/CTR); the mode is the weakness
  (ECB block leakage, CBC bit-flipping / padding oracle). DES is Feistel; AES uses finite-field math.
- **Stream** — recover generator state: LCG and LFSR from known output; RC4 weaknesses.
  **Keystream/OTP reuse (two-time pad):** see `references/crypto-two-time-pad.md` and the worked
  example `writeups/ctfroom-keystream-dejavu.md` (tools: `tools/cribdrag.py`, `tools/recover.py`).
- **Public key** — RSA is a *menu selected by the parameters* (small n, small e, shared factors,
  close primes, oracle, …). Discrete-log systems (ElGamal/ECC) → DLP algorithms.
- **Other** — Diffie-Hellman, hash length-extension, Shamir secret sharing.

## Common misuse tells
Reused nonce/key, tiny or structured parameters, a decryption/padding oracle, time-seeded RNG,
known plaintext (the flag prefix) against a short-key scheme.

## Tools
`pycryptodome`, `gmpy2`, `sympy`, SageMath, RsaCtfTool, factordb, CyberChef.

## Teaching habit
Write out *why* the attack works (the math) before the code.
