# Web — Approach Guide

Derived from *Handbook for CTFers* Ch.1–3 & Ch.10. Workflow first, then the class checklist.

## Workflow
1. **Information gathering (always first).** Directories, backup files (`.bak`, `~`, `.swp`,
   `.git/`, `.env`), banners/versions, source comments, JS endpoints, cookies/tokens.
   Decide the stack (PHP/Python/Java/Node) before testing anything.
2. **Map every input to a sink.** For each parameter/header/cookie, ask what dangerous operation
   it can reach. If source is given, read it fully — the bug is usually there (see Code Auditing).
3. **Pick the class, then look for the bypass.** Assume a filter exists and enumerate around it.
4. **Prove it, then script it** with Python `requests`.

## Class checklist (identify → where the book covers it)
- **SQLi** — classify numeric/char, UNION/boolean-blind/error-based; injection point matters
  (SELECT vs INSERT/UPDATE/DELETE).
- **Arbitrary file read / LFI** — know trigger points (language, middleware, client) and standard
  read paths (Linux vs Windows).
- **SSRF** — probe internal assets → extend reach (Gopher) → defeat restrictions (302 redirect,
  URL-parser confusion, DNS rebinding).
- **Command execution** — then bypass: missing spaces, blacklisted keywords, no-echo output.
- **XSS** — reflected/stored/DOM; model is "admin bot visits input"; focus on filter bypass.
- **File upload** — layered bypass tree: truncation, suffix blacklist vs whitelist, parser quirks,
  access-forbidden bypass, image-check bypass, temp-file & ZIP tricks.
- **Deserialization** — PHP (incl. Phar) and Java gadget chains; recognize the blob, find the chain.
- **Python security** — sandbox escape, SSTI/format-string, XXE, pickle.
  For Python **pickle** deserialization (RCE + cookie/auth-bypass), see
  `references/pickle-deserialization.md` and the worked example
  `writeups/ctfroom-enhanced-flask.md`.
- **Logic flaws** — race conditions, price/order tampering; bugs in business logic, not syntax.

## Tools
`curl`, Python `requests`, browser DevTools, Burp Community, a content-discovery fuzzer, sqlmap,
jwt_tool, CyberChef.

## Teaching habit
Show the vulnerable code path or the request/response diff that *proves* the bug before exploiting,
then write the final exploit as a script.
