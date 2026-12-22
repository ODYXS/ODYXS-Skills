---
name: brag-video-brief
description: >
  Writes a 15-30 second shot list for a product launch video (hook, live UI,
  feature, call to action) with timestamps, on-screen text limits and sound cues
  for real-sound or real-sfx. Use before making a promo or launch video.
metadata:
  author: ODYXS
  version: "1.0"
license: MIT
---

# Brag video brief

Read the product's code and copy first. Output a brief; do not render.

## Structure
Hook 2-3 s, live UI demo, one or two features or stats, CTA 2-4 s. Total 15-30 s.

## Rules
- [ ] **MUST** Table `# | Start | End | Picture | On-screen text | Sound cue`, times adding up with no gap.
- [ ] **MUST** Text holds about 0.3 s per word (0.8 s minimum); at most 7 words on screen.
- [ ] **MUST** At least one shot of the real UI.
- [ ] **MUST** Only true claims and real numbers from the project. No personal data in captures.
- [ ] **MUST** Sound cues name the event and its time (`0:04.20 click on button`), so `real-sfx` can place them; music mood goes to `real-sound`.

## Then
Hand to the video tool in use (`/brag`, HyperFrames, Remotion). Check the finished audio with `earshot`.
