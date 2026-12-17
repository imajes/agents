---
name: project-mcp
description: Inspect, enable, disable or reset the project-level Codex MCP setting for Komodo, UniFi or 1Password Developer Environments from chat. Use for explicit MCP configuration requests. Skip ordinary use of a service, credentials, installs and global changes.
---

# Project MCP

Interpret `$project-mcp on komodo`, `off unifi`, `inherit 1password` and `status` as project settings. Use the current Codex project folder unless the user names another. A folder can be narrower than its enclosing repository. Confirm the physical path and check for a nested repository or a more specific override. Never widen the scope to the home directory, an enclosing checkout or a parent folder by inference.

The helper changes only the project’s `.codex/config.toml`. It expects existing user registrations for the selected services and a trusted project. When Komodo is configured as a shared HTTP service, reuse the registered URL. If the project would start a separate stdio process instead, stop and report the mismatch. A 1Password CLI credential helper can work with the 1Password MCP server disabled.

For “only this chat”, check the tools already available to the chat. Use an available tool only within the request. If absent, explain that the project setting persists for other chats in this scope and offer that option. Do not write a persistent setting for a temporary request or toggle the global config. Changing a setting does not authorize a login, service restart, host probe or tool call.

1. Inspect the project override with the bundled Python 3.11+ helper. Resolve `skill_dir` to this skill's directory. The helper reads only the target project file. `inherit` means no local switch. Check the effective setting separately using the selected client's config resolver below.
2. Preview the requested switch. Use one of `komodo`, `unifi` or `1password`. Keep the 1Password plugin installed. The switch controls only its bundled server. Confirm the existing registration and trusted scope. Review any intervening project overrides for changes to commands, URLs, headers or permissions. Stop on a missing definition, an unexpected transport, a trust or policy block, or a hand-maintained conflict. Never create registrations, copy credentials, grant trust or edit a plugin cache.
3. State the target path, server, value and persistence. Apply only when the user has authorized that project change. A status, plan or preview request is read-only. If a clear request already covers the exact change, use it. Use the preview ID from this run and an existing workspace at `<owning-checkout>/.workspaces/<eight-lowercase-hex-digits>--<thread-slug>/`. The slug accepts lowercase letters, digits and hyphens. Re-preview after a mismatch. Review the resulting change and follow the checkout's tracking and commit instructions. Never include unrelated edits or secret values in output or commits.
4. Verify effective configuration from the target and check whether this chat sees the tools. Report saved, effective and currently available separately. A fresh thread in that directory picks up the project config. A host reload can affect other loaded threads. Do not promise a hot switch, launch a second app server or restart Desktop. Disabling future access does not clean up existing processes.

```zsh
python3 -B "$skill_dir/scripts/project_mcp.py" "$project" status
python3 -B "$skill_dir/scripts/project_mcp.py" "$project" on komodo
python3 -B "$skill_dir/scripts/project_mcp.py" "$project" on komodo --apply "$preview_id" --workspace "$workspace"
```

Use `off` for a persistent local denial and `inherit` to remove a switch this helper owns. An empty file may remain. Inheritance can enable a globally enabled server. The helper stages privately in the thread workspace and preserves other TOML content. If a process is forcibly killed during publication, treat a remaining staging file as sensitive and notify the user. It refuses linked files and edits to hand-maintained overrides.

For a local repository, identify the nearest real checkout with `git -C "$project" rev-parse --show-toplevel` and inspect applicable `.codex/config.toml` layers from that boundary down to the chat directory. Check the matching physical path or repository trust entry in the user config. Respect managed restrictions and custom project markers. If trust is uncertain, leave the override as a preview and report what is unresolved. A lookup returning enabled can be inherited from the user settings. It does not prove that project settings are trusted.

For Desktop use its bundled binary. For CLI work set `client="$(command -v codex)"` instead and verify its version. Map aliases to `komodo`, `unifi-mcp` and `1password`. Filter the output locally. Raw configuration can include private launch arguments. Check the tool inventory in the active chat independently of this config read.

```zsh
client=/Applications/Codex.app/Contents/Resources/codex-cli/bin/codex
(cd "$project" && "$client" mcp get "$server_id" --json) | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["name"], d["enabled"], d["transport"]["type"])'
```
