#!/usr/bin/env python3
"""Verify that a target resolves to a real Neta World (name == world_...).

Rejects `home` and plain Cohub Spaces by default so agents never accidentally
upload, bill, or publish into a non-World Cohub Space unless the user
explicitly requested it (--allow-cohub-space).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys

WORLD_NAME_RE = re.compile(r"^world_[0-9A-HJKMNP-TV-Z]{26}$")


def check_target(target: str, allow_cohub_space: bool = False) -> dict:
    t = (target or "").strip()
    if not t:
        return {
            "ok": False,
            "code": "TARGET_REQUIRED",
            "error": "Target is empty. Never omit -s; ask the user which Neta World (world_...) to use.",
        }
    if t.lower() == "home" or t.lower().endswith("/home"):
        if not allow_cohub_space:
            return {
                "ok": False,
                "code": "HOME_SPACE_FORBIDDEN",
                "target": t,
                "error": (
                    "Target 'home' is a personal Cohub Space, not a Neta World. "
                    "Do not default to home. Ask the user for a Neta World (world_...), "
                    "or pass --allow-cohub-space ONLY if the user explicitly asked for 'home'."
                ),
            }

    neta_bin = os.environ.get("NETA_BIN", "neta")
    proc = subprocess.run(
        [neta_bin, "-s", t, "spaces", "get", "--json"],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        return {
            "ok": False,
            "code": "SPACE_LOOKUP_FAILED",
            "target": t,
            "error": (proc.stderr or proc.stdout or f"spaces get exited {proc.returncode}").strip(),
        }

    try:
        payload = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        return {
            "ok": False,
            "code": "INVALID_JSON",
            "target": t,
            "error": f"Could not parse spaces get output: {exc}",
        }

    space = payload.get("space") if isinstance(payload, dict) and isinstance(payload.get("space"), dict) else payload
    name = str((space or {}).get("name") or "")
    slug = str((space or {}).get("slug") or "")
    space_id = str((space or {}).get("id") or "")
    is_world = bool(WORLD_NAME_RE.fullmatch(name))

    if not is_world and not allow_cohub_space:
        return {
            "ok": False,
            "code": "NOT_A_NETA_WORLD",
            "target": t,
            "spaceId": space_id,
            "name": name,
            "slug": slug,
            "isNetaWorld": False,
            "error": (
                f"Space '{name or t}' (slug='{slug}') is a plain Cohub Space, NOT a Neta World "
                "(Neta Worlds have name matching world_...). Do NOT run apps publish or upload here "
                "for Neta tasks. Run `neta spaces ls --json`, list entries whose name starts with "
                "`world_`, and ask the user to confirm (or pass --allow-cohub-space ONLY when the "
                "user explicitly asked for both a Cohub Space/App and this exact Space)."
            ),
        }

    return {
        "ok": True,
        "target": name if is_world else t,
        "spaceId": space_id,
        "name": name,
        "slug": slug,
        "isNetaWorld": is_world,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="Target world_... ID, space ID, or owner/slug")
    parser.add_argument(
        "--allow-cohub-space",
        action="store_true",
        help="Allow non-world Cohub Space ONLY when explicitly named by the user",
    )
    args = parser.parse_args()
    res = check_target(args.target, allow_cohub_space=args.allow_cohub_space)
    print(json.dumps(res, ensure_ascii=False))
    sys.exit(0 if res.get("ok") else 2)


if __name__ == "__main__":
    main()
