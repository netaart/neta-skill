# Publishing Works to Neta & Neta Community

Whenever the user wants a **`neta.art` work URL** or **Neta Community** visibility, prefer `node /mods/neta/neta work init|publish web` inside an existing Neta world (`world_...`). Forwarded commands such as `neta apps publish`, plural `neta works publish`, and `cohub apps publish` invoke the underlying `cohub` CLI—they produce `cohub.live` links without Neta world `meta.json` registration or cover screenshots, so reserve them for plain Cohub Space App management when explicitly requested.

Likewise, prefer an existing `world_...` world from `neta spaces ls --json` (or the user's `https://neta.art/world/world_.../studio` link) over `-s home` or `neta spaces create` (which creates a plain Cohub space rather than a Neta Studio world). If the user has no `world_...` world yet, guide them to create one at `https://neta.art/world/new` first and share its ID or Studio URL.

## 1. End-to-End Web Work Publish from a Local Host

Work `<slug>` segments use lowercase letters, digits, and hyphens only (e.g., `my-game`). For projects with a build step, build locally first (e.g., producing `./dist`), then run the publish workflow against the remote world sandbox where `COHUB_SPACE_ID` and `COHUB_EXECUTION_TOKEN` are injected:

```bash
target=world_xxxxxxxxxxxxxxxxxxxxxxxxxx

# 1) Initialize the web work stub in the target world and read data.workDir (normalized to works/webs/<slug> in newer worlds)
neta -s "$target" run -- node /mods/neta/neta work init web works/web/my-game --title "My Game"

# 2) Upload static files into data.workDir on the target world (directory contents land under --dir)
work_dir=works/webs/my-game
neta -s "$target" spaces files upload ./dist --dir "$work_dir/dist" --json

# 3) Publish inside the target world sandbox (registers public visibility, cover capture, and data.previewUrl)
neta -s "$target" run -- node /mods/neta/neta work publish web "$work_dir" --from "$work_dir/dist"
```

When already running inside the target world's cloud sandbox, omit the outer `neta -s "$target" run --` wrapper and run `node /mods/neta/neta …` directly. Prefer running `work publish web` via `run --` inside the world rather than bare in a local folder (which skips online registration).

## 2. Neta Community Readiness & Key Rules

- **Community visibility & URL**: `work publish web` registers the web work with `visibility: "public"` and `status: "published"`, returning `data.previewUrl` (`https://neta.art/w/<username>/<worldSlug>/<workSlug>`). Prefer delivering this verified `neta.art` `previewUrl` over `cohub.live` or `public.cohub.live` asset links.
- **World slug & Neta username**: If publish returns `world_slug_required`, choose a short, readable kebab-case slug from the world's name or theme (romanize non-Latin names rather than using `world_...` or UUIDs), set it, and retry publish:
  ```bash
  neta -s "$target" run -- node /mods/neta/neta world slug set misty-harbor
  ```
  If `previewUrl` uses `/w/<workId>` because the account has no Neta username yet, let the user know they can set their Neta ID in Studio Share or Account settings to unlock the `/w/<username>/<worldSlug>/<workSlug>` address.
- **Cover thumbnail**: Community cards for web works rely on a preview cover. Confirm `data.thumbnailTask` completes cleanly, or set a custom PNG cover in the world workspace (`neta -s "$target" run -- node /mods/neta/neta work thumbnail set "$work_dir" --file <workspace-png-path>`).
- **Layout, relative paths & in-place updates**: If `index.html` sits directly in `$work_dir`, upload to `$work_dir` and omit `--from`; pass `--entry <relative-file>` for non-`index.html` entry files. Reference assets with relative paths (`./assets/app.js`) rather than root-relative `/assets/...` so CDN subpath serving resolves cleanly. For updates, re-upload files and re-run `work publish web` on the same `$work_dir` to preserve the existing work ID (let the CLI manage `meta.json` rather than editing it or writing into `/public`). First publish on phone-enabled worlds also adds the app to the world phone (`data.phoneApp`); see `neta help work-web`, `phone-widget`, and `opening-app`.
- **Migrating an existing `cohub.live` web app to Neta**: If a web work was previously published via `neta apps publish` / `cohub apps publish`, reuse the local build (or download it with `neta apps download <app>`) and publish it into a `world_...` world via Step 1 above so it gains a Neta world entry, cover thumbnail, and `https://neta.art/w/...` community page.
- **QA & handoff**: Verify against [publish-qa.md](publish-qa.md), confirm the returned `data.previewUrl` opens cleanly, and deliver using [publish-card.md](publish-card.md).

## 3. Sharing Media Works & Roleplays to Neta Community

In-world images, videos, audio, 3D (`node /mods/neta/neta generate …` or `work import`), roleplays (`node /mods/neta/neta roleplay …`), and character entities (`atom`) are stored inside the world workspace (`works/<id>.json` and `world/characters/*.md`), while `neta work publish` currently handles `web` works only.

To bring these creations onto Neta Community with a `https://neta.art/w/...` page, prefer authoring/saving them inside a `world_...` world, handing the user the World Studio URL (`https://neta.art/world/<worldId>/studio`) rather than raw `public.cohub.live` or `router-files.neta.art` storage URLs, and inviting them to click **Share (分享)** on the work card in Studio (one click publishes the public share bundle to Neta Community and copies its `https://neta.art/w/...` link).
