# Steganography — Approach Guide

Derived from *Handbook for CTFers* Ch.9.1–9.2. A layered search — always ask "is another file or
message hidden inside this one?"

## Layered workflow (do in order)
1. **File-level first.** `file`, check magic bytes, look for **concatenated/embedded files**
   (carving). A second file appended after the first is the single most common trick.
2. **Metadata.** EXIF and other metadata fields — comments, author, GPS, maker notes.
3. **Image bit-planes.** **LSB** steganography — extract least-significant bits across channels;
   try bit-plane views and channel splits.
4. **Blind watermarks.** Frequency-domain / DCT watermarks revealed with the right tool.
5. **Encrypted archives (9.2).** If you recover a password-protected ZIP: known-plaintext attack
   and other ZIP-crypto weaknesses; crack weak passwords.

## Carrier-specific notes
- **Images:** PNG chunks, JPEG trailing data, palette tricks, LSB; compare against an original if given.
- **Audio:** spectrogram text, LSB in samples, DTMF/Morse.
- **Documents/archives:** hidden layers, nested archives, polyglots.

## Mindset
Exhaust the simple layers (append/carve, metadata) before reaching for exotic LSB/watermark tools.
Always grep extracted data for the flag format and its base64/hex/rot13 encodings.

## Tools (install in WSL)
`binwalk`, `foremost`, `exiftool`, `steghide`, `zsteg` (PNG LSB), `stegsolve`, `zbar` (QR),
Audacity/Sonic Visualiser (audio), Pillow/`scapy` (Python).
