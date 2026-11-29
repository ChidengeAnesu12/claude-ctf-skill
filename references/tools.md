# Tooling — Kali tools & Burp Suite (when to reach for what)

How to use the common offensive-CTF toolset. **CLI tools** I can run directly via Bash/WSL once
installed; **Burp Suite** is a GUI app — I guide you through it or replicate its actions with
`curl`/`ffuf`/Python. Only ever against authorized CTF targets (see the scope check in SKILL.md).

## Getting the tools (this machine: Windows + Docker + WSL)
Preferred: **WSL Kali** (full suite, integrates with the filesystem). User runs (interactive — it
asks for a username/password and may need a reboot):
```
wsl --install -d kali-linux         # then open "kali-linux", set user/pass
sudo apt update && sudo apt install -y kali-linux-headless   # big; or install tools individually
```
Install individual tools instead of the metapackage to save space:
```
sudo apt install -y nmap gobuster ffuf sqlmap hydra john hashcat \
  binwalk exiftool steghide foremost netcat-openbsd dirb nikto whatweb seclists
pip install pwntools pycryptodome requests
```
Alternative: **Docker Kali** (ephemeral): start Docker Desktop, then
`docker run -it --rm kalilinux/kali-rolling` and `apt install` inside.
From Git Bash I invoke WSL tools as: `wsl <tool> <args>` (or run inside the Kali shell).

## Web recon & enumeration
| Job | Tool | Typical use |
|---|---|---|
| Port/service scan | **nmap** | `nmap -sC -sV -p- <host>` (scripts + versions, all ports) |
| Directory/file brute | **gobuster / ffuf / dirb** | `ffuf -u http://host/FUZZ -w <wordlist>` |
| Tech fingerprint | **whatweb / nmap** | identify server, framework, CMS |
| Vuln scan (web) | **nikto** | quick server misconfig/known-file scan |
| Wordlists | **seclists** | `/usr/share/seclists`, `/usr/share/wordlists/rockyou.txt` |

## Web exploitation
| Job | Tool | Note |
|---|---|---|
| SQL injection | **sqlmap** | confirm/automate after you've found the injection by hand |
| Intercept/modify requests | **Burp Suite** | see Burp section below |
| Scripted requests | **curl / Python requests** | the workhorse for solve scripts & header control |
| Header/UA control, no HTTPS-upgrade | **curl** | `curl -A`, `-H`, `-b`, `-i` |

## Password / hash cracking
| Job | Tool | Note |
|---|---|---|
| Hash cracking (GPU) | **hashcat** | `hashcat -m <mode> hash.txt rockyou.txt` |
| Hash/credential cracking (CPU) | **john** | `john --wordlist=rockyou.txt hash.txt` |
| Online login brute | **hydra** | authorized targets only; `hydra -l user -P list host http-post-form ...` |
| Identify a hash | **hashid / hash-identifier** | pick the right mode first |

## Forensics / stego / misc
| Job | Tool |
|---|---|
| Carve embedded files | **binwalk**, **foremost** |
| Metadata | **exiftool** |
| Image stego | **steghide**, **zsteg**, **stegsolve** |
| PCAP | **wireshark / tshark** |
| Memory image | **volatility3** |

## Reverse / pwn
`gdb` + **pwndbg/GEF**, **radare2/cutter**, **ghidra**, **pwntools**, **ROPgadget/ropper**,
**one_gadget**, **patchelf** — see `reverse.md` and `pwn.md`.

## Burp Suite (GUI — how we actually use it)
Burp is interactive; I can't click its windows from a shell. Two ways to work with it:

**A) You drive Burp, I coach (walkthrough).**
1. Install Burp Suite Community (Windows native download) and start it (Temporary project → defaults).
2. Proxy tab → Proxy listener on `127.0.0.1:8080`. Point your browser there (use Burp's bundled
   browser, or FoxyProxy, or set the system proxy).
3. **Intercept** on → browse the target → requests pause in Burp so you can read/modify them.
4. Send an interesting request to **Repeater** (Ctrl+R) to tweak and resend by hand — the core loop.
5. Use **Decoder** (base64/url/hex), **Comparer** (diff two responses), and **Intruder** for
   position-based fuzzing (Community is rate-limited; for speed use ffuf instead).
I tell you what to change and what to look for in each response.

**B) I replicate the Burp action on the CLI (solve).**
Most Repeater/Intruder work maps to `curl` or a small Python `requests` script:
- Repeater single tweak → one `curl` with the modified header/body.
- Intruder fuzz → `ffuf` or a Python loop over a wordlist.
- Decoder → CyberChef or Python.
This is faster and scriptable; I use it unless the challenge specifically needs the GUI.

## Rule of thumb
Find the bug **by hand** first (understand it), then bring in the heavy tool (sqlmap, hashcat,
ffuf, Intruder) to automate the grind. Tools confirm and scale; they don't replace understanding.
