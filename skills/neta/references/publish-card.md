# Publish Delivery Card

Prefer delivering the verified `https://neta.art/w/...` `data.previewUrl` returned by `work publish web` (e.g., `https://neta.art/w/<owner>/<worldSlug>/<workSlug>`) over raw `cohub.live` or CDN asset links. Open and verify the page works properly, and translate the template below into the user's conversation language. Stick to verified `previewUrl` outputs—if `previewUrl` is missing, explain why (e.g., registration was skipped outside the target world sandbox) and finish publishing in the target `world_...` first.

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
