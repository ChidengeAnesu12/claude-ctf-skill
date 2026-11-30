# Stego — Toolbox & CTF Playbook

## Install (Kali has most; else apt/pip)
```
sudo apt install -y binwalk foremost exiftool steghide outguess sox imagemagick \
  pngcheck audacity multimon-ng qsstv stegsnow fcrackzip john
pip install stegano  stego-lsb                      # python LSB helpers
# zsteg (Ruby): gem install zsteg
# stegseek: download the .deb release (fast steghide cracker)
# stegsolve: download Stegsolve.jar (needs Java)
# bkcrack: build from source (ZipCrypto known-plaintext)
```
On this Windows machine without Kali: `binwalk`, `exiftool`, `steghide`, `zsteg`, `stegseek` all run
under WSL; `exiftool`/`ImageMagick`/`sox`/`Audacity` have Windows builds. Pure-Python (PIL, wave,
numpy) works anywhere for custom LSB.

## The master toolbox by job
| Job | Primary | Backup |
|---|---|---|
| Identify file / magic | `file`, hexdump | TrID |
| Carve embedded files | `binwalk -e`, `foremost` | `photorec`, manual hex |
| Metadata | `exiftool` | `mediainfo`, `pngcheck` |
| Strings/flags | `strings -n 6`, `grep -a` | ripgrep |
| PNG/BMP LSB | **zsteg -a** | stegsolve, PIL script |
| JPEG embed/extract | **steghide**, outguess | jsteg, F5, jphide |
| Crack steghide pass | **stegseek** | stegcracker, stegbreak |
| Audio | Audacity/Sonic Visualiser, `sox` spectrogram | multimon-ng (DTMF), qsstv (SSTV) |
| Video | `ffmpeg` (frames+audio), `mkvextract` | `ffprobe` |
| Detect JPEG tool | `stegdetect` | StegSpy |
| Text/zero-width/whitespace | `stegsnow`, unicode/hex view | CyberChef |
| Archives/zip crack | `zip2john`+john, `fcrackzip`, bkcrack | 7z |
| Swiss-army online | **CyberChef**, **Aperi'Solve** (runs many tools at once) | StegOnline |

> **Aperi'Solve** is a web app that runs binwalk/zsteg/steghide/exiftool/strings/bit-planes
> automatically on an uploaded image — a great first shot for image challenges when allowed.

## The CTF layered workflow (run on EVERY file, including extracted ones)
```
1. file X; exiftool X; strings -n6 X | grep -i flag
2. binwalk X        → if embedded: binwalk -e X  (or unzip X)   → recurse into outputs
3. hex header/trailer: xxd X | head ; tail -c 64 X | xxd        → data past EOF?
4. carrier-specific:
     PNG/BMP/GIF → zsteg -a X ; stegsolve (planes, data-extract)
     JPEG        → steghide extract -sf X [-p ''] ; stegdetect X ; outguess -r X out
     WAV/audio   → Audacity spectrogram ; steghide extract -sf X ; multimon-ng/qsstv
     text        → cat -A ; non-ASCII/zero-width scan ; stegsnow -C
5. need a password? reuse strings/EXIF/filename/challenge-theme words; else stegseek X rockyou.txt
6. decode payload: base64/hex/rot13/zlib ; grep flag format again
7. nested? repeat 1–6 on whatever came out
```

## Common CTF challenge patterns → first move
| Symptom / prompt hint | Likely trick | First move |
|---|---|---|
| "nothing hidden here" PNG, size large | appended file | `binwalk -e` / `unzip` |
| image looks normal, lossless | LSB | `zsteg -a` / stegsolve |
| JPEG + a word in the description | steghide w/ that passphrase | `steghide extract -p <word>` |
| "listen closely" / audio | spectrogram text or DTMF/SSTV | Audacity spectrogram |
| image slightly short/cut off | PNG IHDR height shrunk | edit IHDR height, fix CRC |
| given original + modified | diff | `compare` / PIL pixel diff |
| garbled text / invisible chars | zero-width / whitespace | unicode hex view / stegsnow |
| pcap with empty payloads | network covert channel | `tshark -T fields -e <hdr field>` |
| .docx/.xlsx/.pdf | container parts | `unzip` / `pdf-parser` |
| two-in-one file | polyglot | `binwalk`, open as both types |
| password-zip inside | zip crypto | bkcrack (known-plaintext) / zip2john |

## Minimal Python LSB extractor (custom orders)
```python
from PIL import Image
im = Image.open("x.png").convert("RGBA")
px = list(im.getdata())
bits = []
for p in px:                     # try channel subsets / orders as needed
    for c in p[:3]:              # R,G,B (add alpha or reorder to experiment)
        bits.append(c & 1)       # LSB; use (c>>k)&1 for other planes
# pack MSB-first (try LSB-first too)
bs = bytes(int("".join(map(str,bits[i:i+8])),2) for i in range(0,len(bits)//8*8,8))
print(bs[:200])
```
Vary: channel set/order, bit index, MSB-vs-LSB-first, row- vs column-major, start offset. If zsteg
and stegsolve both miss it, a custom order like this usually wins.

## Golden rules
- Cheap layers before exotic ones (append/carve/metadata/strings → then LSB/DCT/spectrogram).
- After every extraction, `grep` for the flag format **and** its base64/hex/rot13 encodings.
- Nesting is normal — re-run the whole workflow on each artifact you pull out.
- The passphrase is usually *in the challenge* (text, EXIF, filename, a sibling file) before it's in
  rockyou. Look before you brute.
