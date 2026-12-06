# "Which device is playing" (Spotify-Connect style)

- Each signed-in client registers as a device (id, name, kind) and long-polls for changes (also its heartbeat).
- One device is **active** and makes the sound; it reports queue, index, play state and position.
- Others send transport commands (play, pause, next, previous, seek) or transfer playback.
- A device that stops polling for ~45 s is dropped; if it was active, playback pauses.
- Positions are compensated with the server clock so every client shows the same time.
- When another device is active, your player becomes a remote with a "Listen here" button.
