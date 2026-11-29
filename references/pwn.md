# Pwn / Binary Exploitation — Approach Guide

Derived from *Handbook for CTFers* Ch.6. Needs Linux (WSL Ubuntu): gdb+pwndbg/GEF, pwntools,
checksec, ROPgadget/ropper, one_gadget, patchelf.

## Workflow
1. **Triage.** `checksec` → RELRO, Canary, NX, PIE; arch 32/64. If `libc.so.6`/`ld` provided,
   match your local libc to remote (pwninit/patchelf).
2. **Find the bug.** Read for unsafe input handling and the usual class patterns.
3. **Identify the primitive you get** — leak (read), overwrite (write), and *where* you control.
4. **Chain primitives into control of execution.** Build the exploit with pwntools; test locally
   against the same libc before firing at remote.

## Learning path (book's order, easiest → hardest)
Foundations (syscalls vs calls, ELF, GOT/PLT, mitigations) → integer overflow → stack overflow →
ROP → format string → **heap** (the deepest part).

## Mitigations are the obstacle course
ASLR, NX, stack canary, RELRO, PIE — each is defeated by a specific idea (leak to beat ASLR/PIE,
ROP/ret2libc to beat NX, leak/overwrite the canary, etc.). Exploitation = removing these one at a time.

## Heap notes
Build a glibc debug environment; techniques map to specific allocator behaviors, and the **glibc
version matters** (tcache from 2.26, hardening in 2.29+). Always know your target's version.

## Beyond userland
Kernel pwn (driver analysis, custom init/filesystem, kernel debugging) and Windows/Windows-kernel
pwn follow the same identify-primitive-then-chain mindset.

## Teaching habit
Name the primitive before writing the exploit; keep the local environment identical to remote.
