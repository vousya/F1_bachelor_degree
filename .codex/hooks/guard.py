"""Reject obvious sensitive file reads and edits to the original research."""

import json
import re
import sys

# Only literal file arguments. Never echo the command, which may contain secrets.
PRIVATE_FILE = re.compile(
    r"""(?:^|[\s/'"=:])(?:\.env(?:\.[\w.-]+)?|id_(?:rsa|ed25519)|"""
    r"""[\w.-]+\.(?:key|pem|pfx|p12))(?=$|[\s'";|)])""", re.I
)
PATCH_PATH = re.compile(r"^\*\*\* (?:Add File|Update File|Delete File|Move to): (.+)$", re.M)


def blocked(event):
    args = event.get("tool_input", {})
    command = args.get("command", args.get("patch", "")).replace("\\", "/")
    if event["tool_name"] == "apply_patch":
        paths = PATCH_PATH.findall(command)
        if any("f1_project" in p.lower().split("/") for p in paths):
            return "The original F1_project is read-only. Edit the bachelor checkout."
        command = "\n".join(paths)
    for match in PRIVATE_FILE.finditer(command):
        if not match.group().lower().endswith(".example"):
            return "Sensitive path detected. Use a sanitized example or metadata instead."
    return None


if __name__ == "__main__":
    reason = blocked(json.load(sys.stdin))
    if reason:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }}))
