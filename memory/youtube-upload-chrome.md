---
name: youtube-upload-chrome
description: How I upload long videos to WhatIfVille via Claude in Chrome (YouTube Studio); owner lets me decide publish time
metadata:
  type: reference
---
Works since 2026-12-21. Claude in Chrome extension is in Chrome **Profile 3**. Start Claude Code with `claude --chrome`.
- The owner must pick the mp4 in "Select files", because file_upload allows ≤10 MB. Thumbnails: convert to 1280x720 JPG (~0.3 MB) and upload through the hidden file inputs.
- Thumbnail → Experiments → A/B test → "Thumbnail only" gives 3 slots; YouTube picks the winner in about 2 weeks.
- Channel default tags already fill most of the 500-character limit, so delete generic ones before adding the film's tags.
- Settings: not for kids, no paid promo, AI use = No, end screen "1 video, 1 subscribe".
- Schedule time: typing into the time field fails; choose from the listbox with find + scroll_to. The time zone is local GMT+4.
- Default slot: 22:00 Baku (same slot as the earlier uploads). Owner said "nə ən yaxşıdırsa, hər şeyi sənə buraxdım" → I choose the time. See [[buffer-api]] and [[channel-name]].
- End screen: the template starts at the last 20 s; set both elements to the last ~8 s and drag the video box off the characters. If the extension is not connected, open Chrome with --profile-directory="Profile 3".
- Replacing a thumbnail that has an A/B test: Save fails while any test exists (running, stopped or not started). Test menu → View test report → (running: Set this option → Stop) → New test → Continue (deletes it) → close the window → upload into the file input → Save, wait for "Changes saved" before leaving.
- 2026-12-27: end screen -> "Import from latest video" copies the last-8-s layout at once; only check that the video box is off the characters. The start time CAN be typed there. The owner picks the mp4 in tabs I opened at .../videos/upload?d=ud. If checks still run, Schedule shows "We're still checking": press Got it, otherwise the video stays a draft.
- 2026-12-28 tags: Backspace in the tag field turns the last chip into text, then deletes letter by letter (chip length + 1 presses); the experiment thumbnails have their own file inputs (find "file-input").
- 2027-01-02: two Chrome profiles can be connected at once; the other one is IFJitsu, so always check that the Studio page shows channel UC_xu2znsq6bMu4XTtijAuuw. Default tags: "Delete all" button in the tag box, then type the film's tags with commas. Description: focus the box, document.execCommand('insertText').
