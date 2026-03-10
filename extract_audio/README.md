# extract_audio

A Python script that extracts only the audio track from a given video file. It uses `ffmpeg` under the hood and supports multiple output audio formats.

| Flag | Example | Effect |
|---|---|---|
| `-f` / `--format` | `-f mp3` | Output audio format (default: mp3) |
| `-b` / `--bitrate` | `-b 320k` | Set audio bitrate |
| `-o` / `--output` | `-o out.wav` | Custom output file path |

## Prerequisites

- Python 3.10+
- `ffmpeg` installed and on your `PATH`

```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt install ffmpeg
```

## Usage

```bash
# Extract audio as MP3 (default)
python extract_audio.py video.mp4

# Extract as WAV (lossless PCM)
python extract_audio.py video.mp4 -f wav

# Extract as AAC at 256k bitrate
python extract_audio.py video.mp4 -f aac -b 256k

# Extract as FLAC with custom output path
python extract_audio.py video.mkv -f flac -o soundtrack.flac
```

By default the output file is saved as `<input>.<format>` in the same directory as the input.

## Options

```
positional arguments:
  input                 Path to the input video file

options:
  -o, --output          Output audio file path (default: <input>.<format>)
  -f, --format          Output audio format (default: mp3)
                        Choices: aac, flac, m4a, mp3, ogg, opus, wav
  -b, --bitrate         Audio bitrate, e.g. 192k, 320k (default: codec default)
```

## Supported Formats

**Input video:** `.mp4`, `.mkv`, `.avi`, `.mov`, `.webm`, `.flv`, `.wmv`, `.m4v`

**Output audio:** `mp3`, `aac`, `wav`, `flac`, `ogg`, `m4a`, `opus`
