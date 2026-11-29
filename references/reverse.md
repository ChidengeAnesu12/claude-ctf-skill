# Reverse Engineering — Approach Guide

Derived from *Handbook for CTFers* Ch.4 (APK) & Ch.5. Turn the check into something you can invert.

## Workflow
1. **Triage.** `file` → format, arch, stripped?, packed? (UPX/high entropy), language
   (C/Rust/Go/C#/.NET/Java/Python .pyc/APK/WASM). Never run untrusted binaries on the host — use WSL/VM.
2. **Static first.** IDA/Ghidra + decompiler. Find `main` → the check function → work *backward*
   from the success string. Rename variables as you understand them; note constants.
3. **Dynamic when needed.** GDB/x64DBG/IDA debugger; break at the compare, inspect registers/memory.
   `ltrace`/`strace` often reveal the comparison instantly.
4. **Identify algorithms** by special constants (crypto S-boxes, magic numbers), characteristic
   operations, or third-party library signatures.
5. **Defeat protection** — anti-static, encryption, anti-debug, OLLVM (patch or neutralize).

## Language-specific tells
.NET → dnSpy/ILSpy; Java/APK → jadx; Python `.pyc` → decompyle/pycdc; Go/Rust → heavy runtime,
find `main.main`; WASM → `wasm2wat`.

## Modern techniques
- **Symbolic execution (angr)** — model the checks as constraints and let the solver find input.
- **Instrumentation (Pin)** — count/trace instructions; side-channel per-character checks.
- **z3** — express complex constraints and solve.

## APK specifics
Understand APK/DEX structure; jadx/JEB for Java/smali, IDA for native `.so`, Frida/Xposed to hook
at runtime; expect anti-debug and packing (dump memory / rebuild DEX to unpack).

## Teaching habit
Have the user explain the decompiled check in plain words, then write the inverse together.
