# Publish Delivery Card

For **Neta World works** (default), deliver **only** the verified `https://neta.art/w/...` `data.previewUrl` returned by `work publish web` inside a user-confirmed `world_...` Neta World (e.g., `https://neta.art/w/<owner>/<worldSlug>/<workSlug>`). Never deliver a `cohub.live` link, a raw storage/CDN URL, or any `/w/<owner>/home/...` URL for a Neta World publish. If `previewUrl` is missing or points to `home` / `cohub.live`, stop, explain why, and complete publishing inside the confirmed `world_...` world first.

For an **explicit Cohub App publish** (where the user explicitly requested **both** a Cohub App / `cohub.live` URL **and** an explicit target Space), you may deliver the verified `https://cohub.live/<owner>/<explicit-space>/w/<slug>` `publicUrl` returned by `neta -s <target> apps publish ...`. Never deliver an implicit/unconfirmed `home` URL.

## Initial Publish Template

```markdown
### <Work Title> · <Publish Status>

[Open Neta Work](<data.previewUrl>)

<Target world, verified features and device viewports, plus any known limitations>
```

## Update Delivery Template

```markdown
<Summary of changes and user-visible impact>

[Open Neta Work](<data.previewUrl>)

<Verification results, unverified items, or known issues>
```
