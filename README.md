# ⬇️ YouTube Downloader

Download YouTube videos and audio.

## Features

- Video download (multiple formats)
- Audio only (MP3)
- Playlist support
- Subtitles download
- Thumbnail extraction

## Installation

```bash
git clone https://github.com/username/youtube-downloader.git
cd youtube-downloader
pip install -r requirements.txt
```

## Usage

```bash
# Download video (best quality)
python downloader.py "https://youtube.com/watch?v=..."

# Download audio only (MP3)
python downloader.py "https://youtube.com/watch?v=..." --audio

# Download specific quality
python downloader.py "URL" --quality 720p

# Download playlist
python downloader.py "https://youtube.com/playlist?list=..." --playlist

# List available formats
python downloader.py "URL" --list-formats

# Download subtitles
python downloader.py "URL" --subtitles en
```

## Options

```
--audio        Download audio only (MP3)
--quality      Video quality (360p, 480p, 720p, 1080p)
--playlist     Download entire playlist
--list-formats Show available formats
--subtitles    Download subtitles (language code)
--thumbnail    Download thumbnail
--output       Output directory
```
