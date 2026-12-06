# Syncing a small device library without iCloud

Free developer accounts cannot use iCloud entitlements, so sync through your own server:

- One JSON document per user: `{ schema, maps: { key: { id: { modified, deleted, data } } }, secrets, settings }`.
- Merge per item by latest `modified`; deletions are tombstones kept ~90 days; ties go to the tombstone, then the larger canonical JSON so merges are order independent.
- Optimistic concurrency: `PUT` with `base_rev`; on conflict merge the returned document and retry.
- Push after a short debounce; pull on launch, foreground and when a push notification arrives over a WebSocket.
- Never sync per-device identifiers (for example Bluetooth peripheral IDs).
- Encrypt the document at rest on the server (AES-GCM) and use HTTPS only.
- Secrets (device keys) stay in the Keychain locally; the synced copy is encrypted server-side.
