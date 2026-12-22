---
name: buffer-api
description: Buffer API key saved 2026-12-21 in ~/.config/buffer_key (chmod 600); works; org + WhatIfVille YouTube channel ids
metadata:
  type: reference
---
Owner gave a Buffer API key on 2026-12-21. It is stored in `~/.config/buffer_key` (chmod 600); never echo it.
The API is GraphQL at https://api.buffer.com with the header `Authorization: Bearer <key>`. Tested and it works.
- Organization "My organization": id 6b28c0ecbb2dff02dfbda69e. Query channels with `channels(input:{organizationId})`; asking for channels nested under account→organizations returns FORBIDDEN.
- Channel: WhatIfVille (youtube), id 6b28c11801be4a856c965335. This is the only channel connected.
Likely use: scheduling/posting long videos. The owner posts every finished film ([[owner-posts-all]]); the channel name is in [[channel-name]]. Ask before posting anything public.
Limitation (checked 2026-12-21): the GraphQL API has no file upload. Video assets need an AssetId from media already uploaded in the Buffer web UI. YouTube metadata has only title, privacy, category, madeForKids and notifySubscribers. A video asset takes only thumbnailOffset (a frame), so there is no custom thumbnail; set it in YouTube Studio. Uploading a long video with its own thumbnail needs YouTube Studio (Chrome) or the YouTube Data API.
