---
type: tool
name: "Reclaim"
category: "Rust Apps & GUI"
category_id: "rust-apps-gui"
tool_type: "app"
url: "https://github.com/sudo-py-dev/reclaim"
repo: "sudo-py-dev/reclaim"
status: "reviewed"
description: "Free open-source Rust desktop app that recovers deleted files from drives and disk images with read-only scanning."
tags:
  - "tool"
  - "category/rust-apps-gui"
  - "rust"
  - "file-recovery"
  - "desktop-app"
  - "data-recovery"
  - "slint"
  - "cross-platform"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Reclaim

> [!summary] Reclaim is a free, open-source desktop app written in Rust that recovers deleted photos, documents and other files from drives and disk images, with read-only scanning on Windows, macOS and Linux.

## What it does
- Scans the free (unallocated) space of NTFS, FAT12/16/32, exFAT, ext2/3/4 and HFS+ volumes, skipping files that still exist, and also lists deleted files the filesystem still has records for with their original names.
- Shows results while the scan runs, so you can search, filter by category (photos, documents and more), preview pictures, and recover files before the scan finishes.
- Recognizes many formats by content, including JPEG, PNG, PDF, Office documents, ZIP/7z/RAR5 archives, executables, MP4/MKV/WAV media and SQLite databases.
- Includes a Quick Drive Check with SMART/NVMe health readings, an MBR/GPT partition-table inspector and a sector (hex) viewer that can compare two raw images byte by byte.
- Never writes to the scanned drive; it only writes the files you choose into a folder you pick and warns you if that folder is on the drive being scanned.
- Built with the Slint UI toolkit, translated into 10 languages, keyboard accessible, and self-updating with signature checks.

## Best for
- Recovering accidentally deleted files from SD cards, camera cards, USB sticks and external hard drives.
- Running a portable recovery tool from a USB stick when the lost files were on the computer's main drive.
- Inspecting a disk image or a suspect drive's partition table and health without risking writes.

## Quick start
Download an installer or portable ZIP from the [latest release](https://github.com/sudo-py-dev/reclaim/releases/latest) (Windows `.exe`, macOS `.pkg`, Ubuntu/Debian `.deb`).

On Ubuntu 22.04+ or Debian 12+:

```sh
sudo apt install ./reclaim_*_amd64.deb
```

Build from source (Rust toolchain pinned to 1.100.0 via `rust-toolchain.toml`):

```sh
git clone https://github.com/sudo-py-dev/reclaim.git
cd reclaim
cargo run --release --locked
```

Then choose the drive, click **Start scanning**, tick the files you want and click **Recover selected**, saving to a different drive.

## Things to know
- It is an early preview, and no recovery tool can promise every file comes back. Overwritten data cannot be recovered.
- Internal SSDs with TRIM usually make deleted data unrecoverable. APFS (current Mac internal drives), ReFS, Btrfs and XFS are not supported yet.
- Files found only by content get new names like `Image 0001.jpg`, original folders are not restored, and results are not saved when the app closes.
- Reading a whole drive needs admin rights on Windows and macOS, or polkit and UDisks2 on Linux. The macOS build is not notarized yet.
- Everything stays local; the app only contacts GitHub to check for updates. MIT licensed.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [sudo-py-dev/reclaim](https://github.com/sudo-py-dev/reclaim) · Rust · Other
- Stars: 401 · Forks: 29 · Open issues: 0
- Homepage: https://sudopydev.vercel.app/tool/reclaim
- Last push: 2026-12-10
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/sudo-py-dev/reclaim
- Site: https://sudopydev.vercel.app/tool/reclaim
- Releases: https://github.com/sudo-py-dev/reclaim/releases/latest

## Related
- Category: [[Rust Apps & GUI]]
- See also: [[OpenCode Rune]] (another native Rust desktop app in the vault)
