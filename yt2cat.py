#!/usr/bin/env python3

import sys
import subprocess
import requests
import os

MAX_SIZE_MB = 200

def run(cmd):
    print(f"[+] {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

def get_file_size_mb(path):
    return os.path.getsize(path) / (1024 * 1024)

def get_video_duration(file):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration", "-of",
         "default=noprint_wrappers=1:nokey=1", file],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT
    )
    return float(result.stdout)

def download_video(url, output):
    run([
        "yt-dlp",
        "-f", "mp4",
        "-o", output,
        url
    ])

def compress_to_target(input_file, output_file, target_mb):
    duration = get_video_duration(input_file)
    target_bits = target_mb * 8 * 1024 * 1024  # MB → bits
    bitrate = int(target_bits / duration)

    print(f"[+] Target bitrate: {bitrate // 1000} kbps")

    run([
        "ffmpeg",
        "-i", input_file,
        "-b:v", str(bitrate),
        "-bufsize", str(bitrate),
        "-maxrate", str(bitrate),
        "-preset", "slow",
        "-c:v", "libx264",
        "-c:a", "aac",
        output_file
    ])

def upload_catbox(file_path):
    print("[+] Uploading to catbox...")
    with open(file_path, 'rb') as f:
        r = requests.post(
            "https://catbox.moe/user/api.php",
            data={"reqtype": "fileupload"},
            files={"fileToUpload": f}
        )
    return r.text.strip()

def main():
    if len(sys.argv) < 2:
        print("Usage: yt2cat <youtube_url>")
        sys.exit(1)

    url = sys.argv[1]

    raw = "video.mp4"
    final = "final.mp4"

    download_video(url, raw)

    size = get_file_size_mb(raw)
    print(f"[+] Original size: {size:.2f} MB")

    if size <= MAX_SIZE_MB:
        print("[+] Under limit — skipping compression")
        final = raw
    else:
        print("[+] Compressing to fit under 200MB...")
        compress_to_target(raw, final, MAX_SIZE_MB)

    link = upload_catbox(final)

    print("\nDone!")
    print("Direct link:", link)

    if raw != final:
        os.remove(raw)
    os.remove(final)

if __name__ == "__main__":
    main()
