"""Offline review. Labels and literal values come from closed vocabularies."""
from collections import Counter

from storage import digest
from policy import Number, credential

PERMISSIONS = "heartbeat-thread-permissions-by-id"
AUTHORED = {
    "prompt-history", "composer-prompt-drafts-v2", "draft-thread-identities-v1",
    "composer-response-annotation-drafts-v1", "composer-retained-documents-v1",
    "chatgpt-conversation-prompt-drafts-v2", "orbit-message-drafts-v1",
    "orbit-message-draft-documents-v1",
}
ORGANIZATION = {
    "project-order", "thread-project-assignments", "local-projects",
    "sidebar-project-thread-orders", "thread-project-membership-host-ids",
    "projectless-thread-ids", "project-appearances",
}
PREFERENCES = {
    "theme", "sidebar-width", "default-unified-workspace-chat-pane-side",
    "composer-permission-mode-visibility", "approvalPolicy", "sandboxMode", "networkAccess",
}
# Expose store families while keeping the identifier or title suffix private.
FAMILIES = {
    "thread-reference-capability", "thread-client-id-v1", "thread-tab-routes-v1",
    "manually-named-thread", "thread-workspace-state-v1", "sites-feedback-tags-v1",
    "pending-side-chat-title", "electron-owner-value", "external-agent-import-discovery",
    "aeon-appearance-v2", "query-seed", "chatgpt-work-models-v1", "cloud-aeon-profiles-v1",
    "app-shell", "aeon-last-activity-v1", "mcp-workspace",
}
KNOWN = AUTHORED | ORGANIZATION | PREFERENCES | {PERMISSIONS}
ENUMS = {
    "theme": {"light", "dark", "system"},
    "default-unified-workspace-chat-pane-side": {"left", "right"},
    "approvalPolicy": {"never", "on-request", "on-failure", "untrusted"},
    "sandboxMode": {"read-only", "workspace-write", "danger-full-access",
                    "readOnly", "workspaceWrite", "dangerFullAccess"},
}


def category(key):
    if key in KNOWN:
        return key
    if credential(key):
        return "credentials"
    if key.startswith("chatgpt-search-results-"):
        return "unrecognized-search-store"
    family = key.partition(":")[0].partition("/")[0]
    return family if family in FAMILIES else "other-settings"


def literal(key, value):
    if type(value) is str and value in ENUMS.get(key, ()):
        return value
    if key == "networkAccess" and type(value) is bool:
        return "enabled" if value else "disabled"
    if key == "sidebar-width" and type(value) is Number and len(value) <= 12:
        return str(value)
    return None


def permission(record):
    if not isinstance(record, dict):
        return "other"
    sandbox = record.get("sandboxPolicy")
    if not isinstance(sandbox, dict):
        sandbox = {}
    safe = {"approvalPolicy": record.get("approvalPolicy"),
            "sandboxMode": sandbox.get("type", record.get("sandboxMode")),
            "networkAccess": sandbox.get("networkAccess", record.get("networkAccess"))}
    return " ".join(f"{key}={literal(key, value)}" for key, value in safe.items()
                    if literal(key, value) is not None) or "other"


def describe(key, value):
    visible = literal(key, value)
    if visible is not None:
        return visible
    if value is None:
        return "null"
    kind = {dict: "object", list: "array", Number: "number", str: "string", bool: "boolean"}[type(value)]
    if isinstance(value, (dict, list)):
        kind += f"[{len(value)}]"
    if key == PERMISSIONS and isinstance(value, dict):
        counts = Counter(permission(record) for record in value.values())
        kind += " " + ", ".join(f"{n} x {name}" for name, n in sorted(counts.items()))
    return f"{kind} sha256={digest(value)}"


def render(scopes):
    lines = []
    for scope, fields in scopes.items():
        owner = scope if scope in {"atom", "global"} else "scope-" + digest(scope)[:20]
        for key, value in fields.items():
            name = key if key in KNOWN else category(key) + "-" + digest(key)[:20]
            lines.append(f"{owner} / {name} = {describe(key, value)}\n")
    return "".join(sorted(lines))


def flat(scopes):
    return {(scope, key): value for scope, group in scopes.items() for key, value in group.items()}


def changes(a, b):
    return (b.keys() - a.keys(), a.keys() - b.keys(),
            {k for k in a.keys() & b.keys() if digest(a[k]) != digest(b[k])})


def counts(delta):
    added, removed, changed = delta
    return f"+{len(added)} -{len(removed)} ~{len(changed)}"


def shape(value):
    if isinstance(value, dict):
        return frozenset((k, type(v)) for k, v in value.items())
    if isinstance(value, list):
        return frozenset(type(v) for v in value)
    return type(value)


def summary(before, after):
    """Group changes without returning arbitrary field names, strings, paths or fingerprints."""
    old, new = flat(before), flat(after)
    delta = changes(old, new)
    if not any(delta):
        return ""
    groups = {}
    for action, paths in enumerate(delta):
        for path in paths:
            group = groups.setdefault(category(path[1]), [set(), set(), set()])
            group[action].add(path)
    lines = ["Settings " + counts(delta) + " (added, removed, updated)"]
    for name, part in sorted(groups.items()):
        lines.append(f"  {name} {counts(part)}")
        effects = Counter()
        for path in part[2]:
            a, b = old[path], new[path]
            if type(a) is not type(b):
                effects["value type changed"] += 1
                continue
            if isinstance(a, dict) and name in AUTHORED | ORGANIZATION | {PERMISSIONS}:
                entries = changes(a, b)
                effects["entries " + counts(entries)] += 1
                for key in entries[2]:
                    if shape(a[key]) != shape(b[key]):
                        effects["entry shape changed"] += 1
                    if name == PERMISSIONS:
                        left, right = permission(a[key]), permission(b[key])
                        if left != right:
                            effects[left + " -> " + right] += 1
            elif isinstance(a, list) and Counter(map(digest, a)) == Counter(map(digest, b)):
                effects["reordered"] += 1
            elif isinstance(a, (list, dict)) and shape(a) != shape(b):
                effects["collection shape changed"] += 1
            elif name in PREFERENCES:
                left, right = literal(name, a), literal(name, b)
                if left and right:
                    effects[left + " -> " + right] += 1
        for effect, count in sorted(effects.items()):
            lines.append(f"    {count} x {effect}")
    return "\n".join(lines) + "\n"
