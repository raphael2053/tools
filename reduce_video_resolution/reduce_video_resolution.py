#!/usr/bin/env python3
"""Reduce the resolution of an MP4 video using ffmpeg."""

import argparse
import subprocess
import sys
import shutil


def get_video_resolution(input_path: str) -> tuple[int, int]:
    """Return (width, height) of the input video."""
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-select_streams", "v:0",
            "-show_entries", "stream=width,height",
            "-of", "csv=p=0:s=x",
            input_path,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    w, h = result.stdout.strip().split("x")
    return int(w), int(h)


def reduce_resolution(
    input_path: str,
    output_path: str,
    width: int | None = None,
    height: int | None = None,
    scale_factor: float | None = None,
) -> None:
    """
    Reduce video resolution.

    Specify either:
      - width and/or height (the other auto-scales to keep aspect ratio), or
      - scale_factor (e.g. 0.5 for half resolution).
    """
    if scale_factor is not None:
        orig_w, orig_h = get_video_resolution(input_path)
        width = int(orig_w * scale_factor)
        height = int(orig_h * scale_factor)

    # Ensure dimensions are divisible by 2 (required by most codecs)
    if width is not None:
        width = width if width % 2 == 0 else width - 1
    if height is not None:
        height = height if height % 2 == 0 else height - 1

    if width and height:
        scale_filter = f"scale={width}:{height}"
    elif width:
        scale_filter = f"scale={width}:-2"
    elif height:
        scale_filter = f"scale=-2:{height}"
    else:
        print("Error: specify --width/--height or --scale-factor.", file=sys.stderr)
        sys.exit(1)

    cmd = [
        "ffmpeg",
        "-i", input_path,
        "-vf", scale_filter,
        "-c:v", "libx264",
        "-crf", "23",
        "-preset", "medium",
        "-c:a", "copy",
        "-y",
        output_path,
    ]

    print(f"Running: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)
    print(f"Saved reduced-resolution video to: {output_path}")


def main() -> None:
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("Error: ffmpeg and ffprobe must be installed and on PATH.", file=sys.stderr)
        sys.exit(1)

    parser = argparse.ArgumentParser(description="Reduce the resolution of an MP4 video.")
    parser.add_argument("input", help="Path to the input .mp4 file")
    parser.add_argument("-o", "--output", help="Path for the output file (default: <input>_reduced.mp4)")
    parser.add_argument("-W", "--width", type=int, help="Target width in pixels (height auto-scales)")
    parser.add_argument("-H", "--height", type=int, help="Target height in pixels (width auto-scales)")
    parser.add_argument(
        "-s", "--scale-factor", type=float,
        help="Scale factor, e.g. 0.5 for half resolution (overrides width/height)",
    )
    args = parser.parse_args()

    if not args.input.lower().endswith(".mp4"):
        print("Error: input file must be .mp4 format.", file=sys.stderr)
        sys.exit(1)

    output = args.output or args.input.rsplit(".", 1)[0] + "_reduced.mp4"

    reduce_resolution(
        input_path=args.input,
        output_path=output,
        width=args.width,
        height=args.height,
        scale_factor=args.scale_factor,
    )


if __name__ == "__main__":
    main()
