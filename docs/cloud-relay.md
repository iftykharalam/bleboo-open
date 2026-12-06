# Cloud relay pattern ("home bridge")

Remote control of LAN/BLE devices without opening ports:

```
 app  --HTTPS-->  relay (your server)  <--WebSocket (outbound)--  home bridge  --LAN/BLE-->  device
```

- The home bridge (a small script on a computer or Pi at home) connects **out** to the relay and receives commands.
- The relay stores last-known state per device and queues the newest wish when the bridge is offline, replaying it on reconnect.
- Separate credentials for the app and the bridge; per-user isolation; rate limits; HTTPS only.
- The app treats "bridge offline" as a clear, specific reason on the Cloud route.
