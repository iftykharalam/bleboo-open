# Architecture

```
 iPhone / iPad / Mac app (SwiftUI)
   |  route per device: Local Wi-Fi  ->  Bluetooth  ->  Cloud
   |
   +-- Lights (Wi-Fi/BLE)      direct commands on the local network or BLE
   +-- Smart switches (Tuya)   local protocol on the LAN, cloud API as fallback
   +-- Music client            your own streaming backend, local downloads
   +-- Account sync            small encrypted JSON document on your own server
   +-- Cloud relay             home bridge connects OUT; the app talks to the relay
```

## Layers

- **Device layer**: one small controller per device family. Each reports `reachable`
  (is some route working right now) and the active route.
- **Router**: chooses the route, retries, and never lies about state.
- **Home view**: reads only the router's state; one tile per device, grouped
  (mood lighting / room lighting / other).
- **Scenes**: named lists of device actions executed in parallel with timeouts.
- **Sync**: a per-item last-writer-wins merge with tombstones.

## Non-goals

No vendor cloud lock-in for local control; local first, cloud as the last resort.
