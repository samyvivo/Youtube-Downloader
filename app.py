import sys
import shutil
import yt_dlp


def ffmpeg_available():
    """Check if ffmpeg is on PATH."""
    return shutil.which('ffmpeg') is not None


def fetch_info(url):
    """Extract video metadata without downloading."""
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'skip_download': True,
        'noplaylist': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        return ydl.extract_info(url, download=False)


def human_size(num_bytes):
    if not num_bytes:
        return "N/A"
    for unit in ["B", "KB", "MB", "GB"]:
        if num_bytes < 1024:
            return f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} TB"


def print_formats(info):
    """Print all downloadable formats in a table."""
    formats = info.get('formats', [])
    formats = [
        f for f in formats
        if f.get('ext') != 'mhtml'
        and ((f.get('vcodec') or 'none') != 'none'
             or (f.get('acodec') or 'none') != 'none')
    ]

    if not formats:
        print("No downloadable formats found.")
        return []

    print(f"\nAvailable formats for: {info.get('title')}\n")
    header = (
        f"{'ID':<8} {'EXT':<6} {'RESOLUTION':<12} "
        f"{'FPS':<5} {'VCODEC':<12} {'ACODEC':<12} {'SIZE':<10} {'NOTE':<15}"
    )
    print(header)
    print("-" * len(header))

    for f in formats:
        fmt_id = f.get('format_id', 'N/A')
        ext = f.get('ext', 'N/A')

        if f.get('resolution'):
            resolution = f['resolution']
        elif f.get('height'):
            resolution = f"{f.get('width', '?')}x{f['height']}"
        else:
            resolution = 'audio only'

        fps = f.get('fps')
        fps = str(int(fps)) if fps else ''

        vcodec = (f.get('vcodec') or 'none').split('.')[0]
        acodec = (f.get('acodec') or 'none').split('.')[0]
        size = human_size(f.get('filesize') or f.get('filesize_approx'))
        note = f.get('format_note', '') or ''

        print(
            f"{fmt_id:<8} {ext:<6} {resolution:<12} "
            f"{fps:<5} {vcodec:<12} {acodec:<12} {size:<10} {note:<15}"
        )

    print()
    return formats


def build_format_string(chosen):
    """
    Return (format_string, expected_container).
    - For MP4 video-only, prefer m4a audio so the merge stays .mp4.
    - For WebM/VP9 video-only, use natural WebM pairing.
    """
    fmt_id = chosen['format_id']
    vcodec = chosen.get('vcodec') or 'none'
    acodec = chosen.get('acodec') or 'none'
    ext = chosen.get('ext')

    # Audio-only stream
    if vcodec == 'none':
        return fmt_id, ext

    # Single file with both video + audio
    if acodec != 'none':
        return fmt_id, ext

    # Video-only - needs merging
    if ext == 'mp4':
        # Prefer m4a audio -> final file stays .mp4
        return f"{fmt_id}+bestaudio[ext=m4a]/bestaudio/best", 'mp4'
    else:
        # webm/vp9/av1-in-webm -> naturally merges into .webm with opus
        return f"{fmt_id}+bestaudio/best", ext


def download_video(url):
    print("Fetching available formats, please wait...")
    try:
        info = fetch_info(url)
    except Exception as e:
        print(f"Failed to fetch video info: {e}")
        return

    # Playlist guard
    if 'entries' in info and info.get('entries'):
        print("This URL points to a playlist. Please provide a single video URL.")
        return

    formats = print_formats(info)
    if not formats:
        return

    valid_ids = {f.get('format_id') for f in formats}

    # Get user choice
    while True:
        choice = input("Enter the format ID to download (or 'q' to quit): ").strip()
        if choice.lower() == 'q':
            print("Cancelled.")
            return
        if choice in valid_ids:
            break
        print(f"'{choice}' is not a valid format ID. Please try again.")

    chosen = next(f for f in formats if f.get('format_id') == choice)
    format_str, expected_container = build_format_string(chosen)

    # FFmpeg check (only needed when merging separate streams)
    needs_merge = '+' in format_str
    if needs_merge and not ffmpeg_available():
        print("\nERROR: This format requires merging separate video and audio")
        print("streams, but FFmpeg was not found on your system PATH.")
        print("\nFix it with one of these:")
        print("  winget install ffmpeg")
        print("  choco install ffmpeg")
        print("Or pick a format whose ACODEC column is not 'none'.")
        return

    ydl_opts = {
        'format': format_str,
        'outtmpl': '%(title)s.%(ext)s',
        'noplaylist': True,
    }

    print(f"\nDownloading with format: {format_str}")
    if expected_container:
        print(f"Expected output container: .{expected_container}")
    if needs_merge:
        print("(Video + audio will be merged using FFmpeg)")
    print()

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nDownload completed!")
    except Exception as e:
        print(f"\nDownload failed: {e}")


if __name__ == "__main__":
    url = input("Enter link: ").strip()
    if not url:
        print("No URL provided.")
        sys.exit(1)
    try:
        download_video(url)
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        sys.exit(1)