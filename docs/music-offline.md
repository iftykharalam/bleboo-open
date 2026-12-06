# Real local downloads

- Background URL session, 2-3 concurrent downloads, retry with backoff, resumable ranges.
- Reject HTML/JSON error pages; verify size and that the file is playable with a real duration.
- Store in Application Support (not Caches), exclude from backup, keep an index with size/format/date.
- Cache cover art and lyrics with the audio so offline playback is complete.
- Playback prefers the local file; an "offline mode" skips tracks that cannot play.
