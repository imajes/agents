# Homelab deployments

Locate the actual checkout and read its current instructions. Use the project inventory and service runbook to select the deployment path. A Compose entry in Git, a running container, and a Komodo registration can describe different file sets.

| Change | Owning local references |
| --- | --- |
| Existing Docker service or Compose project | `~/Projects/homelab/docker.foxes.mn/AGENTS.md`, `OPERATIONS.md`, and the project-ownership section of `SERVICE_INVENTORY.md` |
| Komodo-managed stack | The Docker checkout's `observability/komodo/README.md` and the applicable declaration in `deployment/komodo/` |
| Host configuration, maintenance, or a Compose operation through Ansible | `~/Projects/homelab/ansible/AGENTS.md`, then `docs/validation.md`, `docs/rollout.md`, or `docs/docker-operations.md` as applicable |
| DNS, resolver, or ingress change | The Docker checkout's `dns/README.md` or the service runbook. For changes that could cut off management, read the Ansible checkout's `docs/network-recovery.md`. |

## Compose and Komodo

- Identify the actual host and Docker endpoint, running project and service labels, deployed working directory or versioned bundle, and ordered Compose files, includes, overrides, profiles, and environment inputs. Confirm the exact service keys being changed. Reconcile differences between checked-in and running membership before any cleanup or broader operation.
- Validate the checked-in model with the repository's `config --quiet` and, where useful, `config --services` checks. During authorized host preflight, confirm required secret files and inputs, bind sources, devices, ports, and external networks against the actual deployment. Record the result without dumping rendered Compose or credential values. A valid model leaves host-only inputs and runtime health to be checked separately.
- Select the documented path for the actual project. For a registered Komodo stack, verify the stack's running identity and reviewed staged release inputs. Where Resource Sync applies, distinguish a resource declaration update from applying that stack to Docker. For an existing Compose project, scope the change to the verified project and requested service keys and account for dependencies. Keep the previous release or files, image reference or ID, and required environment inputs available for recovery.
- Verify internal workload readiness and an external client operation when one exists. Check the app or protocol the change affects. Use a fresh Gatus result for the matching endpoint when coverage exists. A dashboard sample from before the change or a generic ping leaves application verification pending.

## Ansible, DNS, and shared state

- Inspect the inventory selection locally and use the repository's local validation for the change. Authorize any live preview separately from applying a change. For host maintenance, record the explicit `--scope` or `--limit` and use the relevant play's declared workload checks. Respect the actual play's batch policy. Run any agreed canary first and verify before widening.
- For redundant DNS, use the DNS runbook's peer order and validate the peer that remains in service before taking one instance out. Verify each affected client endpoint and protocol. Check the DNS answer and the client route separately after hostname or ingress changes. Have the documented recovery access available when the change can disrupt the management path.
- Identify the persistent mounts, volumes, and data dependencies before a recreate or move. For a database or data migration, plan the data recovery separately from reinstating the previous Compose or configuration revision. Confirm compatibility, backup scope, and restore procedure before the migration.
