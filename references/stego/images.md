# Stego — Images

The most common CTF stego carrier. Work top-down: format/append → metadata → structure → LSB/planes
→ transform/tool-specific. Always `grep` extractions for the flag format.

## First pass (any image)
- `file img.*`, check magic bytes match the extension (PNG `89 50 4E 47`, JPG `FF D8 FF`,
  GIF `47 49 46 38`, BMP `42 4D`).
- `binwalk img.*` and `binwalk -e` / `foremost` — **appended or embedded files** (a ZIP/PNG after
  the image's real EOF marker is the single most common trick). Also just look at the hex trailer:
  PNG ends at `IEND®B\`82`, JPG at `FF D9` — data after that is suspicious.
- `exiftool img.*` — comments, Artist, Software, GPS, thumbnails (a different thumbnail can hide
  data), XMP. Extract embedded thumbnails with `exiftool -b -ThumbnailImage`.
- `strings -n 6 img.*` — flags, URLs, base64 blobs, tool banners.

## PNG / BMP / lossless raw → LSB & bit-planes
LSB survives in lossless formats (PNG, BMP, GIF). Tools:
- **zsteg** (`zsteg -a img.png`) — the go-to for PNG/BMP: tries all bit-planes, channel orders,
  LSB/MSB, row/column order; finds text, files, and reports what it sees.
- **stegsolve** (Java) — manual bit-plane browser: step through each color channel's planes, XOR
  planes, data-extract dialog (choose bit order/channels). Great when zsteg misses a custom order.
- **Python/PIL** for custom extraction (channel R/G/B/A, bit index, LSB-first vs MSB-first,
  row-major vs column-major). Script it when the order is non-standard.
- Things to try: single channel vs all; LSB of alpha channel; combine bits across channels;
  bit-plane as a 1-bit image (a QR/text may appear visually).

### Palette images (GIF, 8-bit PNG)
Data can hide in the **color palette** (ordering/duplicate near-identical colors) or in pixel
indices. **EzStego** sorts the palette then LSB-embeds in sorted indices. Inspect the palette for
near-duplicate colors or unusual ordering; stegsolve and zsteg handle many palette cases.

## JPEG → transform-domain tools (LSB won't work, it's lossy)
JPEG recompresses, destroying spatial LSB. Hidden data lives in **DCT coefficients** via a tool:
- **steghide** — `steghide extract -sf img.jpg [-p pass]`. Embeds in DCT (also BMP/WAV/AU),
  passphrase-protected. Very common in CTF. If no password, try empty; else crack (below).
- **jsteg / jphide / OutGuess / F5** — each has an extractor:
  - `outguess -r img.jpg out.txt`
  - F5: `java -jar f5.jar x -p pass img.jpg` (Extract)
  - jphide ↔ jpseek; jsteg ↔ `jsteg reveal`.
- Identify which tool was used first (see steganalysis file: `stegdetect`, signatures), then use the
  matching extractor.

## Cracking a steghide/stego passphrase
- **stegseek** (fast) — `stegseek img.jpg rockyou.txt` (modern, very fast steghide cracker;
  also `--crack`). Falls back to the challenge's theme words if rockyou fails.
- **stegcracker** — older brute-forcer for steghide.
- Password hygiene from Raggo: the passphrase is often reused from elsewhere in the challenge
  (a string in the description, EXIF comment, filename, another file). Try those first.

## Other image tricks to remember
- **Visual**: open it; increase brightness/contrast/gamma; invert; look at edges. Text hidden in
  near-background colors appears. In stegsolve use the random colour-map views.
- **Dimensions lie**: a PNG's `IHDR` width/height may be shrunk to hide pixels below the visible
  area — edit height in the IHDR (and fix the CRC) to reveal the rest. Common PNG CTF trick.
- **Two images XORed / diff**: if given an "original" and a "modified", diff them (ImageMagick
  `compare`, or PIL pixel diff) — the delta is the message.
- **APPn / ICC / comment segments** in JPEG can carry arbitrary data (`exiftool`, hex).
- **Thumbnail vs full image mismatch** (EXIF thumbnail shows different content).

## Quick tool cheat
```
binwalk -e img.*                 # carve embedded files
exiftool img.*                   # metadata
zsteg -a img.png                 # PNG/BMP LSB sweep
steghide extract -sf img.jpg     # DCT extract (JPEG/BMP/WAV)
stegseek img.jpg rockyou.txt     # crack steghide passphrase
outguess -r img.jpg out          # OutGuess extract
```
