# Solver Mindset — how experienced CTFers work a challenge live

This captures the *live problem-solving loop* you see in good CTF walkthrough videos (the picoCTF
Web and stego playlists the user is studying). The per-category files say *what* techniques exist;
this says *how to think* while solving. It applies on top of any category guide.

## The loop they actually run
1. **Read the prompt twice.** The title and description are hints — a pun, a tool name, a cipher
   name, a version number. Note the **flag format** immediately.
2. **Recon before action.** Look at everything handed to you first: view-source, headers, cookies,
   provided files, `file`/strings. Don't touch inputs until you know the stack.
3. **Form one hypothesis at a time.** "This looks like X." Name the class out loud.
4. **Cheapest test first.** Confirm or kill the hypothesis with the smallest possible probe before
   building anything.
5. **Change one variable at a time.** When something moves, note exactly what caused it.
6. **Escalate from manual → scripted.** Once the manual step works, wrap it in a script so it's
   repeatable and tweakable.
7. **When stuck ~15–20 min, re-read the prompt and re-triage.** Fixation is the #1 time sink.
   Back out and ask "what else could this be?"

## Habits that separate strong solvers
- **They narrate their reasoning** ("I see a cookie that's base64 — let me decode it"). Observation →
  meaning → next move. Copy this; it prevents flailing.
- **They trust the recon.** Most beginner picoCTF web solves are *found*, not *hacked*: a comment,
  a `/robots.txt`, a hidden field, a client-side check, an exposed `.git`.
- **They check the client first on web.** HTML comments, JS logic, disabled buttons, cookies,
  localStorage — the answer is often already in the browser.
- **They diff.** Compare the normal response to the tampered one; the difference is the signal.
- **They keep notes** of what's been tried, so they never repeat a dead end.
- **They read error messages literally** — stack traces, SQL errors, and framework banners hand you
  the next step.
- **They know the tool exists before they need it** (CyberChef, DevTools, `curl`, Burp Repeater,
  `exiftool`, `binwalk`) so they reach for the right one fast.

## picoCTF-web specific pattern (covers playlists 2–7)
Typical beginner→medium web solve order: view source / comments → cookies & requests in DevTools →
`robots.txt` / common paths → client-side logic or hidden params → then a real server-side class
(SQLi, command injection, LFI, SSTI, upload). Start at the top; escalate only when it's clean.

## Stego specific pattern (covers playlist 1)
`file` → look for appended/embedded files (carve) → metadata (exif) → LSB / bit-planes → audio
spectrogram if audio → grep every extracted blob for the flag format and its base64/hex forms.
Exhaust the easy layers before the exotic ones. (See `stego.md`.)

## What to take from the videos
When you watch them, don't just copy the commands — watch the **decision points**: why they tried
X before Y, what made them abandon an idea, which observation flipped their hypothesis. That
transferable judgment is the real lesson; the specific payload is not.
