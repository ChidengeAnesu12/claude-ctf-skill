# WiFi WPA/WPA2 Handshake Cracking — Technique Note

Deep-dive for the "Traffic analysis" row in `forensics.md` when the pcap is an **802.11 (WiFi)**
capture. Authorized CTF practice only.

## When to suspect it
`capinfos`/`file` says **IEEE 802.11 Wireless LAN** (not Ethernet). The task is usually to
recover the Wi-Fi passphrase. The flag is often the passphrase itself (sometimes wrapped, e.g.
`CTF{passphrase}`).

## Triage (tshark, read-only)
- **SSID (network name):** `tshark -r f.cap -Y wlan.ssid -T fields -e wlan.ssid | sort -u`
  (tshark prints it hex-encoded — decode, e.g. `6a6f...` → "joesheer").
- **BSSID (AP MAC):** `-e wlan.bssid` alongside the SSID.
- **Handshake present?** `tshark -r f.cap -Y eapol | wc -l` — you need the 4-way handshake
  (EAPOL frames, ideally messages 1–4 / at least 2+3) to crack offline. No EAPOL = no crack.

## Why it's crackable
WPA/WPA2-PSK derives the key with PBKDF2-HMAC-SHA1(passphrase, SSID, 4096 iters). The captured
handshake contains a MIC computed with that key. So you can test any candidate passphrase
*offline* — derive the key, recompute the MIC, compare — no contact with the AP needed.

## Cracking
```
aircrack-ng -w /usr/share/wordlists/rockyou.txt -b <BSSID> capture.cap
```
`-b` pins the target AP; `-l out.txt` writes the key when found. On a hit: `KEY FOUND! [ ... ]`.

Faster with a GPU via hashcat:
```
hcxpcapngtool -o hs.22000 capture.cap      # convert the handshake
hashcat -m 22000 hs.22000 rockyou.txt      # add -r rules/best64.rule to mangle
```

## Timing reality (why WPA is slow)
PBKDF2's 4096 iterations make each guess ~4000+ hash ops → CPU does only a few thousand
keys/sec, so a full rockyou pass can be ~1–2 hours on CPU (seconds for a fast unsalted hash).
CTF passwords are usually common and hit early — but not always (e.g. "nanotechnology" sat deep
in rockyou and needed the full grind). If rockyou exhausts: rules/mangling, or a themed list.

## Tools
`capinfos`, `tshark`/`wireshark`, `aircrack-ng`, `hcxpcapngtool` + `hashcat`, `rockyou.txt`.
Worked example: `writeups/ctfroom-pcapture.md`.

## Defense (write-up note)
A single captured handshake + a weak/dictionary passphrase = compromise. Use a long random
passphrase, or WPA3 / 802.1X (EAP) instead of a shared PSK.
