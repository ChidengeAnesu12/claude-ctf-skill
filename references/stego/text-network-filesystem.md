# Stego — Text, Network Covert Channels, Filesystem & Containers

## Text / linguistic steganography
Hiding data in text or its encoding. Check for these when given a document, source file, or string:
- **Zero-width characters** — U+200B (ZWSP), U+200C/D (ZWNJ/ZWJ), U+FEFF (BOM), U+2060. Invisible
  in a normal view; encode bits by their presence/type. Reveal: paste into a hex/unicode viewer,
  or a zero-width decoder (e.g. 330k/zwsp tools, CyberChef "Remove/Find non-printable"). Script:
  list code points and map ZW chars to bits.
- **Whitespace steganography** — trailing spaces/tabs at line ends encode bits (tool: **stegsnow**,
  `stegsnow -C file.txt`; or SNOW). Look for lines with trailing whitespace (`cat -A`, `grep ' $'`).
- **Unicode homoglyphs / confusables** — Latin 'a' vs Cyrillic 'а'; variation selectors; combining
  marks. Detect by scanning for non-ASCII code points in supposedly-ASCII text.
- **Capitalization / word-choice / acrostic** — first letters of lines/words spell the message;
  bold/italic runs encode bits; synonym substitution. Read acrostically; check formatting runs.
- **Encoding stego** — the "text" is actually base64/base32/hex/Brainfuck/whitespace-Lang; see
  `misc.md`. Run CyberChef "Magic".

## Network covert channels (Mayer ch.8)
Covert channels hide data in *how* you communicate, not in a file. In CTF these appear in **pcap**
forensics challenges — cross-reference `forensics.md` (traffic analysis).
- **Storage channels** — stuff data into protocol fields that aren't normally meaningful:
  IP ID / IP TTL / IP flags / fragment offset, TCP ISN (initial sequence number) / reserved bits /
  options / window size, ICMP echo payload, DNS query names/subdomains (DNS tunneling), HTTP headers
  / cookies, unused/padding bytes. Extract by pulling that field across all packets and
  concatenating (tshark `-T fields -e <field>`).
- **Timing channels** — encode bits in inter-packet delays or ordering. Harder; look at timestamp
  deltas; threshold into bits.
- **Protocol/behavioral** — presence/absence of a packet type, port-knocking sequences.
- Workflow: in Wireshark, if payloads look empty/benign but the challenge screams "hidden", suspect
  a header field. `tshark -r cap.pcap -T fields -e ip.id` (or `icmp.data`, `dns.qry.name`) then
  decode the collected bytes (ASCII/base64).

## Filesystem & OS-level hiding
- **NTFS Alternate Data Streams (ADS)** (Raggo) — `file.txt:hidden` stores data invisibly; `dir`
  shows 0 bytes. Detect: `dir /r`, PowerShell `Get-Item -Stream *`, Sysinternals `streams.exe`,
  LADS/LNS. Read: `more < file.txt:hidden` or PowerShell `Get-Content -Stream`.
- **Slack space / unallocated** — see disk forensics; carve with foremost/photorec.
- **Hidden files/attributes**, extra partitions, files named to hide in plain sight.

## Archives & containers
- **Appended archive** — a ZIP/RAR concatenated after an image/other file; `binwalk -e`, or
  `unzip file.png` (ZIP central directory is read from the end, so it often just works).
- **ZIP encryption** — see `crypto.md`: ZipCrypto known-plaintext attack (**bkcrack**) if you know
  ~12 bytes of any contained file; else crack password (`zip2john` → john/hashcat, or `fcrackzip`).
- **Nested layers** — archives in archives, or a file whose extension lies. Re-run `file` and the
  full stego workflow on everything you extract.
- **Polyglots** — one file valid as two types (e.g. valid PNG *and* valid ZIP/PDF/HTML). Check both
  interpretations; `binwalk` reveals the second structure.
- **Office/PDF** — OOXML (.docx/.xlsx) are ZIPs: `unzip` and inspect parts, media, custom XML.
  PDFs: objects/streams can hide data — `pdf-parser`, `pdfdetach`, `binwalk`, `strings`;
  see `pdf` skill for structure.

## Quick cheats
```
cat -A file.txt | grep ' \$'            # trailing-whitespace stego
stegsnow -C file.txt                    # SNOW whitespace extract
python -c "print([hex(ord(c)) for c in open('f.txt',encoding='utf-8').read() if ord(c)>127])"  # non-ASCII/zero-width
tshark -r cap.pcap -T fields -e icmp.data   # pull a covert field
dir /r   (Windows)  /  Get-Item -Stream *   # NTFS ADS
unzip file.png ; binwalk -e file.png        # appended/polyglot archive
zip2john secret.zip > h ; john h            # crack zip password
```
