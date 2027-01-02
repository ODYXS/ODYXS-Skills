---
name: odyxs-brag-video
description: >
  Writes a 15-30 second shot list for a product launch or promo video (hook, live UI, feature, call
  to action) with timestamps, aspect ratios, on-screen text limits and sound cues for odyxs-sound. Use before making a promo, launch or /brag video, and for "vidéo promo", "vidéo de
  lancement", "teaser".
metadata:
  author: ODYXS
  version: "2.0"
license: MIT
---

# Brag video brief

Read the product's code and copy first. Output a brief; do not render.

## Before writing
Ask nothing you can find: get the product name, the real screens and the real numbers from the repo. Ask only for the target platform if it is not implied (it decides the aspect ratio).

## Structure
Hook 2-3 s, live UI demo, one or two features or stats, CTA 2-4 s. Total 15-30 s.

## Rules
- [ ] **MUST** State the format: 16:9 (1920x1080) for landscape, 9:16 (1080x1920) for stories/reels/TikTok, 1:1 if asked. For 9:16 keep text and key UI inside the central safe area (about 10% margin top and bottom).
- [ ] **MUST** Table `# | Start | End | Picture | On-screen text | Sound cue`, times adding up with no gap.
- [ ] **MUST** Text holds about 0.3 s per word (0.8 s minimum); at most 7 words on screen.
- [ ] **MUST** At least one shot of the real UI, captured at the size that suits the format (phone 390x844 for 9:16, desktop 1440x900 for 16:9), in the theme that reads best.
- [ ] **MUST** Only true claims and real numbers from the project. No personal data, emails or account names in captures.
- [ ] **MUST** Sound cues name the event and its time (`0:04.20 click on button`), so `odyxs-sound` (sfx) can place them; music mood goes to `odyxs-sound` (soundtrack).

## Capture direction
<!-- Adapted from the demo-video skill, Copyright (c) 2026 Suraj Shetty, MIT: see NOTICE.md -->
Write these into the shot list when the video is a screen capture.
- [ ] Zoom once per shot, then hold through the action. Frame a stable region; do not pan after the cursor.
- [ ] Keep enough of the surrounding UI to read as the real app. End on a zoom out and a short hold, not a hard cut.
- [ ] Capture one step per frame (screenshots), not real-time screen recording, so playback is a true 60fps.
- [ ] Record against throwaway data created for the take and deleted after it.

## Then
Hand to the video tool in use (`/brag`, HyperFrames, Remotion). Check the finished audio with `odyxs-testing`.
