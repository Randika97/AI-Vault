---
type: tool
name: "yt-dlp"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/yt-dlp/yt-dlp"
repo: "yt-dlp/yt-dlp"
status: "reviewed"
description: "Feature-rich command-line audio and video downloader supporting thousands of sites, forked from youtube-dl."
tags:
  - "tool"
  - "category/dev-tools"
  - "cli"
  - "downloader"
  - "video"
  - "audio"
  - "youtube"
  - "python"
  - "ffmpeg"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# yt-dlp

> [!summary] yt-dlp is a feature-rich command-line audio and video downloader that supports thousands of sites, forked from youtube-dl via the inactive youtube-dlc.

## What it does
- You run `yt-dlp [OPTIONS] URL` to download videos, playlists or whole channels from YouTube and thousands of other supported sites.
- A powerful format selector picks exactly which streams to fetch, for example `-f "bv*+ba/b"` for best video plus best audio, or limits by height, size, codec or protocol; `-F` lists the available formats.
- Preset aliases make common jobs one flag: `-t mp3`, `-t aac`, `-t mp4`, `-t mkv`, and `-t sleep` to add polite delays between requests.
- Post-processing (with FFmpeg) handles audio extraction (`-x`), embedding subtitles, metadata, thumbnails and chapters, and SponsorBlock can mark or remove sponsor segments.
- Output templates (`-o`) and paths (`-P`) organise files by uploader, playlist, season and so on, and `--download-archive` skips videos you have already downloaded.
- It supports cookies from your browser (`--cookies-from-browser`), plugins, a Python embedding API, and a self-updater with `stable`, `nightly` and `master` channels (`yt-dlp -U`).

## Best for
- Archiving your own uploads, lectures or playlists for offline viewing.
- Extracting audio from podcasts or talks for transcription and AI pipelines.
- Feeding video or subtitle data into research, summarisation or content-automation workflows.

## Quick start
Download a release binary (for example `yt-dlp.exe` on Windows or `yt-dlp_macos` on macOS) from the releases page, or install with pip:

```bash
python -m pip install -U "yt-dlp[default]"
```

First runs:

```bash
yt-dlp "https://www.youtube.com/watch?v=VIDEO_ID"
yt-dlp -F "URL"                 # list available formats
yt-dlp -f "bv*+ba/b" "URL"      # best video + best audio, merged
yt-dlp -t mp3 "URL"             # audio only, as MP3
yt-dlp -U                       # update a release binary
```

## Things to know
- Only download content you have the right to download, and respect each site's terms of service and copyright law; the tool itself does not grant any rights to the media.
- Requires Python 3.11+ when run from source or pip. FFmpeg and ffprobe are strongly recommended (needed for merging video and audio and for post-processing); use the FFmpeg binary, not the Python package of the same name.
- Full YouTube support needs `yt-dlp-ejs` plus a JavaScript runtime such as Deno (recommended), Node.js, Bun or QuickJS.
- The `stable` channel can be stale because sites change often; the maintainers recommend the `nightly` channel for regular users and ask you to try it before reporting bugs.
- The code is released under the Unlicense (public domain), but the PyInstaller-bundled executables include GPLv3+ code, so those binaries are GPLv3+ as a combined work.
- Very actively maintained. Written in Python.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) · Python · Unlicense
- Stars: 218,012 · Forks: 19,343 · Open issues: 2,745
- Homepage: https://discord.gg/H5MNcFW63r
- Topics: cli, downloader, python, sponsorblock, youtube-dl, youtube-downloader, yt-dlp
- Last push: 2026-12-22
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/yt-dlp/yt-dlp
- PyPI: https://pypi.org/project/yt-dlp
- Docs/Wiki: https://github.com/yt-dlp/yt-dlp/wiki
- Supported sites: https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md

## Related
- Category: [[Developer Tools & CLIs]]
- See also: [[FFmpeg Skill]] (process downloaded media with correct FFmpeg commands)
- See also: [[Invidious]] (alternative YouTube front-end)
- See also: [[YouTube Automation Agent]] (YouTube content workflows)
