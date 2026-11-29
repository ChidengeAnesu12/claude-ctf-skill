# OSINT — Approach Guide

Not a dedicated chapter in the Handbook (its intel mindset lives in Web Ch.1 "Information
Gathering"), but a common CTF category. Approach = disciplined open-source investigation of
public information only.

## Scope
Only use publicly available information and only against the challenge's own target (a provided
handle, image, or scenario). Do not target real private individuals, and don't attempt to access
anything non-public. This is research, not intrusion.

## Workflow
1. **Extract every clue from the prompt and files.** Usernames, real names, image contents,
   timestamps, filenames, flag format.
2. **Pivot on identifiers.** Reuse of a username across platforms; cross-reference profiles.
3. **Image geolocation.** EXIF (GPS, camera, time), landmarks, signage/language, sun position,
   reverse image search, map/satellite matching.
4. **Web & archive search.** Search engines with operators, cached pages, the Wayback Machine,
   public code repos, paste sites.
5. **Public records of infrastructure.** WHOIS, DNS history, certificate transparency logs for a
   domain that's in scope for the challenge.

## Mindset
Each clue should yield the next pivot. Keep a notes file of leads and what each confirmed or ruled
out. Stop and reassess if a lead points at a real private person rather than the challenge target.

## Tools
Reverse image search, `exiftool`, mapping tools, WHOIS/DNS lookups, certificate-transparency search,
username-search utilities.
