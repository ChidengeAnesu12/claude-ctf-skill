# Cloud & Infrastructure Security — Approach Guide

A POTRAZ finals category: AWS/Azure/GCP misconfigurations and container escapes.
Approach = enumerate what the identity you're given can see, find the misconfiguration,
follow it to the flag. Workflow and mindset, not payload dumps. **Authorized challenge
accounts/containers only** (see the scope check in SKILL.md).

## Triage
Find out what you've been handed and what identity it represents:
- Credentials: access keys, a service-account JSON, a kubeconfig, a token file, or shell in a
  container/pod. Note which provider and which principal.
- `env`, instance metadata (link-local address), mounted files, and the provided description —
  the scenario usually names the service in scope.
- Ask "who am I, and what can this identity do?" before trying anything.

## Identify the principal (always first)
- **AWS:** `aws sts get-caller-identity` — confirms the account and role you're acting as.
- **Azure:** `az account show`, `az ad signed-in-user show`.
- **GCP:** `gcloud auth list`, `gcloud config list`.
- **Kubernetes:** `kubectl auth can-i --list` — the single most useful enumeration command.

## Enumerate permissions, then pivot
The flag is reached by chaining what the identity is *allowed* to do that it shouldn't be.
- **AWS:** enumerate with the CLI or `pacu`; audit the whole account with `ScoutSuite`/`prowler`;
  `cloudfox` maps attack paths. Classic chains: readable S3 bucket → secrets; over-broad IAM
  policy → privilege escalation; Lambda/SSM → code execution; readable secrets in Secrets
  Manager/SSM Parameter Store.
- **Azure:** `az` to list resources; ScoutSuite/prowler for posture. Look at role assignments,
  storage account keys/SAS tokens, Key Vault access, and managed identities.
- **GCP:** `gcloud` to list; look for over-broad roles, service-account impersonation
  (`iam.serviceAccounts.getAccessToken`), and readable storage buckets.
- **Mindset:** list → read something you shouldn't → use it to reach the next identity or resource.

## Cloud metadata (SSRF's best friend)
If a challenge gives SSRF or code-exec on a cloud host, the instance metadata service often yields
temporary credentials. Recognize `169.254.169.254` (AWS/Azure/GCP) and know IMDSv1 vs IMDSv2 and
the Azure/GCP header requirements. This is where web and cloud categories meet.

## Containers & Kubernetes
- **Enumerate the pod/container:** `kubectl auth can-i --list`, read the mounted service-account
  token, check RBAC. In a shell, look for the Docker socket, capabilities, and host mounts.
- **Container-escape tells:** privileged container, mounted `/var/run/docker.sock`, dangerous
  capabilities (`CAP_SYS_ADMIN`), host path mounts, writable cgroups. `deepce` (enumerate) and
  `cdk` (`cdk evaluate`) in `~/tools/` automate the checklist; `amicontained` reports your
  capabilities. `trivy` scans images for known-vuln and secrets.
- **Escape = cross the isolation boundary** from container to host, or from a low-priv pod to the
  node/cluster, using one of those misconfigurations.

## Mindset
Cloud/infra is enumeration-driven: the vulnerability is almost always a *misconfiguration* (an
over-broad policy, an exposed key, a privileged container), not a memory bug. Identify the
principal, list its real permissions, and follow the first thing it can touch that it shouldn't.
Grep every bucket/secret/env dump for the flag format and its base64 form.

## Tools (this machine)
- **Cloud CLIs:** `aws`, `az`, `kubectl` (apt). `gcloud` not installed — add from Google's repo if a GCP challenge needs it.
- **Auditing:** `scout` (ScoutSuite, via pipx) — primary multi-cloud posture auditor. `pacu` (AWS exploitation). `cloudfox` (`~/tools/cloudfox`, AWS attack-path mapping).
- **Containers:** `trivy` (image/secret scan), `cdk` + `deepce.sh` (`~/tools/`, escape enumeration), `docker`, `kube-hunter`.
- **Python:** `boto3` in `~/ctf-venv` (activate with `ctf`).
- **prowler:** not installable on this machine's Python 3.14 (3.x crashes, 4.x+ has no 3.14 build).
  Use the Docker image instead, after a logout/login for docker-group access:
  `docker run --rm -v ~/.aws:/home/prowler/.aws toniblyx/prowler:latest aws`.
  ScoutSuite covers the same ground, so prowler is optional for CTF.

Install/repair via `~/ctf-fix.sh` (run with sudo). Keep cloud auditors in isolated pipx envs, not
the shared `ctf-venv` — their pinned deps otherwise break capa/floss.
