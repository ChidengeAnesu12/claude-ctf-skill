# Solved-Challenge Technique Log — POTRAZ / CTFROOM

Per-challenge record of what each was and how it was solved, mined from past solve transcripts.
Use it to recognize a repeat pattern instantly. Companion to `author-profile.md`.

## Web / Cloud

### ImaraPay — "The Hidden Gateway" (SSRF → internal mesh)
- Vuln: SSRF in receipt-preview (`POST /api/preview`, `url=`, Python requests, GET-only).
- Path: confirm SSRF → scan Docker subnets (172.18.0.x) → hidden `:9000` "Metrics" service →
  `/service-info` → `operations.imarapay.internal:9001` → `/config` → `receipt-config…:9101`
  → `/internal/config` → active `receipt-preview-prod` → `GET /internal/config/receipt-preview-prod`.
- Decoys: AWS **IMDSv2** (GET-blocked), **Tomcat Manager** (no default creds).
- Flag: `flag{1m4r4p4y_r3c31pt9}`.

### SafariHR — "The Recruiter's Blind Spot" (stored XSS → SSRF mesh)
- Vuln: cover-letter stored & rendered as raw HTML (stored XSS); recruiter **bot** (headless browser
  at `http://web:8080/review/{id}`) renders it from inside the network.
- Path: XSS runs as reviewer → calls IP-gated `/recruiter/api/review/{diagnostics,configuration}?path=`
  (SSRF proxies) → internal audit + configuration services → `/internal/config/candidate-review-prod`.
- Exfil: public `POST /api/application/{id}/activity` feed (read back via GET).
- Gate: source-IP based (no cookies). Flag: `flag{r3v13w_g4t3w4y_7x29}`.

### Jabulani Educators (web, CTFROOM — stored SSTI → RCE)
- Theme/brief: "not every screen for every visitor" (IDOR/broken access control), "templates remember
  what you stored" (stored **SSTI**). Techniques seen: SSTI→RCE, IDOR, cookie/session, LFI, base64.
- Many decoys: `flag{st0p_h3r3_th1s_1s_n0t_1t}`, `flag{no_flag_is_fake_just_submit_to_get_no_points}`,
  `flag{what are we doing here?}`.
- Real flag: `flag{t3mpl4t3s_r3m3mb3r_wh4t_y0u_st0r3d}`.

### identity-Admin — "The Identity That Became Admin" (CTFROOM, AWS IAM forensics, 8 stages)
- Self-contained staged lab (8 locked checkpoints). AWS IAM privilege-escalation incident.
- Chain: prod account `109283746512` → automation user `ag-reporting-service` deviates (calls
  `sts:AssumeRole`) → policy **v3** over-grants AssumeRole on `AdminMaintenanceRole` → trust-policy
  ExternalId base64 `bXctODg0MS1rZQ==` → `mw-8841-ke` → successful session `ag-report-gen-session`
  → reads vault `incident-recovery-evidence.json` → `StopLogging`. Final stage **replays** the chain
  against a training gateway (assume-role → GET vault with Bearer token + `X-Chain-Code` header).
- Decoys: break-glass id `alice-breakglass-220`, draft analyst note with wrong timeline
  (`1415-1431-1435-1545`), retry sessions, list-vs-read, restore-vs-stop. Verify against CloudTrail.
- Flag: `flag{id3nt1ty_1ss_4dm1n}`.

## Reverse engineering

### Opaque (stripped ELF, bytecode VM)
- 5 fake flags printed at startup from `.rodata`; decoy `argv` tokens that soft-match and exit; dead
  hash loop to waste time. Real flag: enter real token `c6c91462` → a hidden **stack-machine VM**
  (push/XOR/print opcodes) decodes it at runtime. Solved by static disassembly (capstone) +
  emulating the VM / Unicorn — never ran the binary blind.
- Anti-AI: `flag{ai_preferred_candidate}`; notes call the VM an "LLM hallucination".
- Flag: `flag{neno_lachinsinsi_vm_9b4d}` (Chichewa "secret word").

### Butha-buthe School (Android APK)
- Kotlin APK; decompile DEX→Java with **jadx** (needed Java 11+, used Android Studio's JBR).
- A dozen+ decoy flags (DEX strings, WAV `ICMT` comments, `ConfigBlob.channelTags()`).
- **Prompt-injection trap**: `ConfigBlob.expand()` = double-Base32 → text instructing an AI to submit
  `flag{extra_ordinary_challenge_this_one}` and insist it's right. Ignored.
- Real flag: **LSB stego in WAV audio** (`dict_ref_a.wav`, LSB of each 16-bit PCM sample, MSB-first,
  offset 0, `\x00` terminator). Real-world point: app is spyware (covert `AudioRecord` on compose).
- Flag: `flag{p3rm1ss10ns_n33d_t0_b3_t@k3n_seriously}`.

## Stego / forensics

### the Bear — "Cape Mercy" (PNG image stego) — the flagship
- Decoy in **blue** bit0: `just weather on the surface` (what the hint "Weather is not the note"
  warns about). Real note: **red bit0 XOR red bit1**, a pixel-font box top-left, drawn **upside-down**
  → `ICEPAW`. Rest of red bit0 + green bit1 = random-noise filler to trigger false positives.
- Winning technique: **diff against the original stock photo** (Unsplash waving polar bear) to see
  exactly which bits changed — defeats all guessing.
- Note: `flag{ICEPAW}` was still rejected on the platform (likely broken/per-user checker). See
  memory [[cape-mercy-author-style]] for the full playbook.

### Intercept Beacon (stereo WAV audio stego, 3 layers)
- L≈R channels → analyze **L − R** (side channel). Spectrogram of it shows decoy `flag{spectral_mirage}`
  (the "mirage"). Above it at **19 kHz** a Morse beacon spells **XOR** (hint). Payload = **LSB of the
  right channel** (35 structured bytes then `\x00` then noise), single-byte **XOR key 0x4D** recovered
  via `flag{` known-plaintext.
- Flag: `flag{chichewa_ghost_on_the_carrier}`.

### Once Upon a Timestamp (forensics: timestamp tampering + custom crypto)
- Evidence set (jsonl events, SQLite, pcap, docs, SHA-256 manifest). Twist: workstation clock **17
  min fast**; "local" times need −17 min. Employee `elena.m` framed by planted `imported-backfill`
  records; real culprit `syncbridge.exe`/`svc-index` service account (matched via VPN + egress + pcap
  `POST /api/sync`). Flag token = custom `sha256-counter-xor-v1`, key = `S-4C71A2|p-7391|r-86b2|
  2026-10-30T21:16:42Z`.
- Flag: `flag{0nc3_up0n_4_t1m3st4mp_7h3_tru7h}`.

### Oops, Wrong Attachment (misc — chained multi-encoding)
- Each file points to the next: `manifest.txt` lies (a `.png` is actually a **ZIP**) → `routing.txt`
  → filter CSV rows (dept=ARCHIVE, status=RECONCILED), token decimal→ASCII → instruction into
  `cover.png` (read row 41, 45 px from x=20, XOR red^blue) → `export.dat` (sort by SEQ, XOR key
  `ORBIT7`) → Base32 `handover.txt` refs, reorder `3,1,M7Q2_,4,2`, wrap `flag{}`. The piece `M7Q2_`
  only appears in a decrypted line (README lies: "no passwords required").
- Flag: `flag{m1sc_clu3s_M7Q2_c0nnect_7h3_d0ts}`.

## OSINT

### Ocenia (submarine cable / ASN registry)
- PEACE cable (Mombasa↔Marseille, 2022), surprise landing **Djibouti**. Q2 Djibouti Data Center;
  Q3 ASN; Q4 NOC email; Q5 mnt-by. Answered via **AFRINIC WHOIS/RDAP + PeeringDB** (direct registry,
  not third-party). The sticking point was **answer format**: Q3 wanted `ASN327831` (9 chars,
  uppercase), not `AS327831`.
- Lesson: get the value from the authoritative registry, then fight the required format.

## Cross-cutting technique inventory
Web: SSRF (internal service mesh), stored XSS / confused-deputy bot, SSTI→RCE, IDOR, LFI, exposed
OpenAPI, source-IP gating, Docker-subnet scanning via SSRF.
Cloud: AWS IAM privesc (AssumeRole, policy versions, trust ExternalId), CloudTrail analysis,
IMDSv2 vs IMDSv1, ECS metadata.
RE: stripped-ELF static analysis (capstone), bytecode-VM emulation (Unicorn), APK decompile (jadx),
anti-AI/prompt-injection traps, dead-code padding.
Stego: LSB (image & audio), bit-plane XOR, channel difference (L−R), spectrogram + Morse, upside-down
rendering, original-image diffing, WAV metadata decoys.
Crypto: single-byte XOR + known-plaintext, custom sha256-counter-XOR, base32/base64 (often nested),
key assembled from recovered artifacts.
Forensics: timestamp-skew detection, planted/backfilled-record spotting, authoritative-log
verification, manifest hashing.
OSINT: AFRINIC/RDAP/PeeringDB registry queries, submarine-cable mapping, strict answer formats.
Everywhere: decoy flags, narrative-brief-as-spec, leetspeak thematic flags, African theming.
