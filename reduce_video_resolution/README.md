# reduce_video_resolution

A Python script that decreases the resolution of a given `.mp4` format video. It uses `ffmpeg` under the hood and supports three ways to specify the target resolution:

| Flag | Example | Effect |
|---|---|---|
| `-s` / `--scale-factor` | `-s 0.5` | Half the original resolution |
| `-W` / `--width` | `-W 640` | Set width to 640 px, auto-scale height |
| `-H` / `--height` | `-H 480` | Set height to 480 px, auto-scale width |

## Prerequisites

- Python 3.10+
- `ffmpeg` and `ffprobe` installed and on your `PATH`

```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt install ffmpeg
```

## Usage

```bash
# Scale to half resolution
python reduce_video_resolution.py video.mp4 -s 0.5

# Set width to 1280, keep aspect ratio
python reduce_video_resolution.py video.mp4 -W 1280

# Set height to 720, keep aspect ratio
python reduce_video_resolution.py video.mp4 -H 720

# Specify both width and height
python reduce_video_resolution.py video.mp4 -W 1280 -H 720

# Explicit output path
python reduce_video_resolution.py video.mp4 -s 0.25 -o small_video.mp4
```

By default the output file is saved as `<input>_reduced.mp4` in the same directory as the input.

## Options

```
positional arguments:
  input                 Path to the input .mp4 file

options:
  -o, --output          Path for the output file (default: <input>_reduced.mp4)
  -W, --width           Target width in pixels (height auto-scales)
  -H, --height          Target height in pixels (width auto-scales)
  -s, --scale-factor    Scale factor, e.g. 0.5 for half resolution
                        (overrides width/height)
```

## How It Works

1. If `--scale-factor` is provided, the script probes the original resolution with `ffprobe` and computes the target dimensions.
2. Dimensions are rounded down to even numbers (required by most video codecs).
3. The video is re-encoded with `libx264` (CRF 23, medium preset) while the audio stream is copied as-is.
