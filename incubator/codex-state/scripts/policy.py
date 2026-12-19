"""Narrow exclusions for the scoped export. Never filter the native backup."""
import re

CACHE = "chatgpt-search-results-v2"
OWNER = re.compile(r"electron-owner-atoms:[0-9a-f]{64}")
CONVERSATION = "kind conversation_id message_id is_archived is_starred"
LIBRARY = ("kind access_kind file_extension file_id file_name file_size_bytes gizmo_id "
           "library_artifact_type library_file_category library_item_id mime_type "
           "origination_thread_id parent_directory_id state thumbnail_url version_id")
PROJECT = "kind emoji is_shared project_id theme"


class Number(str):
    """Preserve JSON numeric tokens, including precision beyond IEEE doubles."""


def fields(obj, names):
    return isinstance(obj, dict) and obj.keys() == set(names.split())


def strings(obj, names):
    return all(type(obj[name]) is str for name in names.split())


def nullable_strings(obj, names):
    return all(obj[name] is None or type(obj[name]) is str for name in names.split())


def payload_matches(source, p):
    if not isinstance(p, dict) or type(p.get("kind")) is not str:
        return False
    if (source, p["kind"]) == ("conversation", "conversation"):
        return ((fields(p, CONVERSATION) or fields(p, CONVERSATION + " thumbnail_url"))
                and strings(p, "conversation_id") and nullable_strings(p, "message_id")
                and type(p["is_archived"]) is bool and type(p["is_starred"]) in (bool, type(None))
                and ("thumbnail_url" not in p or strings(p, "thumbnail_url")))
    if (source, p["kind"]) == ("library", "library_file"):
        return (fields(p, LIBRARY) and type(p["file_size_bytes"]) is Number
                and strings(p, "access_kind file_id file_name library_file_category library_item_id parent_directory_id state")
                and nullable_strings(p, "file_extension gizmo_id library_artifact_type mime_type origination_thread_id thumbnail_url version_id"))
    if (source, p["kind"]) == ("project", "project"):
        return (fields(p, PROJECT) and type(p["is_shared"]) is bool
                and strings(p, "emoji project_id theme"))
    return False


def result_matches(entry):
    if not (fields(entry, "accountId cachedAt userId item") and strings(entry, "accountId userId")
            and type(entry["cachedAt"]) is Number):
        return False
    item = entry["item"]
    return (fields(item, "id match_kind payload snippet source_key source_type title update_time")
            and strings(item, "id match_kind source_key source_type title")
            and type(item["update_time"]) is Number and nullable_strings(item, "snippet")
            and payload_matches(item["source_type"], item["payload"]))


def recognized_cache(scope, key, value):
    return (key == CACHE and OWNER.fullmatch(scope) is not None and isinstance(value, dict)
            and all(result_matches(entry) for entry in value.values()))

# Exact fields only. An identifier like "token-count" or "password-hint-enabled"
# is not evidence that a complete object should disappear.
SECRET_FIELDS = {
    "chatgptconversationresumetokensv1", "electronmacpushderegistrationtoken",
    "accesstoken", "refreshtoken", "idtoken", "authtoken", "sessiontoken",
    "token", "password", "passwd", "apikey", "clientsecret", "secret",
    "privatekey", "authorization", "cookie", "setcookie", "credentials",
}


def credential(key):
    return re.sub("[-_ ]", "", key.lower()) in SECRET_FIELDS
