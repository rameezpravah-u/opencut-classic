# Handoff to the Social Media tab

The Social Media tab posts organically (Instagram, Facebook, Pinterest, X, YouTube Shorts). It cannot see this
repository or this tab's sessions. It reads one Google Doc per tab in Drive `nixwoods (1)/00-OS`:

**`NW-OS-HANDOFF-<YYYYMMDD>-viral-reel-to-social-v<N>`**: v1 was written 8 Dec 2026 with 87 rows.

## Standing rule (owner, 8 Dec 2026)

Every time this tab finishes something (a reel, video, image, carousel, Story or ad creative, approved or
not), add it to a **new version of the doc the same day**:

1. Upload the master to Shopify Files (`fileCreate`, contentType `FILE` for mp4s from a raw GitHub URL pinned
   to a commit; `IMAGE` for covers and feed images). Name it `NW-CONTENT-…` or `NW-ADS-…`. Masters only:
   1080×1920 for reels and Stories, 1080×1350 or 1080×1440 for feed. Never a 720p copy or an ad-account
   rendition. Take the URL Shopify returns (a name clash gets a `_<uuid>` suffix). If Shopify is unreachable,
   use Drive `nixwoods (1)/30-Creative/produced/<product>/`.
   - Limits found 8 Dec: generic files max 20 MB. The store's video quota (250) is full, so a master over 20 MB
     is linked as its raw GitHub URL pinned to a commit.
2. Add the row to `rows.json` and the files to `files.json`, with these fields:
   - id, type, length and ratio, Shopify handle;
   - REAL, AI or mixed;
   - status: APPROVED / OWNER OK NEEDED / AD ONLY / DO NOT POST;
   - caption: no price, at most 5 hashtags, plus an AI line when the row is AI;
   - notes: any price or number on screen with the date it was checked live, the music source, and what must
     not change.
3. Mark any version it replaces **DO NOT POST** and say why in the notes.
4. Run `python3 build_doc.py`. Create the next version (vN+1) in `00-OS` with the Drive connector (HTML upload
   converts to a Doc). Read it back. Retitle the old doc `… (SUPERSEDED, use vN+1)`.
5. Keep only one current doc for this tab.

Statuses follow the owner's rules:
- A stale on-screen price → DO NOT POST until it is re-cut.
- Posted → APPROVED, with "re-post only after 30 days".
- Ad cuts → AD ONLY (.com only, no Meta ad without the owner's yes).
- APPROVAL-QUEUE rows still waiting → OWNER OK NEEDED.

`out/` is generated and ignored.
