#!/usr/bin/env python3
"""Reduce the resolution of an image proportionally, preserving aspect ratio and content."""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow is required. Install it with: pip install Pillow", file=sys.stderr)
    sys.exit(1)

SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif", ".webp"}


def reduce_image(
    input_path: str,
    output_path: str,
    scale_factor: float | None = None,
    width: int | None = None,
    height: int | None = None,
    quality: int = 95,
) -> None:
    """
    Reduce image resolution proportionally.

    Specify one of:
      - scale_factor: e.g. 0.5 for half resolution
      - width: target width (height computed to keep aspect ratio)
      - height: target height (width computed to keep aspect ratio)

    Uses LANCZOS resampling for the highest quality downscale.
    """
    img = Image.open(input_path)
    orig_w, orig_h = img.size
    print(f"Original size: {orig_w} x {orig_h}")

    if scale_factor is not None:
        new_w = int(orig_w * scale_factor)
        new_h = int(orig_h * scale_factor)
    elif width is not None:
        new_w = width
        new_h = int(orig_h * (width / orig_w))
    elif height is not None:
        new_h = height
        new_w = int(orig_w * (height / orig_h))
    else:
        print("Error: specify --scale-factor, --width, or --height.", file=sys.stderr)
        sys.exit(1)

    if new_w < 1 or new_h < 1:
        print("Error: resulting dimensions are too small.", file=sys.stderr)
        sys.exit(1)

    resized = img.resize((new_w, new_h), Image.LANCZOS)
    print(f"Reduced size:  {new_w} x {new_h}")

    # Preserve EXIF data if present
    exif = img.info.get("exif")
    save_kwargs: dict = {"quality": quality}
    if exif:
        save_kwargs["exif"] = exif

    resized.save(output_path, **save_kwargs)
    print(f"Saved to: {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Reduce image resolution proportionally while preserving aspect ratio and content."
    )
    parser.add_argument("input", help="Path to the input image file")
    parser.add_argument("-o", "--output", help="Output file path (default: <input>_reduced.<ext>)")
    parser.add_argument("-W", "--width", type=int, help="Target width in pixels (height auto-scales)")
    parser.add_argument("-H", "--height", type=int, help="Target height in pixels (width auto-scales)")
    parser.add_argument(
        "-s", "--scale-factor", type=float,
        help="Scale factor, e.g. 0.5 for half resolution (overrides width/height)",
    )
    parser.add_argument(
        "-q", "--quality", type=int, default=95,
        help="Output quality for lossy formats, 1-100 (default: 95)",
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    if input_path.suffix.lower() not in SUPPORTED_FORMATS:
        print(
            f"Error: unsupported format '{input_path.suffix}'. "
            f"Supported: {', '.join(sorted(SUPPORTED_FORMATS))}",
            file=sys.stderr,
        )
        sys.exit(1)

    if args.output:
        output_path = args.output
    else:
        output_path = str(input_path.with_stem(input_path.stem + "_reduced"))

    reduce_image(
        input_path=str(input_path),
        output_path=output_path,
        scale_factor=args.scale_factor,
        width=args.width,
        height=args.height,
        quality=args.quality,
    )


if __name__ == "__main__":
    main()
