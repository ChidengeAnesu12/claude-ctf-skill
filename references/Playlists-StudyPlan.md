# CTF Video Playlists — Index & Study Plan

The 7 playlists you gave me, identified by opening each in the browser. I can't watch the videos,
but the titles tell us exactly which challenges each covers — so this maps them to our approach
guides and gives a study order. **6 of 7 are picoCTF Web; 1 is stego/forensics.**

## The playlists

| # | Channel | Title | Videos | Level | Category |
|---|---------|-------|:--:|-------|----------|
| 1 | HxN0n3 | steganography challenge related CTF writeup | 15 | mixed | **Stego / Forensics** |
| 2 | HackHunt | picoCTF Web Exploitation Walkthrough (Beginners) | 35 | beginner | Web |
| 3 | John Hammond | PicoCTF 2022 Web | 10 | beginner | Web |
| 4 | hexdump | Web Exploitation (concepts course) | 13 | foundations | Web |
| 5 | LearnCyberSecurity | picoCTF Web Exploitation (Medium) | 17 | medium | Web |
| 6 | CTF Diary Indonesia | Web Exploitation (picoCTF 2021–2025) | 57 | beg→med | Web |
| 7 | Evandita Wiratama | Web Exploitation CTF Training | 7 | intro | Web |

Playlist 4 (hexdump) is the odd one out and the best starting point: it teaches **concepts and
methodology** (Burp, enumeration, each vuln class) rather than solving named challenges. Watch it
first for the mental model, then use the picoCTF playlists to see the model applied.

## What they teach, grouped by technique → our guide

Because the same picoCTF challenges recur across playlists 2,3,5,6,7, the real structure is by
**technique**. Each row points to the approach guide under `.claude/skills/ctf/references/`.

### Recon / client-side (start here — "found, not hacked") → `web.md`, `solver-mindset.md`
- **Source & comments:** Inspect HTML, Insp3ct0r, includes, Unminify, WebDecode, Search Source
- **Secrets in client JS:** Local Authority, Login, Findme
- **robots.txt:** where are the robots, Roboto Sans
- **Hidden directories/files:** Secrets, Scavenger Hunt, head-dump
- **Bookmarklet** (JS in a bookmark), **MatchTheRegex** (regex)

### HTTP headers & cookies → `web.md`
- **Cookie tampering:** Cookies, Power Cookie, Most/More Cookies, Cookie Monster, Logon
- **Header manipulation:** GET aHead, picobrowser, Who Are You?, IntroToBurp, dont-use-client-side,
  It is my Birthday, North-South

### Auth, JWT, brute force & rate limits → `web.md`
- **JWT:** JaWT Scratchpad, JAuth, Java Code Analysis (weak JWT)
- **2FA / sessions:** IntroToBurp (2FA), No FA, Old Sessions (session fixation), Hashgate (IDOR)
- **Brute force / rate-limit bypass:** Crack the Gate 1 & 2, Credential Stuffing, Fool the Lockout

### SQL / NoSQL injection → `web.md`, `crypto.md` (encoding of payloads)
- **SQLi:** SQLiLite, More SQLi, Irish-Name-Repo 1/2/3, SQL Direct, Secret Box, Startup Company,
  Web Gauntlet 1/2/3 (filter bypass)
- **NoSQL:** No SQL Injection

### File upload, command injection & RCE → `web.md`
- **Upload webshell:** Trickster, byp4ss3d, n0s4n1ty 1
- **Command injection:** CaaS
- **Code eval RCE:** 3v@l (Python eval), Reverse Shell

### Path traversal / LFI → `web.md`
- Forbidden Paths, Path Traversal (+ challenge)

### Template injection (SSTI) → `web.md`
- SSTI1, SSTI2

### XXE & deserialization → `web.md`
- SOAP (XXE), Super Serial (PHP deserialization)

### WebAssembly / client reversing → `reverse.md`
- Some Assembly Required 1/2/3

### Realtime / misc → `web.md`, `misc.md`
- WebSockFish (websockets), Pachinko (many requests), Apriti sesamo, DNS Zone Transfer

### Steganography & forensics (playlist 1) → `stego.md`, `forensics.md`
- Image stego with steghide/binwalk, LSB extraction, EXIF, grep-for-flag; plus mixed-category
  writeups (crypto, rev, forensic, OSINT, misc). Good for the layered stego workflow.

## Recommended study order
1. **hexdump "Web Exploitation" (playlist 4)** — the concepts and Burp workflow. Foundation.
2. **Recon/client-side challenges** (any of 2/3/6/7) — build the "check the client first" habit.
3. **Cookies & headers**, then **SQLi**, then **upload/RCE**, then **SSTI/XXE/JWT** — in that order
   of difficulty, matching our `web.md` class checklist.
4. **Some Assembly Required** (WASM) when you want a taste of reversing.
5. **Playlist 1 (stego)** as a separate track for Misc/Forensics.

For each challenge: **try it yourself first** on play.picoctf.org (it's free and the challenges are
still up), run `/ctf` with me in `hint` or `walkthrough` mode, and only watch the video afterward to
compare approaches. Watching before trying teaches far less.

## How to use the videos well
Don't copy commands — watch the **decision points**: why they tried X before Y, what made them
abandon an idea, which observation flipped their hypothesis. See `references/solver-mindset.md`.
