# Publishing Works to Neta & Neta Community

## Hard Guardrails (Never Publish as a Plain Cohub App)

1. **Require an explicit, verified Neta World (`world_...`)**:
   - **Never** publish when the user has not explicitly specified or confirmed a target Neta World—even if their account has only one `world_...` world. Run `neta spaces ls --json`, filter strictly to entries where `name` starts with `world_`, and ask the user to confirm the target World first.
   - If the user has **zero** `world_...` worlds, **stop immediately**—never fall back to `home`, never target a plain Cohub Space, and never run `neta spaces create`. Ask the user to create a Neta World at `https://neta.art/world/new` and share its `world_...` ID or `https://neta.art/world/world_.../studio` link.
   - Before uploading or initializing, run `python3 <skill_dir>/scripts/target_guard.py "$target"`. If a user-named Space has `name` not starting with `world_` (a plain Cohub Space), **stop**, tell the user that Space is a plain Cohub Space rather than a Neta World, list their `world_...` worlds, and wait for their explicit instruction.
2. **Dual-Explicit Cohub App Gate**:
   - For **Neta World works** (the default), use **only** `node /mods/neta/neta work init|publish web` executed inside the confirmed `world_...` sandbox (`neta -s "$target" run -- …`). **Never** use `neta works publish` (plural), `cohub apps publish`, or omit `-s` on `neta apps publish` / `neta public upload`—they bypass Neta World `meta.json` registration and cover screenshots, silently defaulting to `cohub.live/<user>/home/w/...`.
   - You may run `neta -s <target> apps publish <slug> ...` (or `neta -s <target> public upload ...`) **ONLY** when the user explicitly requests **BOTH**:
     - **(a)** a **Cohub App / `cohub.live` URL** (not a Neta World work), **AND**
     - **(b)** an **explicit target Space** (`<owner>/<slug>`, `<spaceId>`, or `home`).
   - If the user asks for a Cohub App **without** naming a target Space, **do NOT omit `-s` and do NOT default to `home`**—run `neta spaces ls --json` and ask the user which Space to publish to.
   - When both (a) and (b) are explicitly provided, run:
     ```bash
     python3 <skill_dir>/scripts/target_guard.py "$target" --allow-cohub-space
     neta -s "$target" apps publish <slug> --source local --dir ./dist --visibility public --json
     ```
     (Check exact flags with `neta apps publish --help` if needed, and always keep `-s "$target"` explicit.)

## 1. End-to-End Web Work Publish from a Local Host

Work `<slug>` segments use lowercase letters, digits, and hyphens only (e.g., `my-game`). Build locally first if needed (e.g., `./dist`), verify the confirmed target World, then publish inside the remote world sandbox:

```bash
target=world_xxxxxxxxxxxxxxxxxxxxxxxxxx

# 0) Verify target is a real Neta World (name starts with world_); aborts if home or plain Cohub Space
python3 <skill_dir>/scripts/target_guard.py "$target"

# 1) Initialize the web work stub in the target world and read data.workDir (normalized to works/webs/<slug>)
neta -s "$target" run -- node /mods/neta/neta work init web works/web/my-game --title "My Game"

# 2) Upload static files into data.workDir on the target world
work_dir=works/webs/my-game
neta -s "$target" spaces files upload ./dist --dir "$work_dir/dist" --json

# 3) Publish inside the target world sandbox (registers public visibility, cover capture, and data.previewUrl)
neta -s "$target" run -- node /mods/neta/neta work publish web "$work_dir" --from "$work_dir/dist"
```

For subsequent updates to an existing `$work_dir`, you may also preview the exact two-step upload + publish commands via `python3 <skill_dir>/scripts/update.py "$target" "$work_dir" ./dist [--entry index.html]`. When already running inside the target world's cloud sandbox, omit `neta -s "$target" run --` and invoke `node /mods/neta/neta …` directly. Never run `work publish web` bare in a local folder.

## 2. Neta Community Readiness & Key Rules

- **Verified `neta.art` URL**: `work publish web` registers `visibility: "public"` and `status: "published"`, returning `data.previewUrl` (`https://neta.art/w/<username>/<worldSlug>/<workSlug>`). Never deliver a `cohub.live` link, a `public.cohub.live` storage link, or any `/w/<username>/home/...` URL as a Neta publish result.
- **World slug & Neta username**: If publish returns `world_slug_required`, choose a short, readable kebab-case slug from the world's name or theme (romanize non-Latin names rather than using `world_...` or UUIDs), set it, and retry publish:
  ```bash
  neta -s "$target" run -- node /mods/neta/neta world slug set misty-harbor
  ```
  If `previewUrl` uses `/w/<workId>` because the account has no Neta username yet, let the user know they can set their Neta ID in Studio Share or Account settings to unlock `/w/<username>/<worldSlug>/<workSlug>`.
- **Cover thumbnail**: Confirm `data.thumbnailTask` completes cleanly, or set a custom PNG cover (`neta -s "$target" run -- node /mods/neta/neta work thumbnail set "$work_dir" --file <workspace-png-path>`).
- **Layout, relative paths & in-place updates**: If `index.html` sits directly in `$work_dir`, upload directly to `$work_dir` and omit `--from`; pass `--entry <relative-file>` for non-`index.html` entry files. Use relative asset paths (`./assets/app.js`) rather than root-relative `/assets/...`. Re-upload and re-run `work publish web` on the same `$work_dir` to preserve the existing work ID.
- **Migrating a mistakenly published `cohub.live` app to Neta**: Reuse the local build (or `neta apps download <app>`) and publish it into a user-confirmed `world_...` world via Step 1 above.
- **QA & handoff**: Verify against [publish-qa.md](publish-qa.md), confirm `data.previewUrl` opens cleanly, and deliver using [publish-card.md](publish-card.md).

## 3. Sharing Media Works & Roleplays to Neta Community

In-world images, videos, audio, 3D (`node /mods/neta/neta generate …` or `work import`), roleplays (`node /mods/neta/neta roleplay …`), and character entities (`atom`) live inside the confirmed `world_...` workspace (`works/<id>.json` and `world/characters/*.md`), while `neta work publish` handles `web` works only.

Author and save them inside the confirmed `world_...` world, give the user the World Studio URL (`https://neta.art/world/<worldId>/studio`) rather than raw storage URLs, and invite them to click **Share (分享)** on the work card in Studio to publish its `https://neta.art/w/...` community page.
