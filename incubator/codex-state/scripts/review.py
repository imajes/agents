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
    return "other-settings"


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
