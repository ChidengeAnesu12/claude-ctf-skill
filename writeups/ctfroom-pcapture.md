# CTFRoom — "pcapture" (Forensics / WiFi WPA handshake)

Worked example for `references/wifi-wpa-handshake.md`. Practice challenge; passphrase redacted.

## Challenge
A `.cap` file, no description. Recover the hidden flag.

## Recon
- `capinfos` → **IEEE 802.11 Wireless LAN** capture (WiFi, not Ethernet) — that alone sets the
  category.
- `tshark -Y wlan.ssid` → SSID hex `6a6f657368656572` → **"joesheer"**; BSSID **e4:95:6e:45:90:24**.
- `tshark -Y eapol | wc -l` → 13 EAPOL frames → **4-way handshake captured** → offline-crackable.

## Method
WPA2-PSK key = PBKDF2-HMAC-SHA1(passphrase, SSID, 4096). The handshake's MIC lets you test
candidates offline:
```
aircrack-ng -w /usr/share/wordlists/rockyou.txt -b e4:95:6e:45:90:24 pcapture.cap
```
→ `KEY FOUND! [ <passphrase> ]`.

## Notes
- The passphrase was NOT in rockyou's common head — the full ~14M-word grind was needed
  (~1–2 h on CPU). Don't assume failure early; WPA is slow (PBKDF2), not stuck.
- A GPU + hashcat `-m 22000` (via `hcxpcapngtool`) is far faster when available.

## Flag / answer
`<passphrase>` (redacted) — the recovered Wi-Fi passphrase, submitted by hand.

## Lessons / fix
- One captured handshake + dictionary passphrase = full compromise.
- Use a long random passphrase, or WPA3 / 802.1X instead of a shared PSK.
