# Handbook for CTFers — Methodology & Approach (extracted)

A distillation of *how the Nu1L Team approaches challenges* in each category, derived from the
book's structure. This is the **workflow and mindset**, not a payload dump — use it as a decision
map, then go to the book's section (page numbers in parentheses) for the full technique.

---

## The author's overall philosophy

Running through every chapter:

1. **Information gathering comes first and matters most.** (Ch.1 opens the whole book with it.)
   Before attacking anything, enumerate what you can see: files, directories, banners, source,
   versions. Most "clever" solves are really just thorough recon.
2. **Identify before you attack.** Every category starts with a *recognition* step — identify the
   encoding, the cipher mode, the algorithm by its constants, the file type by its magic bytes,
   the vuln class by the code pattern. Picking the wrong class wastes the most time.
3. **Read the source / decompile fully.** The bug is almost always *in what they gave you*. The
   book leans heavily on reading provided code and worked real-challenge examples.
4. **Learn from worked examples.** Each topic is followed by named real CTF challenges solved
   end-to-end. The intended study method is: read the technique, then trace it through the example.
5. **Bypass thinking.** Nearly every Web/Pwn section has a "…Bypass" subsection. The mindset is:
   assume a filter/mitigation exists, then systematically enumerate ways around it.
6. **Script your solve.** Reverse/Pwn/Crypto all converge on writing a reproducible solver
   (angr, pwntools, Python math) rather than manual one-offs.

---

## Chapter 1–3: Web — approach

**Step 1 — Information gathering (1.1, p.17):** sensitive directories, backup files (`.bak`, `~`,
`.swp`, `.git`), banner/version fingerprinting. Decide the stack before testing anything.

**Step 2 — Map inputs to sinks.** For each user input, ask which dangerous operation it can reach.
The book organizes Web as a catalog of vuln classes; treat it as a checklist:

- **SQL injection (1.2):** classify first — numeric vs character, UNION vs boolean-blind vs
  error-based — then find the injection point (SELECT/INSERT/UPDATE/DELETE each behave differently).
- **Arbitrary file read (1.3):** know the common trigger points (language, middleware, client) and
  the standard read paths (Linux vs Windows). 15 worked examples.
- **SSRF (2.1):** detect → probe internal assets → extend reach (Gopher) → defeat restrictions
  (302 redirect, URL-parser confusion, DNS rebinding).
- **Command execution (2.2):** principle → bypass (missing spaces, blacklisted keywords, no-echo).
- **XSS (2.3):** types → tricks → filter bypass, driven by an "admin bot visits your input" model.
- **File upload (2.4):** a layered bypass tree — truncation, suffix blacklist vs whitelist, parser
  quirks, access-forbidden bypass, image-check bypass, temp-file and ZIP tricks.
- **Deserialization (3.1 PHP, 10.2 Java):** recognize the serialized blob, find a gadget/magic
  method chain, deliver it (incl. Phar for PHP).
- **Python security (3.2):** sandbox escape, format-string/template injection (SSTI), XXE, pickle.
- **Logic flaws (3.4):** race conditions, order/price tampering — bugs in business logic, not syntax.

**Mindset:** every defense has a bypass subsection — always assume a filter and enumerate around it.

---

## Chapter 4: APK — approach

1. Understand structure (APK/DEX format, the four components).
2. Pick the tool for the layer: **JEB/jadx** for Java/smali, **IDA** for native `.so`,
   **Frida/Xposed** to hook at runtime.
3. Expect **anti-debugging and packing** — unpack by dumping memory from the running process,
   patching the source, or reconstructing the DEX.
4. Worked examples center on OLLVM-obfuscated native code and anti-debug/anti-VM.

---

## Chapter 5: Reverse Engineering — approach

The core RE loop:

1. **Triage the binary:** format, arch, stripped?, packed?, language.
2. **Static first (5.2):** IDA + HexRays decompiler. Find `main` → the check function → work
   backward from the success string. Rename as you understand.
3. **Dynamic when needed (5.3):** OllyDBG/x64DBG/GDB/IDA debugger — break at the compare, watch
   registers/memory. `ltrace`/`strace` often reveal the comparison instantly.
4. **Identify algorithms (5.4):** by special constants (crypto S-boxes, magic numbers), by
   characteristic operations, by third-party library signatures.
5. **Defeat protection (5.5):** anti-static, encryption, anti-debug, OLLVM.
6. **Know language-specific reversing (5.6):** Rust/Go/C#/Python/MFC each have their own tells.
7. **Modern techniques (5.7):** **symbolic execution with angr** to solve constraint checks
   automatically; **binary instrumentation with Pin** to count/trace instructions (side-channel
   on per-char checks).

**Mindset:** turn the check into something you can invert or solve — by hand, with angr, or z3.

---

## Chapter 6: Pwn — approach

The book's learning path (6.1.2, "How to Learn PWN") → build from primitives up:

1. **Foundations:** syscalls vs function calls, ELF structure, GOT/PLT, and the mitigations
   (ASLR, NX, canary, RELRO, PIE) — you exploit by defeating these one at a time.
2. **Bug classes in order of difficulty:** integer overflow → stack overflow → ROP →
   format string → heap.
3. **Heap (6.6):** the deepest section — build a glibc debug environment, then learn each
   technique against a specific allocator behavior, tracking the glibc version (tcache changed
   everything in 2.26+, 2.29 hardening).
4. **Kernel & Windows (6.7–6.9):** same mindset applied to kernel drivers and Windows internals.
5. **CTF → real world (6.10):** the bridge from challenge to actual vuln research.

**Mindset:** identify the primitive you get (read/write/where), then chain primitives into
control of execution. Always match your local libc to the remote.

---

## Chapter 7: Crypto — approach

1. **Encoding (7.1):** rule out encodings first (Base family, others) — it's often not "crypto."
2. **Classical (7.2):** linear maps, substitution, shifts — identify by structure/charset.
3. **Block ciphers (7.3):** identify the **mode** (ECB/CBC/OFB/CFB/CTR) — the mode is the
   vulnerability. ECB block leaks, CBC bit-flipping & padding oracle, etc. Then DES (Feistel)
   and AES (finite-field) internals for the harder attacks.
4. **Stream (7.4):** recover generator state — LCG and LFSR from known output, RC4 weaknesses.
5. **Public key (7.5):** RSA is a *menu of attacks selected by the parameters* (small n, small e,
   shared factors, etc.); discrete-log systems (ElGamal/ECC) solved by DLP algorithms.
6. **Other (7.6):** Diffie-Hellman, hash length-extension, Shamir secret sharing.

**Mindset:** the primitive is rarely broken — look for the *misuse* (reused nonce/key, bad mode,
tiny parameters, oracle). Then write the math as a `solve.py`.

---

## Chapter 8: Smart Contracts — approach

Understand the EVM/Ethereum model and tooling (Remix), then look for contract logic flaws
(the "AirDrop" example). Approach is reading Solidity for logic/economic bugs on-chain.

---

## Chapter 9: Misc — approach

- **Steganography (9.1):** a layered search — file concatenation/carving first, then EXIF, then
  LSB in images, then blind watermarks. Always check "is there another file hidden inside this one?"
- **Encrypted archives (9.2):** known-plaintext and other ZIP-crypto weaknesses.
- **Forensics (9.4):** three sub-disciplines, each with "common operations":
  - **Traffic (pcap):** Wireshark/tshark — follow streams, extract files, decode special protocols.
  - **Memory images:** Volatility-style process/file/credential extraction.
  - **Disk images:** mount, carve, recover deleted data.

**Mindset:** forensics is systematic extraction — know the standard operations per artifact type
and run them in order.

---

## Chapter 10: Code Auditing — approach

The skill that underpins Web challenges: given a codebase, find the bug.
- **PHP (10.1):** set up the environment, then a structured audit method (trace tainted input to
  sinks), with worked examples.
- **Java (10.2):** servlets → serialization → deserialization gadget chains → expression injection
  (the Struts S2-045 walkthrough) → JNDI injection and ysoserial/marshalsec tooling.

**Mindset:** audit = data-flow from source (user input) to sink (dangerous call), plus knowing the
framework's magic.

---

## Chapter 11: AWD (Attack-with-Defense) — approach

Live format where you attack others and patch yourself simultaneously:
1. **Prep** your toolkit before the match.
2. **React fast**, then **capture flags persistently** (automate, maintain access).
3. **Patch** your own vulnerabilities while **monitoring traffic** to learn others' attacks.

**Mindset:** offense and defense at once; automation and persistence win.

---

## Chapter 12: Virtual Target Penetration Test — approach

Full-chain, lab-only pentest methodology:
Environment/tools (Metasploit, Nmap, Proxychains, Hydra) → **port forwarding & proxies** to reach
internal hosts → known-vuln exploitation → **credential harvesting** → **lateral movement**
(hash passing, Kerberos ticket attacks). Classic recon → foothold → pivot → escalate chain.
*(Authorized labs/ranges only.)*

---

## How to use this with me

- Pick a challenge, tell me the category, and we go to the relevant chapter's workflow above.
- Choose a mode: **hint** (nudges only), **walkthrough** (I explain, you drive), **solve** (I drive).
- I can open any specific section of the PDF and go deeper on one technique when you hit it.

> Source: *Handbook for CTFers* (Nu1L Team). Page numbers above point into that PDF.
> Study order the book implies: read technique → trace the worked example → reproduce with a script.
