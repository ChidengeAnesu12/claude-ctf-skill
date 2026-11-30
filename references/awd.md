# Attack-Defense (AWD) — Approach Guide

For the live Attack-Defense phase (POTRAZ finals are Hybrid Jeopardy / Attack-Defense).
Every team runs the SAME vulnerable services; you steal flags from others and patch your own
box, round after round. Authorized competition targets only — never the scoreboard/platform,
only other teams' service boxes, and only within the match rules.

## How AWD scoring works
- **Attack points:** exploit a service bug on another team's box, steal its rotating *flag*,
  submit it to the game scoreboard. Flags rotate each round (minutes), so you must re-steal
  every round from every team → automation wins.
- **Defense / SLA points:** keep your own services UP and functional (a checker bot probes
  them) while patching the bug so others can't steal your flags. Downtime or a broken service
  loses points, so patches must be minimal.

## First 15 minutes (decisive)
1. SSH in; **back up everything before touching it**: `tar czf /tmp/bak.tgz <service dirs>` and
   dump any database. You will break things and need rollback.
2. **Pull every service's source** to your laptop and start reading — the bug is in the code.
3. Map the game: your IP, the **other teams' IP range** (usually same subnet, last octet = team
   number), service ports, flag format, round length, scoreboard submit API.
4. **Start capturing your own traffic:** `tcpdump -i any -w /tmp/traffic.pcap`. When you're
   attacked you capture a working exploit to replay at everyone — the highest-value AWD move.

## Defense
- **Patch minimally** — fix the one bug; don't break functionality (the checker must pass).
- Fast generic shields while hunting the real bug: input filters, disable dangerous functions
  (PHP `system`/`exec`, Python `eval`/`pickle`), `chmod`/relocate the flag source *only if the
  checker still works*, add per-request logging.
- **Monitor** logs + pcap; every incoming attack is a free exploit to turn around.

## Offense
1. **Read source → find the bug** (same classes as Jeopardy: SQLi, command injection,
   deserialization, path traversal, auth bypass — see web.md, pickle-deserialization.md).
2. **Weaponize** into a script taking an IP arg: exploit → extract flag → print it.
3. **Spray** the exploit at every team every round; pipe flags to the submitter
   (see `tools/awd_loop.py`).

## Automation (the core of AWD)
Pre-write the loop; drop in the exploit function at match start:
```
every round:
  for ip in team_ips: flag = exploit(ip); if flag: submit(flag)
```
**Rules caution:** auto-exploitation + auto-submitting *stolen* flags to the game scoreboard is
the normal AWD mechanic and usually explicitly allowed — the opposite of the Jeopardy
"no automated solver" rule. **Confirm the AWD-segment rules** before auto-submitting. Attacking
the scoreboard/platform is always banned; only other teams' service boxes are in scope.

## Team roles (3–4 people)
- **Defender:** patch, keep SLA green, watch logs/pcap.
- **Attacker ×1–2:** one per service — read code, build + weaponize exploits.
- **Infra/automation:** run the spray+submit loop, track which teams are patched, hold backups.

## Pre-match checklist
- `tools/awd_loop.py` filled with team IPs + scoreboard API (exploit fn left blank).
- `tmux`, `tcpdump`, `ssh`/`scp`, HTTP lib (`requests`/pwntools) ready.
- Patch snippets per likely language; a notes doc (IPs, ports, flag format, round time, API).
