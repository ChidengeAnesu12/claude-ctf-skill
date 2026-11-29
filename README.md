# claude-ctf-skill

A Claude Code skill: a **CTF advisor & walkthrough coach** for every category — web, crypto,
reverse engineering, pwn, forensics, steganography, OSINT, and misc.

Invoke with `/ctf` (or just start working a CTF challenge). It runs an intake → triage → coaching
loop with three modes (`hint` / `walkthrough` / `solve`) and a 5-level hint ladder, and pulls in
per-category **approach guides** (workflow and mindset, not payload dumps).

## Contents
- `SKILL.md` — the advisor engine (intake, triage, coaching loop, hint ladder, wrap-up)
- `references/` — approach guides:
  - `web.md`, `crypto.md`, `reverse.md`, `pwn.md`, `forensics.md`, `stego.md`, `osint.md`, `misc.md`
  - `solver-mindset.md` — the live problem-solving loop experienced solvers use
  - `tools.md` — when/how to use Kali tools (nmap, ffuf, sqlmap, hashcat, binwalk…) and Burp Suite
  - `Handbook-Methodology.md` — cross-category overview distilled from *Handbook for CTFers* (Nu1L Team)
  - `Playlists-StudyPlan.md` — picoCTF/stego video playlists grouped by technique

## Install on another machine
Clone directly into your Claude Code **user skills** folder so `/ctf` works in every project:

**Windows (PowerShell or Git Bash):**
```
git clone https://github.com/ChidengeAnesu12/claude-ctf-skill.git "$HOME/.claude/skills/ctf"
```

**macOS / Linux:**
```
git clone https://github.com/ChidengeAnesu12/claude-ctf-skill.git ~/.claude/skills/ctf
```

Then start a new Claude Code session and type `/ctf`. (Skills load at startup, so it appears in the
next session.)

To update later: `cd ~/.claude/skills/ctf && git pull`.

## Scope
For **authorized** CTF practice only — practice platforms, live competitions, or systems you own.
The skill enforces a scope check before advising.
