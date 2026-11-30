# Stego — Concepts & Terminology

## Definitions (Kharrazi/Memon framework)
- **Steganography** — the science of *invisible* communication: hide the **presence** of a message.
- **Cover-object** — the innocent carrier (image, audio, video, text, file structure, HTML…).
- **Embedding/stego key** — secret (often a password seeding a PRNG that selects embedding locations).
- **Message / payload** — the secret bits (often encrypted *before* embedding).
- **Stego-object** — the cover after embedding; what travels over the public channel.
- **Steganalysis** — the attacker's side: detect whether a stego-object carries a message (and
  sometimes estimate its length or extract it).

## The Prisoners' Problem (Simmons)
Alice and Bob are inmates planning escape; all messages pass through the warden **Wendy**.
- **Passive warden** — only inspects; flags/suppresses suspected stego. (Most CTFs = this model.)
- **Active warden** — alters messages (recompress, resize, add noise) to destroy any hidden data,
  even without proof. Robust stego must survive this.
- **Kerckhoffs' principle** — assume the algorithm is known; only the key is secret.

## The information-hiding family (don't confuse them)
```
Information Hiding
├── Covert communication
│   └── Steganography      → goal: undetectability (no adversary values removal)
└── Watermarking           → goal: robustness vs an ACTIVE adversary (copyright, authentication)
```
- **Steganography**: undetectability is everything; payload usually large; no one is trying to
  *remove* it, just *detect* it.
- **Watermarking / fingerprinting**: embed ownership/robust mark; must survive attacks that try to
  remove it; payload small. **Blind/invisible watermarks** show up in CTF misc.
- **Network covert channels**: hide data in protocol behavior/fields (see text-network file).

## Two security/quality axes
- **Undetectability (security)** — can a steganalyst distinguish cover from stego? Formalized via
  relative entropy D(Pc‖Ps) between cover/stego distributions: `D=0` ⇒ "perfectly secure" (exists
  but impractical); `≤ε` ⇒ "ε-secure". Real covers (image/audio) have rich higher-order statistics,
  so even if the 1st-order histogram is preserved, higher-order stats can still betray embedding.
- **Capacity** — max payload embeddable *and* reliably recoverable under undetectability +
  perceptual + robustness constraints. More embedding ⇒ easier to detect. This is the fundamental
  trade-off: **capacity vs undetectability vs robustness** (pick your balance).
- Detector errors: **type-I (α)** = false alarm (clean flagged as stego); **type-II (β)** = miss
  (stego flagged as clean). A detector on the 45° ROC line is guessing = perfect security.

## Embedding-domain taxonomy (where the bits go)
- **Spatial domain** — modify pixel/sample values directly. Simplest: **LSB** (see below). High
  capacity, but fragile to recompression and statistically detectable.
- **Transform domain** — modify frequency coefficients: **DCT** (JPEG), DFT, DWT (wavelet). More
  robust to compression; used by JPEG tools (jsteg, F5, OutGuess).
- **Model-based** — model the cover's statistics and preserve them while embedding (Sallee's method
  models AC DCT coefficients), to defeat statistical steganalysis.
- **Adaptive / content-aware** — embed more in noisy/textured regions, less in smooth areas (HUGO,
  WOW, S-UNIWARD in modern research).
- **Format/structure-based** — exploit the file *format* rather than the signal: appended data,
  unused header fields, metadata, container slack, palette ordering.

## LSB in one paragraph (the CTF workhorse)
The least-significant bit of a pixel/sample is near-random noise; flipping it is visually/audibly
imperceptible. **LSB replacement** overwrites the LSB with message bits; **LSB matching** (±1)
increments/decrements the value instead (harder to detect). Bits are often spread via a
PRNG-selected random walk keyed by a password. Capacity ≈ 1 bit per channel per pixel (a 1000×1000
RGB image ≈ 375 KB). Extraction = read the LSBs back in the same order. Detectable by chi-square /
RS / sample-pair analysis (see steganalysis file).

## Transform / JPEG in one paragraph
JPEG stores 8×8-block **quantized DCT coefficients**. Embedding tweaks these coefficients (e.g.
their LSBs), surviving the fact that the image is already compressed. **jsteg** (naive LSB of
coefficients) → detectable by histogram; **F5** permutes coefficients + **matrix embedding** to
minimize changes, but alters the DCT histogram; **OutGuess** embeds then adjusts remaining
coefficients to *preserve* the global histogram. Each has a matching steganalysis attack.

## Why payloads are usually encrypted first
Encrypted data looks random, which (a) hides content even if extracted and (b) — paradoxically —
can *help* detection because randomness disturbs cover statistics. Advanced schemes pre-process
(e.g. inverse-Wiener "data masking") to make the stream resemble natural cover statistics. In CTF,
expect the extracted payload to still need a decode/decrypt step.
