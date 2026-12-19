---
name: deploy-checklist
description: Prepare a go/no-go checklist or verify a specific software deployment. Use for release readiness, a scoped homelab rollout, post-deploy checks, or recovery planning tied to a deployment.
---

# Deploy Checklist

Prepare the checklist from the actual change and the owning repository's runbook. For foxes.mn, read [Homelab deployments](references/homelab.md) for the appropriate Compose, Komodo, DNS, or Ansible path.

## Establish scope and authority

- Open the owning checkout's `AGENTS.md` and run `bd where --json` from that checkout. Follow `~/.agents/skills/workflow/beads-guide/SKILL.md` and the repository's tracker instructions. Find the existing issue or create one in that tracker if the work needs it. Claim it before making changes the issue owns. Use that issue for deployment evidence and decisions.
- Identify the change and its exact source revision or reviewed patch, environment, deployment path, and affected host, project, and service or inventory scope. Record preconditions and possible dependency restarts or impact on other workloads. Spell lab hostnames in lowercase.
- A request for a checklist or readiness review authorizes local preparation. Obtain James's authorization for remote commands or direct host or endpoint probes, including read-only checks and Ansible `--check`. Confirm the target identity and endpoint within the approved scope before running further commands. Each use of `sudo`, Ansible `become`, or other elevation requires specific approval. Get exact approval for the source revision, remote and destination ref before a Git or Dolt push.

## Preflight, rollout, and recovery

1. **Preflight.** Record the checks applicable to the change. Capture local render, inventory, tests, and CI separately from live state and actual approval. On a stateful change, identify the data owner and a recoverable backup with restore evidence appropriate to the migration. Record the last known good deployment inputs. Set observable stop and rollback triggers and the expected health checks before applying.
2. **Apply within the authorized scope.** Use the repository's documented entrypoint and preserve the deployment's identity and inputs. Prefer a scoped service or canary when supported. Pause on failure, unexpected drift or uncertain partial application. Reconcile observed state before retrying or widening the rollout. Execute recovery only within its authorized scope.
3. **Verify from both sides.** Record the expected revision or image and workload health, and exercise the affected client operation from its normal network or client when applicable. For a monitor, verify a fresh sample after the change. Record the actual observation time and any agreed observation window.
4. **Record disposition.** In Beads, record the deployed target and revision, the local evidence and live evidence separately, the outcome and remaining work. Capture only relevant sanitized findings. Close the issue when its acceptance criteria are met. A checklist alone leaves deployment and live verification pending.

For a checklist, give James the target and planned revision, the status of each material check, the exact operation or decision still needed, and the stop and recovery criteria. Use **pass**, **hold**, **unverified**, or **not applicable** based on the evidence. Treat verified readiness, deployment, and recovery as separate outcomes.

Upstream attribution and the immutable source pin are in [SOURCE_MANIFEST.json](SOURCE_MANIFEST.json). This skill adapts Anthropic's engineering checklist for the local workflow.
