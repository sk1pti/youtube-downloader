#!/usr/bin/env python3
"""YouTube Downloader - Download videos and audio from YouTube."""

import yt_dlp
import argparse
import os

def download_video(url: str, audio_only: bool = False, quality: str = "best",
                   playlist: bool = False, list_formats: bool = False,
                   subtitles: str = None, thumbnail: bool = False,
                   output: str = None):
    """Download YouTube video or playlist."""
    
    ydl_opts = {}
    
    if list_formats:
        ydl_opts = {"quiet": True}
    elif audio_only:
        ydl_opts = {
            "format": "bestaudio/best",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
            "outtmpl": os.path.join(output or ".", "%(title)s.%(ext)s") if output else "%(title)s.%(ext)s",
        }
    elif quality != "best":
        quality_map = {
            "360p": "bestvideo[height<=360]+bestaudio/best",
            "480p": "bestvideo[height<=480]+bestaudio/best",
            "720p": "bestvideo[height<=720]+bestaudio/best",
            "1080p": "bestvideo[height<=1080]+bestaudio/best",
        }
        ydl_opts = {
            "format": quality_map.get(quality, "best"),
            "outtmpl": os.path.join(output or ".", "%(title)s.%(ext)s") if output else "%(title)s.%(ext)s",
        }
    else:
        ydl_opts = {
            "format": "best",
            "outtmpl": os.path.join(output or ".", "%(title)s.%(ext)s") if output else "%(title)s.%(ext)s",
        }
    
    if subtitles:
        ydl_opts["writesubtitles"] = True
        ydl_opts["subtitleslangs"] = [subtitles]
        ydl_opts["outtmpl"] = os.path.join(output or ".", "%(title)s.%(ext)s") if output else "%(title)s.%(ext)s"
    
    if thumbnail:
        ydl_opts["writethumbnail"] = True
    
    if playlist:
        ydl_opts["playlist"] = True
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        if list_formats:
            ydl.download([url])
        else:
            ydl.download([url])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="YouTube Downloader")
    parser.add_argument("url", help="YouTube URL")
    parser.add_argument("--audio", action="store_true", help="Download audio only (MP3)")
    parser.add_argument("--quality", choices=["360p", "480p", "720p", "1080p"], help="Video quality")
    parser.add_argument("--playlist", action="store_true", help="Download playlist")
    parser.add_argument("--list-formats", action="store_true", help="List available formats")
    parser.add_argument("--subtitles", metavar="LANG", help="Download subtitles (e.g., en, ru)")
    parser.add_argument("--thumbnail", action="store_true", help="Download thumbnail")
    parser.add_argument("--output", "-o", help="Output directory")
    
    args = parser.parse_args()
    
    try:
        download_video(args.url, args.audio, args.quality, args.playlist,
                      args.list_formats, args.subtitles, args.thumbnail, args.output)
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Make sure ffmpeg is installed for audio extraction")
