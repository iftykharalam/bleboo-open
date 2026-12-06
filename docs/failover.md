# Route failover and honest status

Order: **local Wi-Fi, then Bluetooth, then cloud**. Rules that worked well:

1. A route is `connected` only after a real round trip (not just "socket opened").
2. A device is "online" only if a route is connected **and** state is fresh
   (for example updated in the last ~75 s). Cloud-only devices poll every ~10-30 s.
3. Keep the working route. Switch only after two consecutive failures, and switch
   back to the preferred route as soon as it recovers.
4. Backoff ramps 5 s, 15 s, 30 s, 60 s and resets on user action, foreground and
   any related state change. Always offer "Retry now".
5. Show each route as one of: In use, Connected, Ready, Connecting, Not available
   (with a one-line reason). Exactly one route is "In use".
6. A device that only works through a paired parent (for example a strip relayed by
   a lamp) is offline whenever the parent is. Never show a stale colour as current.
7. "Sync on" is an intent; "Synced" is a verified state. Display them differently.
8. If a device has no Bluetooth at all, say so once, cache the result for a week and
   stop probing.
