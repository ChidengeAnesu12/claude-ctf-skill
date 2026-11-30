# Stego — Audio & Video

## Audio: first pass
- `file`, `exiftool`, `binwalk` (appended files), `strings`. Check WAV/MP3/FLAC/OGG headers.
- **Listen** to the whole clip, including the end — Morse, DTMF tones, spoken flags, backmasking.
- **Spectrogram first** — the most common audio-stego CTF trick is text drawn in the spectrogram.
  Open in **Audacity** (Spectrogram view) or **Sonic Visualiser**; also `sox in.wav -n spectrogram`.
  Adjust frequency range/window if faint.

## Audio embedding techniques (and how to attack each)
- **LSB in samples** — like image LSB but on PCM samples (WAV/AIFF). Extract with
  `steghide extract` (supports WAV/AU) or a Python script reading sample LSBs. zsteg is image-only;
  for WAV use steghide/DeepSound/custom.
- **Echo hiding** — encodes bits as tiny echoes (delay/offset). Hard to see; look for periodic
  echo; cepstral analysis. Rare in CTF.
- **Phase coding** — encodes data in the phase of segments (robust, inaudible). Rare in CTF.
- **Spread spectrum** — spreads payload across the spectrum like noise (robust). Rare in CTF.
- **Tone/sequence encodings** — **DTMF** (phone keypad tones → digits; decode with `multimon-ng`
  or online DTMF decoders), **SSTV** (slow-scan TV: audio → image; decode with `qsstv` or RX-SSTV),
  **Morse** (by ear or `morse` decoders).
- **DeepSound** — popular Windows tool hiding files in WAV/FLAC (often AES-passworded). Recognizable;
  extract with DeepSound or dedicated scripts; crack password from challenge theme.

## Audio tool cheat
```
audacity in.wav            # spectrogram view + manual inspection
sox in.wav -n spectrogram  # render spectrogram.png
steghide extract -sf in.wav
multimon-ng -a DTMF -t wav in.wav
binwalk -e in.wav ; strings in.wav ; exiftool in.wav
```

## Video
Video = container (MP4/AVI/MKV) of video frames + audio tracks + metadata/subtitles. Attack each layer:
- **Container/metadata**: `ffprobe`/`exiftool`, `mediainfo`; `binwalk` for appended files; check
  subtitle tracks and attachments (MKV can attach files — `mkvextract attachments`).
- **Split into components**: `ffmpeg -i in.mp4 frames/%05d.png` (then image-stego each frame; look
  for a single odd frame — diff frames), and `ffmpeg -i in.mp4 audio.wav` (then audio workflow:
  spectrogram, LSB).
- **Single hidden frame**: scrub frame-by-frame or extract all frames and diff; a QR/flag may flash
  for one frame.
- **Steganography in motion vectors / DCT of video** exists in research but is rare in CTF; frame +
  audio extraction covers almost all challenges.

## Mindset
For A/V, "split into parts, then run the image/audio workflow on each part." The hidden data is
almost always in: an appended file, the spectrogram, one anomalous frame, a subtitle/attachment, or
simple sample-LSB.
