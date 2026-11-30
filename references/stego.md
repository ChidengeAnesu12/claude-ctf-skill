# Steganography — Specialty (index)

A full steganography specialty for CTF/forensics, distilled from:
- Kharrazi, Sencar & Memon — *Image Steganography: Concepts and Practice*
- Michael T. Raggo — *Steganography, Steganalysis & Cryptanalysis* (Black Hat)
- AL-Ani, Zaidan et al. — *Overview: Main Fundamentals for Steganography*
- Joceli Mayer (ed.) — *Steganography: The Art of Hiding Information* (CC-BY, 2024)

Steganography = hiding the **existence** of a message (vs cryptography, which hides the *content*).
In CTF you are almost always the **steganalyst/solver**: given a carrier, find and extract the
hidden data. So this specialty is detection- and extraction-first.

## The 60-second workflow (always start here)
1. **Identify the carrier** — `file`, magic bytes, size vs expected. Image? audio? doc? archive?
2. **File-level first** — is another file *appended/embedded*? (`binwalk`, carve). The #1 trick.
3. **Metadata** — `exiftool` (comments, author, GPS, maker notes).
4. **Structure** — hex view header/trailer; compare to a clean file of the same type if you have one.
5. **Carrier-specific extraction** — LSB/bit-planes (image), spectrogram (audio), etc.
6. **Identify the tool** — signatures (steghide, OpenStego, etc.) → use that tool to extract.
7. **Crack the passphrase** if the tool needs one (wordlist).
8. **Decode the payload** — grep for the flag format and its base64/hex/rot13 forms after every step.

## Deep-dive files (read the one(s) that match the carrier)
| File | Covers |
|---|---|
| `stego/concepts.md` | terminology, prisoner's problem, taxonomy, security & capacity, LSB/transform theory |
| `stego/images.md` | image stego: spatial (LSB, PVD, palette/GIF), transform (JPEG DCT, F5, OutGuess), tools |
| `stego/audio-video.md` | audio (LSB, echo, phase, spread-spectrum, spectrogram, SSTV/DTMF), video |
| `stego/text-network-filesystem.md` | text/zero-width/whitespace, network covert channels, NTFS ADS, archives, polyglots |
| `stego/steganalysis.md` | detection: visual/structural/statistical, chi-square, RS, sample-pairs, universal/ML, tool ID |
| `stego/tools-and-ctf.md` | the full toolbox + install, CTF challenge patterns, extraction recipes |

Paths are relative to the skill's `references/` folder. For a stego challenge, read
`stego/tools-and-ctf.md` plus the carrier-specific file; reach into the others as needed.

## Mindset
Exhaust the cheap layers (append/carve, metadata, strings) before the exotic ones (LSB planes,
DCT, spectrograms). Keep notes of what you tried. Many challenges nest layers (e.g. carve a ZIP →
crack it → LSB the image inside → base64 the result), so re-run the whole workflow on each thing
you extract.
