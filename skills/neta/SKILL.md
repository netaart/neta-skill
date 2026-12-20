---
name: neta
metadata:
  version: "3.5.0"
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

Use `neta` (`@neta-art/neta-cli`, requires Node ≥ 24). Reply and fill user-facing templates in the user's conversation language.

## Target Gate (Mandatory Before Any Upload, Generation, Write, or Publish)

Underlying forwarded commands in `neta` silently fall back to the user's personal Cohub `home` Space whenever `-s` is omitted, producing `cohub.live/<user>/home/...` assets that are invisible in Neta Studio. Enforce these four rules on every host invocation:

1. **Always pass `-s <target>` explicitly** on every host command that uploads, reads/writes Space files, generates media, runs sandbox commands, or publishes (`neta -s <target> …`). **Never** run any Space-scoped or generation command without `-s`.
2. **Never default to `home` or a plain Cohub Space**:
   - In `neta spaces ls --json` and `neta -s <target> spaces get --json`, a real **Neta World** always has `name` matching `^world_[0-9A-HJKMNP-TV-Z]{26}$`.
   - Any Space whose `name` does **not** start with `world_` (including `slug: "home"` and spaces created via `spaces create`) is a **plain Cohub Space**, not a Neta World—it has no `/mods/neta` mount and no Neta Studio Works shelf.
   - **Never** pass `-s home` and **never** target a non-`world_...` Space unless the user **explicitly named `home` or that specific Cohub Space** in their request. **Never** run `neta spaces create`.
3. **Require an explicit user-confirmed target (Ask, Never Guess)**:
   - If the user did not specify which World or Space to use—**even if their account has only one `world_...` world**—do **not** auto-pick a target or fall back to `home`.
   - Run `neta spaces ls --json`, filter strictly to unarchived entries where `name` starts with `world_`, and ask the user to confirm which Neta World (`world_...`) to use.
   - If the account has **zero** `world_...` entries, **stop immediately** (do not upload, generate, or publish anywhere) and ask the user to create a Neta World at `https://neta.art/world/new` first and share its `world_...` ID or `https://neta.art/world/world_.../studio` URL.
4. **Verify target & gate Cohub App publish commands (Dual-Explicit Rule)**:
   - Before writing, uploading, generating, or publishing to a user-provided target, verify it with `python3 <skill_dir>/scripts/target_guard.py <target>` (pass `--allow-cohub-space` **only** when the user explicitly asked to use `home` or a plain Cohub Space). If the user named a Space that turns out to be a plain Cohub Space (`name` does not start with `world_`) while asking for a Neta work/publish, **stop**, explain that it is a plain Cohub Space rather than a Neta World, list their `world_...` worlds, and ask for confirmation before proceeding.
   - Default publish path: **always** publish Neta web works via `node /mods/neta/neta work init|publish web` inside a confirmed `world_...` world; see [publish.md](references/publish.md). **Never** run `neta works publish` (plural), `cohub apps publish`, or bare `neta apps publish` / `neta public upload` without `-s`.
   - **Dual-Explicit Cohub App Exemption**: `neta -s <target> apps publish <slug> ...` (or `neta -s <target> public upload ...`) is allowed **ONLY** when the user explicitly requests **BOTH**:
     - **(a)** a **Cohub App / `cohub.live` URL** (not a Neta World work), **AND**
     - **(b)** an **explicit target Space** (`<owner>/<slug>`, `<spaceId>`, or `home`).
     If (a) is requested **without** (b), **stop**, run `neta spaces ls --json`, and ask which Space to use—never omit `-s` and never default to `home`. When **both (a) and (b)** are explicit, run `python3 <skill_dir>/scripts/target_guard.py <target> --allow-cohub-space`, then invoke `neta -s <target> apps publish <slug> --source local --dir <dir> --visibility public --json` with explicit `-s <target>`.

## Execution Contexts

1. **Host & remote-management commands** (`auth`, `spaces`, `models`, `tasks`, `runtime`, `run`, `prompt`, and `neta -s <worldId> generate`): run directly on the local machine using `~/.config/cohub/auth.json`. Pass `-s <worldId>` (`world_...`, resolved automatically to that world's Space ID); pass a non-world `<spaceId>`, `<owner>/<slug>`, or `home` **only** when explicitly requested by the user.
2. **World workspace commands** (`config`, `world`, `phase`, `phone`, `document`, `atom`, `work`, `roleplay`, `generate <media>`, `narrating`, `reveal`, `seed`, `questionnaire`, `artifact`, `find`): read/write `/workspace` inside a Neta world cloud sandbox and require sandbox-injected `COHUB_SPACE_ID` and `COHUB_EXECUTION_TOKEN`.
   - **Inside a Neta world cloud sandbox**: run `node /mods/neta/neta <cmd> …` directly.
   - **From a local machine targeting a confirmed Neta world**: transfer files with `neta -s <worldId> spaces files …`, and execute world commands via `neta -s <worldId> run -- node /mods/neta/neta <cmd> …`. Never run `work publish` or world mutations bare in a local folder (skips online registration).

## Environment & Target Discovery

```bash
neta --version                                        # @neta-art/neta-cli version
neta auth whoami --json                               # Check sign-in state; run neta auth login if needed
neta spaces ls --json                                 # List spaces; real Neta Worlds have name starting with "world_"
python3 <skill_dir>/scripts/target_guard.py <target>  # Verify <target> resolves to a real Neta World (name == world_...)

# Check upstream CLI & Skill versions at most once per day on local hosts (0ms skip if checked today or in sandbox)
f=~/.cache/neta-skill/check-date; [ -n "$COHUB_EXECUTION_TOKEN" ] || [ "$(cat "$f" 2>/dev/null)" = "$(date +%F)" ] || { mkdir -p "${f%/*}" && date +%F >"$f"; node -e 'Promise.all(["https://registry.npmjs.org/@neta-art/neta-cli/latest","https://raw.githubusercontent.com/netaart/neta-skill/main/skills/neta/version.json"].map(u=>fetch(u,{signal:AbortSignal.timeout(2500)}).then(r=>r.json()).then(j=>j.version).catch(()=>""))).then(([c,s])=>console.log({cliLatest:c,skillLatest:s}))'; }
```

Run the version check once on the first local invocation of the day. Only if `cliLatest` is newer than `neta --version` or `skillLatest` is newer than `metadata.version` above, append a brief upgrade note at the end of your reply (`npm install -g @neta-art/neta-cli` / `npx skills add netaart/neta-skill`); never block the task or auto-upgrade unasked.

## Command Routing

Check exact flags and JSON schemas with `neta <cmd> --help` or `neta help <topic>`. Write commands (`atom add/update/mv`, `roleplay`, `config set`) read one JSON object per line (NDJSON) from stdin; never hand-edit `.neta/` or `works/*.json`.

For structured world entities (`world/characters/*.md`, `world/locations/*.md`, `world/events/*.md`, `world/props/*.md`, relations, `@CharacterName` cover references) and Neta works (`works/*.json`, roleplays, web works), always run `node /mods/neta/neta atom|work|roleplay|generate|reveal …` inside a confirmed Neta world (`world_...`, via `neta -s <worldId> run -- …` from a local host).

| Domain | Commands | Help Topics / References |
| --- | --- | --- |
| Target verification & updates | `scripts/target_guard.py` / `scripts/update.py` | Target Gate above, [publish.md](references/publish.md) |
| World config & phase | `neta config` / `world` / `phase` | `neta help conventions` / `output` |
| World phone | `neta phone` | `neta help phone-theme` / `phone-style` / `phone-widget` / `phone-notify` / `config-phone-social` |
| Documents & entities | `neta document` / `atom` | `neta atom --help` |
| Works & web works | `neta work` | [publish.md](references/publish.md), `neta help work-web` / `opening-app` |
| Roleplay cards | `neta roleplay` | `neta help roleplay-card` / `roleplay-lorebook` / `roleplay-files` |
| Multimodal generation | `neta -s <worldId> generate` / in-world `generate` | [generate.md](references/generate.md), `neta help generate-models` / `generate-inputs` / `generate-audio` |
| Board reveal & long-text seed | `neta reveal` / `narrating` / `seed` | `neta help reveal-steps` / `narrating-json` |
| Forms & interactive pages | `neta questionnaire` / `artifact` | `neta help questionnaire-format` / `artifact-page` |
| Search & templates | `neta find` / `template` | `neta find --help` / `neta template search --help` |
| Space files, remote exec & Runtime | `neta -s <worldId> spaces files` / `run` / `runtime` | `neta spaces files --help` / `neta run --help` / [runtime.md](references/runtime.md) |

## On-Demand References

- Generate images, video, audio, music, or 3D (local files vs. world works): [generate.md](references/generate.md)
- Publish or update Neta world web works: [publish.md](references/publish.md) (QA checklist: [publish-qa.md](references/publish-qa.md); handoff format: [publish-card.md](references/publish-card.md))
- Connect local directories and agent sessions to a Runtime Space: [runtime.md](references/runtime.md)

## Neta Studio & World Templates

- Public showcase and world workspace: **Neta Studio** (https://neta.art , studio URL `https://neta.art/world/<worldId>/studio`).
- Search public IP world templates: `neta template search --query "<official English IP title>" --locale <en|zh> --debug` (without `--debug`, network errors also print `[]`). Note: `narrating seed --source <id>` only applies inside a Studio turn paired with `narrating save`; to build and lay out a new world via CLI, read `create-world` and `world-reveal` below.

## Public Reference Spaces (Read-Only)

All spaces below are publicly readable by signed-in users (the first two are also mounted at `/mods/neta` and `/mods/neta-skills` inside every Neta world sandbox). Read on demand via `neta -s <spaceId> spaces files cat <entryPath>` (or list topics with `python3 <skill_dir>/scripts/references.py`):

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
