# Misc — Approach Guide

Derived from *Handbook for CTFers* Ch.9 (Misc), plus the overflow categories (Ch.8 Smart
Contracts, Ch.11 AWD, Ch.12 Pentest). "Misc" is the catch-all: encodings, jails, programming,
blockchain, and competition formats.

## Encodings & data puzzles
Rule out encoding before anything else: Base family and other encodings, nested/chained encodings,
QR/barcodes, esolangs (Brainfuck etc.), compression. Use CyberChef's "Magic" to identify, then
peel layers. Always check for the flag format after each decode.

## Jails & restricted shells
Python/bash/other sandboxes: enumerate what's blocked, then find the escape (see the Python
security approach in the Web guide — import tricks, attribute traversal, eval paths).

## Programming / "do it fast" challenges
Automate: connect with a script (pwntools/`requests`/socket), parse the prompt, compute, reply in a
loop. The skill is scripting the interaction, not the individual answer.

## Smart contracts (Ch.8)
Learn the EVM/Ethereum model and Remix tooling; read Solidity for logic/economic bugs on-chain.
*(Test networks / provided challenge contracts only.)*

## AWD — Attack-with-Defense (Ch.11)
Live offense+defense: prep a toolkit beforehand, react fast, capture flags persistently (automate),
patch your own services while monitoring traffic to learn others' attacks.
Full playbook: `references/awd.md`; exploit-spray skeleton: `tools/awd_loop.py`.

## Penetration-test ranges (Ch.12)
Full chain on authorized labs only: recon (Nmap) → foothold (known-vuln exploit) → pivot
(port-forwarding/proxies) → credential harvesting → lateral movement (hash/ticket attacks).
Metasploit, Proxychains, Hydra. **Authorized ranges/labs only.**

## Mindset
Misc rewards breadth and a willingness to try the obvious (decode, carve, grep) before the exotic.
