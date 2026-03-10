# reduce_image_resolution

A Python script that reduces image resolution proportionally while preserving the aspect ratio, structure, and content of the image (e.g. 3440×1440 → 1720×720). It uses [Pillow](https://python-pillow.org/) with LANCZOS resampling for high-quality downscaling.

| Flag | Example | Effect |
|---|---|---|
| `-s` / `--scale-factor` | `-s 0.5` | Half the original resolution |
| `-W` / `--width` | `-W 1720` | Set width to 1720 px, auto-scale height |
| `-H` / `--height` | `-H 720` | Set height to 720 px, auto-scale width |

## Prerequisites

- Python 3.10+
- [Pillow](https://python-pillow.org/)

```bash
pip install Pillow
```

## Usage

```bash
# Scale to half resolution (e.g. 3440x1440 -> 1720x720)
python reduce_image_resolution.py screenshot.png -s 0.5

# Set width to 1920, keep aspect ratio
python reduce_image_resolution.py photo.jpg -W 1920

# Set height to 720, keep aspect ratio
python reduce_image_resolution.py photo.jpg -H 720

# Explicit output path and quality
python reduce_image_resolution.py photo.jpg -s 0.25 -o thumb.jpg -q 90
```

By default the output file is saved as `<input>_reduced.<ext>` in the same directory as the input.

## Options

```
positional arguments:
  input                 Path to the input image file

options:
  -o, --output          Path for the output file (default: <input>_reduced.<ext>)
  -W, --width           Target width in pixels (height auto-scales)
  -H, --height          Target height in pixels (width auto-scales)
  -s, --scale-factor    Scale factor, e.g. 0.5 for half resolution
  -q, --quality         Output quality for lossy formats, 1-100 (default: 95)
```

## Supported Formats

`.jpg`, `.jpeg`, `.png`, `.bmp`, `.tiff`, `.tif`, `.webp`

## How It Works

1. The original image dimensions are read via Pillow.
2. New dimensions are computed from the chosen flag, keeping the aspect ratio intact.
3. The image is resized using **LANCZOS** resampling (highest quality downscale filter).
4. EXIF metadata is preserved when present.
5. The result is saved at the specified quality level (default 95).
