# Stego — Steganalysis (detection & attack)

Steganalysis = decide whether a carrier hides a message (and ideally which tool, how much, and the
payload). From Raggo (practical) and Kharrazi/Memon (statistical). In CTF you use these to *confirm*
there's something to find and to *pick the right extractor*.

## Four detection families (Raggo)
1. **Visual** — view the image/bit-planes; brightness/contrast/invert; spectrogram for audio. The
   eye catches many LSB/plane tricks instantly.
2. **Structural** — compare file properties: size, timestamps, checksum, and header/trailer bytes.
   If you have the **original (virgin) file**, diff it against the suspect — the delta is the
   payload or at least its location. Hex-compare (WinHex/`cmp`/`xxd`+`diff`).
3. **Statistical** — embedding perturbs natural statistics even when invisible. See attacks below.
4. **Signature** — a byte pattern a specific tool leaves (e.g. Hiderman appends `CDN`). Identifies
   the *program*, which then tells you how to extract. `stegdetect`, StegSpy, custom grep.

## Key statistical attacks (LSB, raw/palette images)
- **Chi-square (χ²) attack** (Westfeld–Pfitzmann) — LSB replacement flattens **Pairs of Values**
  (PoVs: 2↔3, 4↔5 …); their frequencies converge. χ² test over PoV histograms detects embedding and
  roughly where it starts. Reliable when the payload fills much of the LSB plane.
- **RS analysis** (Fridrich) — partitions pixels into Regular/Singular groups via a flipping mask;
  LSB embedding shifts the R/S group ratios. Detects *and estimates message length* even for short
  messages. The sister **Sample-Pairs / Pairs analysis** (Dumitrescu) derives length analytically
  from pixel-pair set transitions — same power, cleaner math.
- **Close-colour / neighbourhood histogram** — LSB *matching* (±1) doesn't make clean PoVs, so χ²
  misses it; instead the number of neighbouring colours explodes (26 vs ~4–5 natural) — detectable
  via the neighbourhood histogram (Westfeld) or close-colour ratios (Fridrich).
- **Palette/GIF** — stego disturbs palette structure; sorting-pair entropy rises (EzStego attack).

## Key attacks (JPEG / transform)
- **jsteg** → coefficient-histogram anomaly.
- **F5** → alters the DCT coefficient histogram; estimate the *original* histogram by **cropping 4
  px and recompressing** with the same quantization table, then compare (Fridrich). Reveals
  embedding and length.
- **OutGuess** → it preserves the global histogram, so the crop trick fails; instead embedding
  increases **blockiness/spatial discontinuity** across 8×8 boundaries; a second embed partially
  cancels, which estimates length.
- Tool: **stegdetect** (Provos) detects jsteg, jphide, invisible secrets, OutGuess 0.13b, F5
  (header) — good for identifying the JPEG tool to use.

## Universal / blind steganalysis (any/unknown algorithm)
Train a classifier on cover vs stego features rather than targeting one algorithm (Avcibas; Farid):
- **Features**: image-quality metrics (IQM), higher-order statistics of wavelet coefficients,
  co-occurrence / SPAM / rich models (SRM), JPEG calibration features.
- **Classifier**: SVM / ensemble / CNN (modern). Produces an ROC; good features are accurate,
  monotonic with payload, and consistent across image types.
- Mayer ch.5 extends this with ML + explainable AI to *assess steganography password strength*.
- In CTF you rarely train a model, but know the vocabulary and that aggressive embedding (large
  payload) is the easiest to detect — the capacity/undetectability trade-off.

## From detection to extraction (Raggo's chain)
1. Identify the **tool** (signature/stegdetect). 2. Locate signature, password, and payload in the
file. 3. **Get the passphrase** — reuse OS/app/other passwords found nearby, notes, filenames,
challenge text; or dictionary-attack (`stegseek`, `stegcracker`, `stegbreak`). 4. **Recover a weak
key** — e.g. the **Camouflage** break: XOR a stored value with a known password to recover the key
stream, then XOR other files to reveal their passwords. 5. Extract, then decode/decrypt the payload.

## Have an original? Always diff.
If the challenge provides (or you can find online) the *unmodified* cover, `cmp -l` / pixel-diff /
histogram-diff localizes and often directly yields the payload. This is the highest-signal, lowest-
effort steganalysis move.
