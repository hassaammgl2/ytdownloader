# YouTube Downloader

A modern, cross-platform desktop application for downloading YouTube videos and audio, built with Python, PySide6, and yt-dlp.

## Features

- **Video & Audio**: Download videos in resolutions up to 4K, or extract high-quality audio (MP3/M4A).
- **Queue System**: Add multiple videos, playlists, or channels to the download queue.
- **Native GUI**: Fast and responsive interface utilizing the Qt framework.
- **Background Downloads**: All operations run in background threads to keep the UI snappy.
- **Progress Tracking**: Real-time updates on download percentage, speed, and ETA.
- **Clipboard Integration**: One-click paste from clipboard.

## Installation

### Ubuntu / Linux (Recommended)

We provide an automated installation script for Ubuntu users.

1.  Open your terminal.
2.  Run the installation script:
    ```bash
    chmod +x install.sh
    ./install.sh
    ```
3.  Launch "YouTube Downloader" from your applications menu.

### Manual Installation (All Platforms)

1.  **Prerequisites**:
    *   Python 3.11+
    *   FFmpeg (required for audio extraction and format merging)
        *   Linux: `sudo apt install ffmpeg`
        *   macOS: `brew install ffmpeg`
        *   Windows: Download and add to PATH.

2.  **Clone & Setup**:
    ```bash
    git clone https://github.com/yourusername/ytdownloader.git
    cd ytdownloader
    python3 -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

3.  **Run**:
    ```bash
    python main.py
    ```

## Building from Source

To create a standalone executable:

```bash
pip install pyinstaller
pyinstaller ytdownloader.spec
```

The executable will be located in the `dist/ytdownloader` directory.

## Technologies Used

*   **Python**: Core programming language.
*   **PySide6 (Qt)**: GUI framework.
*   **yt-dlp**: Powerful media downloader engine.
*   **FFmpeg**: Multimedia processing.
*   **PyInstaller**: Application packaging.

## License

MIT License.
