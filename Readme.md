
# YouTube Downloader 🎬

A simple, interactive command-line YouTube downloader built with Python . It lists every available format
(video + audio + codecs + sizes) and lets **you** pick exactly what to download.

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

---

## ✨ Features

- 🎛️ **Interactive format picker** — see every available resolution, codec, and file size before downloading.
- 🎞️ **Smart container selection** — MP4 video is paired with `m4a` audio so the final file stays **`.mp4`** (no surprise `.webm` outputs).
- 🔊 **Audio-only downloads** — pick a music format to extract audio (`.m4a` / `.webm`).
- 🎵 **Automatic merging** — video-only streams are merged with the best audio track using FFmpeg.
- 🛡️ **Upfront checks** — verifies FFmpeg is installed **before** starting, with a clear error message if it's missing.
- 🔗 **Playlist-safe** — `&list=...` in a YouTube URL is ignored, only the single video is downloaded.
- 🧹 **Clean errors** — handles bad URLs, interrupts, and download failures gracefully.

---

## 📦 Prerequisites

| Requirement                                    | Why                                   | How to install                                 |
| ---------------------------------------------- | ------------------------------------- | ---------------------------------------------- |
| **Python 3.9+**                          | Runs the script                       | [python.org](https://www.python.org/downloads/) |
| **FFmpeg** (binary)                      | Merges separate video + audio streams | See below ⬇️                                 |
| **JavaScript runtime** *(recommended)* | Enables full format list on YouTube   | See below ⬇️                                 |

### Install FFmpeg

FFmpeg is **not** a pip package — you need the actual binary on your `PATH`.

```powershell
# Windows
winget install ffmpeg
# or
choco install ffmpeg
# or
scoop install ffmpeg
```

```bash
# macOS
brew install ffmpeg
```

```bash
# Linux
sudo apt install ffmpeg
```

Verify it works:

```bash
ffmpeg -version
```

### Install a JavaScript runtime (recommended)

Newer `yt-dlp` versions use a JS runtime to solve YouTube's signature challenges.
Without one, **some formats may be missing** from the list.

```powershell
# Deno (yt-dlp's default choice)
winget install DenoLand.Deno

# or Node.js
winget install OpenJS.NodeJS.LTS
```

---

## 🚀 Installation

```bash
# 1. Clone the repo
git clone https://github.com/samyvivo/Youtube-Downloader.git
cd Youtube-Downloader

# 2. Create a virtual environment
python -m venv venv

# 3. Activate it
#    Windows PowerShell:
.\venv\Scripts\Activate.ps1
#    macOS / Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt
```

---

## 🎮 Usage

```bash
python downloader.py
```

**Example session:**

```
Enter link: https://www.youtube.com/watch?v=dQw4w9WgXcQ

Fetching available formats, please wait...

Available formats for: Rick Astley - Never Gonna Give You Up

ID       EXT    RESOLUTION   FPS   VCODEC       ACODEC       SIZE       NOTE
---------------------------------------------------------------------------------
140      m4a    audio only         none         mp4a         3.1 MB     medium
251      webm   audio only         none         opus         3.1 MB     medium
18       mp4    640x360      30    avc1         mp4a         9.8 MB     360p
137      mp4    1920x1080    25    avc1         none         50.2 MB    1080p
248      webm   1920x1080    25    vp9          none         48.9 MB    1080p

Enter the format ID to download (or 'q' to quit): 137

Downloading with format: 137+bestaudio[ext=m4a]/bestaudio/best
Expected output container: .mp4
(Video + audio will be merged using FFmpeg)

Download completed!
```

The final file is saved in the current directory using the video title as
the filename (e.g., `Rick Astley - Never Gonna Give You Up.mp4`).

### Choosing a format

| Column         | What to look for                                                         |
| -------------- | ------------------------------------------------------------------------ |
| `RESOLUTION` | Target quality (`1920x1080` = 1080p)                                   |
| `VCODEC`     | `avc1` (H.264) = most compatible · `vp9` / `av01` = smaller files |
| `ACODEC`     | `none` = video-only (will be merged) · `mp4a` = AAC audio           |
| `SIZE`       | Approximate file size                                                    |

💡 **Tip:** For the widest device compatibility, pick an `avc1` (H.264) + `mp4a` format.
For the smallest file at the same quality, pick `av01` (AV1).

---

## 📁 Project structure

```
youtube-downloader/
├── downloader.py         # Main script
├── requirements.txt      # Python dependencies
├── README.md             # This file
├── LICENSE               # MIT license
└── downloads/            # (optional) output folder
```

---

## 🔧 Troubleshooting

### `Requested format is not available`

The format you asked for doesn't exist for this video. **Update `yt-dlp`** —
YouTube changes its backend frequently:

```bash
pip install --upgrade yt-dlp
```

### `ffmpeg is not installed`

Install FFmpeg (see [Prerequisites](#-prerequisites)) and **restart your terminal**
so it picks up the updated `PATH`.

### `No supported JavaScript runtime could be found`

Install Deno or Node.js (see [Prerequisites](#-prerequisites)). Some formats
won't appear in the list without one.

### Output is `.webm` instead of `.mp4`

This happens when a video-only stream is paired with Opus audio. The script
avoids this by preferring `m4a` audio for MP4 videos — make sure you're running
the latest version of `downloader.py`.

---

## ⚖️ Legal disclaimer

This tool is provided for **personal and educational use only**.

Downloading copyrighted content from YouTube may violate YouTube's
[Terms of Service](https://www.youtube.com/t/terms) and applicable copyright
laws in your country. **Only download content you own or have explicit
permission to download** (e.g., your own uploads, Creative Commons videos,
public-domain content).

The authors of this project are **not responsible** for any misuse.

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to
discuss what you'd like to change.

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE)
file for details.

---

## 🙏 Acknowledgements

- [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) — the engine behind everything
- [`FFmpeg`](https://ffmpeg.org/) — for stream merging
- [`Deno`](https://deno.com/) — for solving YouTube's signature challenges
