---
name: homelab-dns
description: "Review or prepare foxes.mn DNS records, aliases, Caddy routing, TLS or certificate renewal. Applies to the lab resolvers and ingress. Excludes Burrow and local app routing."
---

# Homelab DNS and Caddy

Use the active `imajes/docker.foxes.mn` checkout, or locate `~/Projects/homelab/docker.foxes.mn` when starting elsewhere. Confirm the owner with `git remote get-url origin` in that directory. Stop if the intended checkout or its guide is missing or ambiguous. Never run a lab recipe in an unrelated project.

Read that checkout’s `AGENTS.md`, `docs/WORKING_AGREEMENT.md` and `docs/workflows/dns.md`. Use the owning Bead and run recipes at the lab root. Substitute the requested ID and host in examples. A plan stops at read-only review. The plugin grants no host, account, publication, interruption, rollback or cleanup permissions.

Begin with `just dns-plan seerr`. Identify the authority, listeners, both resolver peers, Caddy host and certificate owner. Review labels, the system resolver and Route 53 wait and propagation settings. Test the real client path and intended access policy within permission. A working direct path and a working proxy are separate findings. Coordinate DNS writers before any rollout.
