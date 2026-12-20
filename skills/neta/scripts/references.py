#!/usr/bin/env python3
"""List public Neta topics or build read-only CLI argv. Never runs commands."""

import argparse
import json
from types import MappingProxyType
from typing import Tuple, Mapping

TOPICS: Mapping[str, Tuple[str, str]] = MappingProxyType(
    {
        "board-ops": (
            "aeb5af3c-4570-45c0-a4ba-794c2055352a",
            ".agents/skills/board-ops/SKILL.md",
        ),
        "brawl-creator": (
            "3d4c94b0-4737-45aa-b92c-a466aadb759b",
            ".agents/skills/brawl-creator/SKILL.md",
        ),
        "create-avg": (
            "3d4c94b0-4737-45aa-b92c-a466aadb759b",
            ".agents/skills/create-avg/SKILL.md",
        ),
        "create-roleplay": (
            "aeb5af3c-4570-45c0-a4ba-794c2055352a",
            ".agents/skills/create-roleplay/SKILL.md",
        ),
        "create-web-work": (
            "aeb5af3c-4570-45c0-a4ba-794c2055352a",
            ".agents/skills/create-web-work/SKILL.md",
        ),
        "create-world": (
            "aeb5af3c-4570-45c0-a4ba-794c2055352a",
            ".agents/skills/create-world/SKILL.md",
        ),
        "fandom-wiki": (
            "1a47e736-d2be-40b9-8414-e4e0c5b204b8",
            ".agents/skills/fandom-wiki/SKILL.md",
        ),
        "game-maker": (
            "3d4c94b0-4737-45aa-b92c-a466aadb759b",
            ".agents/skills/game-maker/SKILL.md",
        ),
        "game-visual-qa": (
            "3d4c94b0-4737-45aa-b92c-a466aadb759b",
            ".agents/skills/game-visual-qa/SKILL.md",
        ),
        "generate": (
            "aeb5af3c-4570-45c0-a4ba-794c2055352a",
            ".agents/skills/generate/SKILL.md",
        ),
        "okp-search": (
            "6f356f7e-72b4-4635-958f-e1197dfb4cba",
            ".agents/skills/okp-search/SKILL.md",
        ),
        "phone-style": (
            "aeb5af3c-4570-45c0-a4ba-794c2055352a",
            ".agents/skills/phone-style/SKILL.md",
        ),
        "pop-up-storybook": (
            "3d4c94b0-4737-45aa-b92c-a466aadb759b",
            ".agents/skills/pop-up-storybook/SKILL.md",
        ),
        "speech": (
            "aeb5af3c-4570-45c0-a4ba-794c2055352a",
            ".agents/skills/speech/SKILL.md",
        ),
        "style-library": (
            "aeb5af3c-4570-45c0-a4ba-794c2055352a",
            ".agents/skills/generate/references/image/style-library/README.md",
        ),
        "world-map-experience": (
            "3d4c94b0-4737-45aa-b92c-a466aadb759b",
            ".agents/skills/world-map-experience/SKILL.md",
        ),
        "world-ops": (
            "aeb5af3c-4570-45c0-a4ba-794c2055352a",
            ".agents/skills/world-ops/SKILL.md",
        ),
        "world-reveal": (
            "aeb5af3c-4570-45c0-a4ba-794c2055352a",
            ".agents/skills/world-reveal/SKILL.md",
        ),
    }
)


def argv(topic: str) -> list[str]:
    space, path = TOPICS[topic]
    return ["neta", "-s", space, "spaces", "files", "cat", path]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic", choices=tuple(TOPICS), nargs="?")
    topic = parser.parse_args().topic
    print(json.dumps(argv(topic) if topic else sorted(TOPICS)))
