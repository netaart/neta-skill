# Multimodal Generation

Choose the command path based on where the output should land—their flags and environment contracts differ:

- **Save directly to a local directory (e.g., `./assets/out.png`)**: run the forwarded generator with a leading `-s <target>` flag on the local host (bill to `-s home` or a specific `<spaceId|worldId>`).
- **Save as a Neta world work (`works/<id>.json` + `world/media/studio/`, with `@CharacterName` references)**: run `node /mods/neta/neta generate <image|video|audio|3d>` inside the target world sandbox (prefix with `neta -s <worldId|spaceId> run -- …` from a local host; never run bare locally).

## 1. Generate Assets to a Local Directory

```bash
# Inspect multimodal models, input roles, parameter contracts, and pricing
neta models ls --model-type multimodal [--category image|video|audio|3d] --json
neta models show <model> --json

# Synchronous generation to a local path (local files upload to an unlisted URL by default; pass --inline to keep inline)
neta -s home generate "<prompt>" -m <model> [--image ./ref.png] [--inline] [--param key=value] -o ./assets/out.png --json

# Use --async for long-running tasks (video / audio / 3D), then poll via taskRunId
neta -s home generate "<prompt>" -m <model> --image first_frame=./in.png --async --json
neta tasks get <taskRunId> --json
```

## 2. Generate Works Inside a Neta World

```bash
# 1) Always check the world's active model contract first (undeclared --param keys and --model are rejected)
node /mods/neta/neta generate image params
node /mods/neta/neta generate video params [--image <source>]...
node /mods/neta/neta generate audio params
node /mods/neta/neta generate 3d params [--param operation=<operation>]

# Override the active world model per call without web UI checkboxes (IMAGE / VIDEO / AUDIO / 3D):
neta -s <worldId> run -- env NETA_DEFAULT_IMAGE_MODEL=<model> node /mods/neta/neta generate image params
neta -s <worldId> run -- env NETA_DEFAULT_IMAGE_MODEL=<model> node /mods/neta/neta generate image --prompt "@Lynn, standing beneath the lighthouse" --work-title "Lynn at the Lighthouse"

# 2) Submit generation (writes works/<id>.json and world/media/studio/)
node /mods/neta/neta generate image --prompt "@Lynn, standing beneath the lighthouse" --work-title "Lynn at the Lighthouse" [--param aspect_ratio=3:4]
node /mods/neta/neta generate video --prompt "<prompt>" --image first_frame=uploads/in.png --async
node /mods/neta/neta generate audio --prompt "<prompt>" --async
node /mods/neta/neta generate 3d --param operation=image-to-3d --image uploads/in.png --async
```

- **Models & character references**: Default models follow `NETA_DEFAULT_<IMAGE|VIDEO|AUDIO|3D>_MODEL` (details: `neta help generate-models`, `generate-inputs`, `generate-audio`). `@CharacterName` in `--prompt` must be its own comma- or punctuation-delimited segment (`"@Lynn, under the lighthouse"` or `"@林恩，站在灯塔下"` resolves; `"@Lynn under..."` does not). Search existing art via `find images "<name>"` before generating a recurring character. Pass `--target-work <workId>` to update an existing work in place (still pass its source image via `--image`).
- **Async status**: Prefer non-blocking `generate status <taskRunId>` (`generate reconcile <taskRunId>` blocks up to 30 minutes—avoid running it inside short-timeout shells).
- **Prevent duplicate charges**: Confirm ambiguous or expensive batch requests beforehand. Whenever a `taskRunId` exists or a call's outcome is uncertain, check `generate status`, `tasks get`, or `work list` first; resubmit only if no task started or status is `GENERATION_FAILED`.
- **Share to Neta Community**: Media generated inside a world is stored in `works/<id>.json`; to publish a public `https://neta.art/w/...` card onto Neta Community instead of sharing raw storage URLs, open the world in Studio (`https://neta.art/world/<worldId>/studio`) and click **Share (分享)** on the work card (see [publish.md](publish.md#3-sharing-media-works--roleplays-to-neta-community)).
