# revolt-stt

Offline speech-to-text CLI tool for transcribing audio and video recordings.

## Features

- Works locally (offline)
- Input: audio/video files (e.g. `.mkv`, `.mp4`, `.mp3`, `.wav`)
- Pipeline: `ffmpeg` -> normalized WAV (mono, 16 kHz) -> Whisper transcription
- Output: UTF-8 `.txt` file next to the source file

## Requirements

- Python >= 3.10
- FFmpeg (system binary)

Install FFmpeg:

Ubuntu / Debian

    sudo apt update
    sudo apt install -y ffmpeg

macOS

    brew install ffmpeg

CentOS / Rocky

    sudo dnf install -y ffmpeg

## Installation (dev)

Create and activate a virtual environment, then install in editable mode:

    python -m venv .venv
    source .venv/bin/activate
    pip install -U pip
    pip install -e .

## Usage

Transcribe an audio/video file:

    revolt-stt "/path/to/meeting.mkv"

Result:

- `/path/to/meeting.txt`

## GPU

`faster-whisper` can use NVIDIA GPU via CUDA. Your system must have:

- working NVIDIA driver (`nvidia-smi`)
- CUDA runtime libraries available (e.g. `libcublas.so.12`)

Quick checks:

    nvidia-smi
    ldconfig -p | grep libcublas.so.12

If CUDA libraries are missing, install the required CUDA runtime packages for your distro
(see NVIDIA CUDA installation guide).