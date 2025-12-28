#!/usr/bin/env bash
# exit on error
set -o errexit

pip install --upgrade pip
pip install -r requirements.txt

# Install FFmpeg
if [ ! -d "ffmpeg" ]; then
  echo "Downloading ffmpeg..."
  mkdir -p ffmpeg
  curl -L https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-linux64-gpl.tar.xz -o ffmpeg.tar.xz
  tar -xf ffmpeg.tar.xz -C ffmpeg --strip-components=1
  rm ffmpeg.tar.xz
fi

# Add ffmpeg to PATH
export PATH=$PATH:$(pwd)/ffmpeg/bin
echo "FFmpeg installed successfully"
