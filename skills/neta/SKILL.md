---
name: neta
metadata:
  version: "3.4.0"
  language: "en"
  cli: "@neta-art/neta-cli"
description: >-
  Create and manage Neta worlds, characters, roleplays (tavern cards), world phones,
  multimodal assets (image, video, audio, 3D), published Neta web works, and local
  Runtime workspaces via the Neta CLI (@neta-art/neta-cli). Use whenever the user
  mentions Neta, neta.art, world_... IDs, worldbuilding or character cards,
  multimodal media generation, publishing web works to a Neta world, or neta CLI.
---

# Neta CLI

Use `neta` (`@neta-art/neta-cli`, requires Node ≥ 24). Reply and fill user-facing templates in the user's conversation language. Always distinguish the two execution contexts before running commands:

1. **Host & remote-management commands** (`auth`, `spaces`, `models`, `tasks`, `runtime`, `run`, `prompt`, and `neta -s <target> generate`): run directly on the local machine using `~/.config/cohub/auth.json`. Both `-s <target>` and `<target>:<path>` accept `world_...` (resolved automatically to that world's Space ID), `<spaceId>`, `<owner>/<slug>`, and `home`.
2. **World workspace commands** (`config`, `world`, `phase`, `phone`, `document`, `atom`, `work`, `roleplay`, `generate <media>`, `narrating`, `reveal`, `seed`, `questionnaire`, `artifact`, `find`): read/write the world directory (`/workspace` in the cloud) and require sandbox-injected `COHUB_SPACE_ID` and `COHUB_EXECUTION_TOKEN` for online work registration, cover screenshots, world slugs, and world media works.
   - **Inside a Neta world cloud sandbox**: run `node /mods/neta/neta <cmd> …` directly.
   - **From a local machine targeting a remote Neta world**: transfer files with `neta -s <worldId|spaceId> spaces files …`, and execute world commands inside `/workspace` via `neta -s <worldId|spaceId> run -- node /mods/neta/neta <cmd> …`. Prefer running `work publish` and world mutations inside the remote world via `run --` rather than bare in an ordinary local project folder (which only writes local disk and skips online registration).

## Environment & Target Spaces

```bash
neta --version                        # @neta-art/neta-cli version (install: npm install -g @neta-art/neta-cli)
neta auth whoami --json               # Check sign-in state; run neta auth login if needed
neta spaces ls --json                 # List worlds (named world_...) and spaces
neta -s <target> spaces get --json    # Inspect a target world/space (-s required in unbound local dirs)

# Check upstream CLI & Skill versions at most once per day on local hosts (0ms skip if checked today or in sandbox)
f=~/.cache/neta-skill/check-date; [ -n "$COHUB_EXECUTION_TOKEN" ] || [ "$(cat "$f" 2>/dev/null)" = "$(date +%F)" ] || { mkdir -p "${f%/*}" && date +%F >"$f"; node -e 'Promise.all(["https://registry.npmjs.org/@neta-art/neta-cli/latest","https://raw.githubusercontent.com/netaart/neta-skill/main/skills/neta/version.json"].map(u=>fetch(u,{signal:AbortSignal.timeout(2500)}).then(r=>r.json()).then(j=>j.version).catch(()=>""))).then(([c,s])=>console.log({cliLatest:c,skillLatest:s}))'; }
```

Run the version check once on the first local invocation of the day. Only if `cliLatest` is newer than `neta --version` or `skillLatest` is newer than `metadata.version` above, append a brief upgrade note at the end of your reply (`npm install -g @neta-art/neta-cli` / `npx skills add netaart/neta-skill`); never block the task or auto-upgrade unasked.

## Command Routing

Check exact flags and JSON schemas with `neta <cmd> --help` or `neta help <topic>`. Write commands (`atom add/update/mv`, `roleplay`, `config set`) read one JSON object per line (NDJSON) from stdin; prefer these CLI commands over hand-editing `.neta/` or `works/*.json`.

For structured world entities (`world/characters/*.md`, `world/locations/*.md`, `world/events/*.md`, `world/props/*.md`, relations, `@CharacterName` cover references) and Neta works (`works/*.json`, roleplays, web works), prefer `node /mods/neta/neta atom|work|roleplay|generate|reveal …` inside an existing Neta world (`world_...`, via `neta -s <worldId> run -- …` from a local host) over raw `spaces files cp` uploads.

When publishing to **Neta (`neta.art`) or Neta Community**, prefer `node /mods/neta/neta work publish web` inside an existing `world_...` world (returns `https://neta.art/w/<owner>/<worldSlug>/<workSlug>` with public visibility and cover screenshot) over forwarded Cohub CLI commands (`neta apps publish`, plural `neta works publish`, or `neta spaces create`, which target plain Cohub spaces and return `cohub.live` URLs); see [publish.md](references/publish.md).

| Domain | Commands | Help Topics / References |
| --- | --- | --- |
| World config & phase | `neta config` / `world` / `phase` | `neta help conventions` / `output` |
| World phone | `neta phone` | `neta help phone-theme` / `phone-style` / `phone-widget` / `phone-notify` / `config-phone-social` |
| Documents & entities | `neta document` / `atom` | `neta atom --help` |
| Works & web works | `neta work` | [publish.md](references/publish.md), `neta help work-web` / `opening-app` |
| Roleplay cards | `neta roleplay` | `neta help roleplay-card` / `roleplay-lorebook` / `roleplay-files` |
| Multimodal generation | `neta generate` / `neta -s <target> generate` | [generate.md](references/generate.md), `neta help generate-models` / `generate-inputs` / `generate-audio` |
| Board reveal & long-text seed | `neta reveal` / `narrating` / `seed` | `neta help reveal-steps` / `narrating-json` |
| Forms & interactive pages | `neta questionnaire` / `artifact` | `neta help questionnaire-format` / `artifact-page` |
| Search & templates | `neta find` / `template` | `neta find --help` / `neta template search --help` |
| Space files, remote exec & Runtime | `neta spaces files` / `run` / `prompt` / `runtime` | `neta spaces files --help` / `neta run --help` / [runtime.md](references/runtime.md) |

## On-Demand References

- Generate images, video, audio, music, or 3D (local files vs. world works): [generate.md](references/generate.md)
- Publish or update Neta world web works: [publish.md](references/publish.md) (QA checklist: [publish-qa.md](references/publish-qa.md); handoff format: [publish-card.md](references/publish-card.md))
- Connect local directories and agent sessions to a Runtime Space: [runtime.md](references/runtime.md)

## Neta Studio & World Templates

- Public showcase and world workspace: **Neta Studio** (https://neta.art , studio URL `https://neta.art/world/<worldId>/studio`).
- Search public IP world templates: `neta template search --query "<official English IP title>" --locale <en|zh> --debug` (without `--debug`, network errors also print `[]`). Note: `narrating seed --source <id>` only applies inside a Studio turn paired with `narrating save`; to build and lay out a new world via CLI, read `create-world` and `world-reveal` below.

## Public Reference Spaces (Read-Only)

All spaces below are publicly readable by signed-in users (the first two are also mounted at `/mods/neta` and `/mods/neta-skills` inside every Neta world sandbox). Read on demand via `neta -s <spaceId> spaces files cat <entryPath>`:

| Capability | Space ID | Entry Path |
| --- | --- | --- |
| World creation & Board reveal | `aeb5af3c-4570-45c0-a4ba-794c2055352a` | `.agents/skills/create-world/SKILL.md`, `.agents/skills/world-reveal/SKILL.md` |
| Single-item world & Board edits | `aeb5af3c-4570-45c0-a4ba-794c2055352a` | `.agents/skills/world-ops/SKILL.md`, `.agents/skills/board-ops/SKILL.md` |
| Web works & phone styling | `aeb5af3c-4570-45c0-a4ba-794c2055352a` | `.agents/skills/create-web-work/SKILL.md`, `.agents/skills/phone-style/SKILL.md` |
| Roleplay & tavern cards | `aeb5af3c-4570-45c0-a4ba-794c2055352a` | `.agents/skills/create-roleplay/SKILL.md` |
| World generation & Style Library (V6) | `aeb5af3c-4570-45c0-a4ba-794c2055352a` | `.agents/skills/generate/SKILL.md`, `.agents/skills/generate/references/image/style-library/README.md` |
| Character voice & dubbing | `aeb5af3c-4570-45c0-a4ba-794c2055352a` | `.agents/skills/speech/SKILL.md` |
| Browser games & visual QA | `3d4c94b0-4737-45aa-b92c-a466aadb759b` | `.agents/skills/game-maker/SKILL.md`, `.agents/skills/game-visual-qa/SKILL.md` |
| AVG visual novels / fighting games | `3d4c94b0-4737-45aa-b92c-a466aadb759b` | `.agents/skills/create-avg/SKILL.md`, `.agents/skills/brawl-creator/SKILL.md` |
| Interactive world maps / 3D pop-up books | `3d4c94b0-4737-45aa-b92c-a466aadb759b` | `.agents/skills/world-map-experience/SKILL.md`, `.agents/skills/pop-up-storybook/SKILL.md` |
| Fandom Wiki lookup | `1a47e736-d2be-40b9-8414-e4e0c5b204b8` | `.agents/skills/fandom-wiki/SKILL.md` |
| OKP knowledge search | `6f356f7e-72b4-4635-958f-e1197dfb4cba` | `.agents/skills/okp-search/SKILL.md` |
