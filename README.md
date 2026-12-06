# BleBoo (open ideas)

Ideas, patterns and small sample code from **BleBoo**: one calm app that controls
a mixed home of lights and plays your music, with graceful fallback between
Wi-Fi, Bluetooth and a cloud relay.

This repository contains **concepts and generic examples only**. It has no
service endpoints, keys, device identifiers or private server details.

## What is in here

- [docs/architecture.md](docs/architecture.md): the overall design (transports, failover, sync).
- [docs/failover.md](docs/failover.md): local Wi-Fi → Bluetooth → cloud route selection, and honest status.
- [docs/ui-principles.md](docs/ui-principles.md): the minimal dashboard, groups, scenes, and tile rules.
- [docs/sync.md](docs/sync.md): syncing a small device library across phones without iCloud.
- [docs/cloud-relay.md](docs/cloud-relay.md): a generic "home bridge" relay pattern for reaching LAN/BLE devices remotely.
- [docs/music-connect.md](docs/music-connect.md): a Spotify-Connect-style "which device is playing" design.
- [docs/music-offline.md](docs/music-offline.md): real local downloads and offline mode.
- [examples/](examples): small, self-contained Swift and Python sketches.

## Principles

1. Be honest about state: green means actually reachable, never "configured".
2. The dashboard stays minimal; scenes and group controls carry the power.
3. Every device has one source of truth for its route and reachability.
4. Secrets never live in git; they live in the Keychain and on your own server.

## Contributing

Ideas and improvements welcome via issues and pull requests. Please do not
include real keys, tokens, hostnames or device IDs in any contribution.

Licensed under the MIT licence.
