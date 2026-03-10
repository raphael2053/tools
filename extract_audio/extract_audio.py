#!/usr/bin/env python3
"""Extract audio from a video file using ffmpeg."""

import argparse
import subprocess
import sys
import shutil
from pathlib import Path

SUPPORTED_VIDEO_FORMATS = {".mp4", ".mkv", ".avi", ".mov", ".webm", ".flv", ".wmv", ".m4v"}
AUDIO_FORMATS = {"mp3", "aac", "wav", "flac", "ogg", "m4a", "opus"}


def extract_audio(
    input_path: str,
    output_path: str,
    audio_format: str = "mp3",
    bitrate: str | None = None,
) -> None:
    """
    Extract audio from a video file.

    Args:
        input_path: Path to the input video.
        output_path: Path for the output audio file.
        audio_format: Target audio format (mp3, aac, wav, flac, ogg, m4a, opus).
        bitrate: Audio bitrate, e.g. '192k', '320k'. None keeps the original.
    """
    cmd = [
        "ffmpeg",
        "-i", input_path,
        "-vn",  # no video
    ]

    if audio_format == "wav":
        cmd += ["-c:a", "pcm_s16le"]
    elif audio_format == "flac":
        cmd += ["-c:a", "flac"]
    elif audio_format == "mp3":
        cmd += ["-c:a", "libmp3lame"]
    elif audio_format in ("aac", "m4a"):
        cmd += ["-c:a", "aac"]
    elif audio_format == "ogg":
        cmd += ["-c:a", "libvorbis"]
    elif audio_format == "opus":
        cmd += ["-c:a", "libopus"]
    else:
        cmd += ["-c:a", "copy"]

    if bitrate:
        cmd += ["-b:a", bitrate]

    cmd += ["-y", output_path]

    print(f"Running: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)
    print(f"Saved audio to: {output_path}")


def main() -> None:
    if not shutil.which("ffmpeg"):
        print("Error: ffmpeg must be installed and on PATH.", file=sys.stderr)
        sys.exit(1)

    parser = argparse.ArgumentParser(description="Extract audio from a video file.")
    parser.add_argument("input", help="Path to the input video file")
    parser.add_argument("-o", "--output", help="Output audio file path (default: <input>.<format>)")
    parser.add_argument(
        "-f", "--format", default="mp3", choices=sorted(AUDIO_FORMATS),
        help="Output audio format (default: mp3)",
    )
    parser.add_argument(
        "-b", "--bitrate", default=None,
        help="Audio bitrate, e.g. 192k, 320k (default: codec default)",
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    if input_path.suffix.lower() not in SUPPORTED_VIDEO_FORMATS:
        print(
            f"Error: unsupported video format '{input_path.suffix}'. "
            f"Supported: {', '.join(sorted(SUPPORTED_VIDEO_FORMATS))}",
            file=sys.stderr,
        )
        sys.exit(1)

    output_ext = "m4a" if args.format == "m4a" else args.format
    output = args.output or str(input_path.with_suffix(f".{output_ext}"))

    extract_audio(
        input_path=str(input_path),
        output_path=output,
        audio_format=args.format,
        bitrate=args.bitrate,
    )


if __name__ == "__main__":
    main()
