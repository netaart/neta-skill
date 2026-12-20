#!/usr/bin/env python3
"""Produce a two-step Neta web update plan for a verified Neta World (world_...).

No login, upload, or publish is executed. Rejects `home` and non-world targets.
"""

from __future__ import annotations

import argparse
import json
import re
from typing import NamedTuple

_WORLD_TARGET = re.compile(r"world_[0-9A-HJKMNP-TV-Z]{26}")
_WORK = re.compile(r"works/webs?/[a-z0-9][a-z0-9-]*")
_ENTRY = re.compile(
    r"(?:[a-zA-Z0-9_][a-zA-Z0-9_.-]*/)*[a-zA-Z0-9_][a-zA-Z0-9_.-]*\.html"
)


class WebUpdate(NamedTuple):
    target: str
    work_dir: str
    dist: str
    entry: str = "index.html"

    def argv(self) -> list[list[str]]:
        if not isinstance(self.target, str) or not _WORLD_TARGET.fullmatch(self.target):
            raise ValueError(
                "invalid target: web works must target a verified Neta World ID (world_...), never home or a plain Cohub Space"
            )
        for field, pattern in [
            ("work_dir", _WORK),
            ("entry", _ENTRY),
        ]:
            value = getattr(self, field)
            if not isinstance(value, str) or not pattern.fullmatch(value):
                raise ValueError(f"invalid {field}")
        d = self.dist
        if (
            not isinstance(d, str)
            or not d.strip()
            or d.startswith("-")
            or ".." in re.split(r"[\\/]", d)
            or re.search(r"[\x00-\x1f\x7f]", d)
        ):
            raise ValueError("invalid dist")
        prefix = ["neta", "-s", self.target]
        remote = f"{self.work_dir}/dist"
        upload = prefix + ["spaces", "files", "upload", d, "--dir", remote, "--json"]
        publish = prefix + [
            "run",
            "--",
            "node",
            "/mods/neta/neta",
            "work",
            "publish",
            "web",
            self.work_dir,
            "--from",
            remote,
        ]
        if self.entry != "index.html":
            publish += ["--entry", self.entry]
        return [upload, publish]


def plan(
    target: str, work_dir: str, dist: str, entry: str = "index.html"
) -> list[list[str]]:
    return WebUpdate(target, work_dir, dist, entry).argv()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="Confirmed Neta World ID (world_...)")
    parser.add_argument("work_dir")
    parser.add_argument("dist")
    parser.add_argument("--entry", default="index.html")
    try:
        print(json.dumps(plan(**vars(parser.parse_args())), ensure_ascii=False))
    except ValueError as error:
        parser.error(str(error))
