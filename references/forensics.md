# Forensics — Approach Guide

Derived from *Handbook for CTFers* Ch.9.4. Forensics = systematic extraction. Know the standard
operations per artifact type and run them in order.

## Traffic analysis (pcap)
- Tools: Wireshark / tshark.
- Standard operations: inspect the protocol hierarchy, **follow TCP/HTTP streams**, filter by
  protocol, **export/extract transferred files (objects)**, search packet bytes for the flag format.
- Special traffic: USB HID (keystrokes), TLS (decrypt with provided key/secrets), DNS tunneling,
  ICMP data, industrial/other protocols — recognize the type, then decode it.
- **802.11 (WiFi) capture** (`capinfos` says "IEEE 802.11"): crack the WPA/WPA2 handshake — see
  `references/wifi-wpa-handshake.md` and the worked example `writeups/ctfroom-pcapture.md`.

## Memory image forensics
- Tool: Volatility (profile/OS first).
- Standard operations: list processes, dump a process, extract files, pull credentials, recover
  command history, carve artifacts (browser, clipboard, network connections).

## Disk image forensics
- Standard operations: identify the filesystem, mount read-only, carve files (foremost/binwalk),
  recover deleted data, inspect slack/unallocated space, check partitions.

## Mindset
Ask "what artifact is this, and what are its standard extraction steps?" Run them in order rather
than guessing. The flag is usually a recovered/extracted file or a string inside one — always grep
for the flag format (and its base64/hex forms).

## Tools to have (install in WSL)
`wireshark`/`tshark`, `volatility3`, `foremost`, `binwalk`, `scapy` (Python), `bulk_extractor`.
