# Neta Skill

English | [简体中文](README.zh-CN.md)

Give your local coding agent (Claude Code, Codex, Cursor, Antigravity, and more) direct access to **[Neta](https://neta.art)** creation and publishing workflows—generate multimodal assets, author Neta worlds, and ship shareable web works right from your chat or terminal without leaving your dev environment.

## What You Can Do

- **Generate Multimodal Assets**: Generate or edit images, videos, speech, music, and 3D models—saved either directly into your local project directory or as works inside a Neta world.
- **Publish Neta World Web Works**: Upload and publish local HTML pages, browser games, or built frontend bundles (such as `dist/`) into a Neta world, get a shareable `neta.art` URL, and push in-place updates anytime.
- **Author Worlds & Interactive Experiences**: Configure world lore, characters, locations, world phones, and interactive roleplays (including SillyTavern character cards), or bootstrap from public templates on [Neta Studio](https://neta.art).
- **Connect Local Workspaces (Runtime)**: Sync local project directories and native agent sessions (Claude Code, Codex, Cursor, Antigravity, Pi, etc.) to a cloud Runtime Space for continued collaboration.

## Quick Start

### 1. Install Neta CLI & Sign In

Requires Node.js 24 or later:

```bash
npm install -g @neta-art/neta-cli
neta auth login
```

Complete browser authentication as prompted, then verify your session:

```bash
neta auth whoami
```

### 2. Install This Skill

**Option A: One-line install (auto-detects installed coding agents)**

```bash
npx skills add netaart/neta-skill
```

**Option B: Copy manually to your agent's local skills directory**

```bash
git clone https://github.com/netaart/neta-skill.git

# Claude Code
mkdir -p ~/.claude/skills && cp -R neta-skill/skills/neta ~/.claude/skills/neta

# Codex
mkdir -p ~/.codex/skills && cp -R neta-skill/skills/neta ~/.codex/skills/neta

# Shared Agent Skills directory (Antigravity / Cursor / etc.)
mkdir -p ~/.agents/skills && cp -R neta-skill/skills/neta ~/.agents/skills/neta
```

### 3. Ask Your Agent in Any Language

Once installed, prompt your agent naturally in English, Chinese, or any language (include your `https://neta.art/world/world_.../studio` link or world ID when targeting a specific Neta world):

- *"Generate 3 watercolor character portraits and save them into `./assets`."*
- *"Publish my project's `dist/` folder as a web work in `world_...` and give me the shareable link."*
- *"Import this tavern character card into `world_...` and set up the main cast."*
- *"Connect this local project to a cloud Runtime Space without screen sharing."*

## Repository Layout

```text
skills/neta/
├── SKILL.md                   # Entrypoint (target gate, execution boundaries & routing)
├── version.json               # Skill version metadata
├── references/
│   ├── generate.md            # Local asset generation vs. in-world multimodal works
│   ├── publish.md             # End-to-end publishing and updating of Neta world web works
│   ├── publish-qa.md          # Relative paths, world phone viewport & share-preview QA
│   ├── publish-card.md        # Delivery summary templates for new and updated works
│   └── runtime.md             # Local workspace & multi-harness Runtime sync
└── scripts/
    ├── target_guard.py        # Verify target resolves to a real Neta World (world_...)
    ├── update.py              # Two-step upload + publish argv planner for Neta web works
    └── references.py          # Public reference Space topic index
```

## Links

- **Neta Studio** (create & manage worlds, public showcase, and templates): https://neta.art
- **Neta CLI**: https://www.npmjs.com/package/@neta-art/neta-cli

## License

[MIT](LICENSE)
