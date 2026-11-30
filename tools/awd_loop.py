#!/usr/bin/env python3
"""
AWD exploit-spray + flag-submit skeleton. AUTHORIZED COMPETITION USE ONLY:
only your match's other-team service boxes are in scope — never the scoreboard,
platform, or any system outside the game.

Fill in exploit() and submit() at match start; the loop handles the rest.

Rules note: auto-submitting stolen flags is the normal AWD mechanic but is the
OPPOSITE of the Jeopardy "no automated solver" rule. Confirm the AWD-segment
rules allow auto-submission before enabling submit().
"""
import re, time, sys
import requests  # pip install requests

# --- match config (fill in) ---------------------------------------------------
TEAM_IPS   = ["10.0.0.%d" % n for n in range(1, 11)]  # other teams' boxes
SELF_IP    = "10.0.0.X"                                 # skip your own box
PORT       = 80
ROUND_SECS = 120
FLAG_RE    = re.compile(r"flag\{[^}]+\}")              # set to the match format
SUBMIT_URL = "http://scoreboard.local/api/submit"      # game API
SUBMIT_TOKEN = "YOUR_TEAM_TOKEN"
DRY_RUN    = True   # True = print flags only; set False once rules confirmed

seen = set()

def exploit(ip: str) -> list[str]:
    """Attack one team's service, return any flags found. FILL THIS IN."""
    flags = []
    try:
        # Example shape — replace with the real exploit for the service:
        # r = requests.get(f"http://{ip}:{PORT}/vuln?x=PAYLOAD", timeout=5)
        # flags = FLAG_RE.findall(r.text)
        pass
    except Exception as e:
        print(f"[!] {ip}: {e}", file=sys.stderr)
    return flags

def submit(flag: str) -> None:
    """Submit one flag to the game scoreboard. Confirm rules first."""
    if DRY_RUN:
        print(f"[DRY] would submit {flag}")
        return
    try:
        r = requests.post(SUBMIT_URL, headers={"X-Team-Token": SUBMIT_TOKEN},
                          data={"flag": flag}, timeout=5)
        print(f"[+] {flag} -> {r.status_code} {r.text.strip()[:80]}")
    except Exception as e:
        print(f"[!] submit {flag}: {e}", file=sys.stderr)

def main():
    rnd = 0
    while True:
        rnd += 1
        print(f"=== round {rnd} ===")
        for ip in TEAM_IPS:
            if ip == SELF_IP:
                continue
            for flag in exploit(ip):
                if flag not in seen:
                    seen.add(flag); submit(flag)
        time.sleep(ROUND_SECS)

if __name__ == "__main__":
    main()
