#!/usr/bin/env python3
"""Transactional local register for adaptive-depth dialogue; standard library only."""
import argparse
import datetime
import json
import os
from pathlib import Path
import sys
import tempfile

LAYERS = "foundations assumptions inference argument expression".split()
KINDS = "foundation assumption inference claim position objection evidence question decision".split()
OWNERS = ["user", "agent-inference", "agent-proposal", "external", "jointly-confirmed"]
STATUSES = "open supported contested rejected provisional deferred resolved stale".split()
PRIORITIES = "high medium low".split()
FIELDS = {"kind", "text", "owner", "status", "priority", "depends_on", "refs", "targets", "reason", "layer"}
SEMANTIC = {"kind", "text", "owner", "status", "depends_on", "refs"}


def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def event(state, op, **data):
    state["events"].append({"seq": len(state["events"]) + 1, "at": stamp(), "op": op, **data})


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def validate_nodes(nodes):
    for key, node in nodes.items():
        for field, choices in [("kind", KINDS), ("owner", OWNERS), ("status", STATUSES),
                               ("priority", PRIORITIES), ("layer", LAYERS)]:
            require(node.get(field) in choices, f"{key}: invalid {field}")
        require(nonempty(node.get("text")), f"{key}: empty text")
        for field in ("depends_on", "targets", "refs"):
            links = node.get(field, [])
            require(isinstance(links, list) and all(nonempty(v) for v in links),
                    f"{key}: invalid {field}")
            require(len(links) == len(set(links)), f"{key}: duplicate {field}")
            if field != "refs":
                require(all(v in nodes and v != key for v in links), f"{key}: bad {field} reference")
    visiting, done = set(), set()

    def visit(key):
        require(key not in visiting, f"dependency cycle at {key}")
        if key not in done:
            visiting.add(key)
            for dependency in nodes[key]["depends_on"]:
                visit(dependency)
            visiting.remove(key)
            done.add(key)

    for key in nodes:
        visit(key)


def invalidate(state, source):
    seen = {source}
    pending = [source]
    while pending:
        key = pending.pop()
        for child, node in state["nodes"].items():
            if key in node["depends_on"] and child not in seen:
                seen.add(child)
                pending.append(child)
                if node["status"] != "stale":
                    before = node["status"]
                    node["status"] = "stale"
                    event(state, "invalidate", id=child, from_status=before, to_status="stale",
                          reason=f"Dependency {key} changed (origin {source})")


def apply(state, batch):
    require(isinstance(batch, list) and bool(batch), "expected nonempty array of operations")
    for op in batch:
        require(isinstance(op, dict), "operation must be an object")
        action = op.get("op")
        reason = op.get("reason")
        require(nonempty(reason), "each operation needs a reason")
        if action == "put":
            key = op.get("id")
            require(nonempty(key) and len(key) <= 80, "invalid ID")
            require(set(op) <= FIELDS | {"op", "id"}, "unknown node field")
            old = state["nodes"].get(key)
            new = dict(old or {"depends_on": [], "targets": [], "refs": [],
                               "priority": "medium", "status": "open", "layer": state["layer"]})
            new.update({k: v for k, v in op.items() if k in FIELDS})
            require(new["status"] != "stale" or (old and old["status"] == "stale"),
                    "stale is assigned automatically")
            state["nodes"][key] = new
            if state["position"] == key:
                require(new.get("kind") == "position", "active position must remain a position")
            validate_nodes(state["nodes"])
            changed = {k: {"old": old.get(k) if old else None, "new": v}
                       for k, v in new.items() if old is None or old.get(k) != v}
            if changed:
                event(state, "put", id=key, changes=changed, reason=reason)
                if old and SEMANTIC.intersection(changed):
                    invalidate(state, key)
        elif action == "move":
            require(op.get("layer") in LAYERS, "invalid layer")
            old = state["layer"]
            if old != op["layer"]:
                state["layer"] = op["layer"]
                event(state, "move", from_layer=old, to_layer=op["layer"], reason=reason)
        elif action == "position":
            key = op.get("id")
            require(key in state["nodes"] and state["nodes"][key]["kind"] == "position",
                    "position must identify a position node")
            old = state["position"]
            if old != key:
                state["position"] = key
                event(state, "position", old=old, new=key, reason=reason)
        elif action == "note":
            event(state, "note", reason=reason)
        elif action == "focus":
            key = op.get("id")
            require(key is None or key in state["nodes"], "focus must identify an existing node")
            require(op.get("next_by") in ("user", "assistant", "either", "none"), "invalid next_by")
            old = state["focus"]
            state["focus"] = {"id": key, "next_by": op["next_by"], "reason": reason}
            if old != state["focus"]:
                event(state, "focus", old=old, new=state["focus"], reason=reason)
        else:
            raise ValueError(f"unknown operation: {action}")
    validate_nodes(state["nodes"])
    return state


def readiness(state):
    nodes = state["nodes"]
    blocking = {key for key, node in nodes.items()
                if node["status"] == "stale" or
                (node["priority"] == "high" and node["status"] in ("open", "contested"))}
    p = state["position"]
    if p is None:
        blocking.add("(no working position)")
    else:
        pending = [p]
        seen = set()
        while pending:
            key = pending.pop()
            if key in seen:
                continue
            seen.add(key)
            node = nodes[key]
            if node["status"] in ("rejected", "open", "contested", "stale"):
                blocking.add(key)
            pending.extend(node["depends_on"])
    return {"ready": not blocking, "blocking": sorted(blocking),
            "bounded": [key for key, node in nodes.items()
                        if node["status"] in ("provisional", "deferred")]}


def summary(state):
    nodes = state["nodes"]
    def brief(key):
        if key is None:
            return None
        return {"id": key, **{k: nodes[key][k] for k in
                ("text", "kind", "owner", "status", "priority", "reason", "layer")}}
    focus = state["focus"]
    transitions = [e for e in state["events"] if e["op"] == "move"]
    return {"goal": state["goal"], "layer": state["layer"],
            "position": brief(state["position"]),
            "focus": {**focus, "node": brief(focus["id"])},
            "readiness": readiness(state),
            "unresolved": [brief(key) for key, node in nodes.items()
                           if node["status"] in ("open", "contested", "stale", "provisional", "deferred")],
            "counts": {status: sum(n["status"] == status for n in nodes.values())
                       for status in STATUSES},
            "last_transition": transitions[-1] if transitions else None,
            "last_event": state["events"][-1] if state["events"] else None}


def save(path, state):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix=".register-", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2, ensure_ascii=False)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", type=Path)
    subs = parser.add_subparsers(dest="command", required=True)
    init = subs.add_parser("init")
    init.add_argument("--goal", required=True)
    init.add_argument("--layer", choices=LAYERS, default="foundations")
    batch = subs.add_parser("apply")
    batch.add_argument("batch")
    subs.add_parser("summary")
    show = subs.add_parser("show")
    show.add_argument("id", nargs="?")
    subs.add_parser("ready")
    history = subs.add_parser("history")
    history.add_argument("--limit", type=int, default=0)
    layer = subs.add_parser("layer")
    layer.add_argument("name", choices=LAYERS)
    args = parser.parse_args()
    path = args.session
    try:
        if args.command == "init":
            require(not path.exists(), "session already exists")
            require(nonempty(args.goal), "goal is empty")
            state = {"schema": 1, "goal": args.goal, "layer": args.layer, "position": None,
                     "focus": {"id": None, "next_by": "either", "reason": "Initial inquiry"},
                     "nodes": {}, "events": []}
            event(state, "init", layer=args.layer, reason=args.goal)
            save(path, state)
            result = summary(state)
        else:
            state = json.loads(path.read_text(encoding="utf-8"))
            require(state.get("schema") == 1, "unsupported state schema")
            if args.command == "apply":
                ops = json.load(sys.stdin) if args.batch == "-" else json.loads(
                    Path(args.batch).read_text(encoding="utf-8"))
                apply(state, ops)
                save(path, state)
                result = summary(state)
            elif args.command == "summary":
                result = summary(state)
            elif args.command == "show":
                result = state["nodes"][args.id] if args.id else state
            elif args.command == "history":
                require(args.limit >= 0, "limit must be nonnegative")
                result = state["events"][-args.limit:] if args.limit else state["events"]
            elif args.command == "layer":
                result = {key: node for key, node in state["nodes"].items() if node["layer"] == args.name}
            else:
                result = readiness(state)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError) as e:
        print(f"register: {e}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
