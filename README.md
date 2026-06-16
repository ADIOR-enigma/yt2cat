# yt2cat 🎬➡️📦

A simple, powerful terminal tool that downloads YouTube videos, optionally compresses them to fit under a size limit, and uploads them to Catbox — returning a direct shareable link.

---

## 🚀 Features

* 📥 Download videos directly from YouTube using `yt-dlp`
* 📏 Automatically checks file size
* 🧠 Smart compression only when needed
* 🎯 Targets a maximum size of **200MB**
* 🎥 Preserves as much visual quality as possible
* ☁️ Uploads to Catbox and returns a direct link
* ⚡ Fully terminal-based — no GitHub, no API keys, no UI

---

## 🛠️ Requirements

Make sure you have the following installed:

* ffmpeg
* yt-dlp
* requests

---

## ⚙️ Installation

Clone or create the script locally, then:

```bash
chmod +x yt2cat.py
sudo mv yt2cat.py /usr/local/bin/yt2cat
```

Now you can run it globally:

```bash
yt2cat <youtube_url>
```

---

## 📦 Usage

```bash
yt2cat "https://youtube.com/watch?v=VIDEO_ID"
```

---

## 🧠 How It Works

1. Downloads the video using `yt-dlp`
2. Checks the file size:

   * If ≤ 200MB → uploads directly
   * If > 200MB → compresses using FFmpeg
3. Compression uses bitrate targeting to fit within size limits
4. Uploads final file to Catbox
5. Outputs a direct `.mp4` link

---

## 🎯 Compression Logic

* Uses video duration to calculate required bitrate
* Applies encoding with:

  * `libx264` codec
  * `aac` audio
  * `slow` preset for better quality
* Ensures output stays under **200MB**

---

## ⚠️ Notes

* Some quality loss is unavoidable for large videos
* Longer videos will compress more aggressively
* Very short videos will retain near-original quality
* Upload speed depends on your internet connection

---

## 🧑‍💻 Philosophy

This tool is designed to be:

* Minimal
* Fast
* Fully local
* Dependency-light
* No unnecessary infrastructure

---

## 📜 License

MIT License — feel free to use, modify, and improve.

---

## 🔥 Example Output

```bash
[+] Downloading video...
[+] Original size: 342.15 MB
[+] Compressing to fit under 200MB...
[+] Uploading to catbox...

🎉 Done!
Direct link: https://files.catbox.moe/xxxxxx.mp4
```

---

Enjoy 🚀
