
# YouTube Video Downloader

A simple command-line YouTube video downloader built with Python and yt-dlp. It allows users to enter a video URL, preview video information, select an available video quality, and download the video to their computer.

## Features

- Enter a YouTube video URL.
- Preview video information before downloading.
- Display video title, uploader, and duration.
- View available video qualities.
- Select preferred download quality.
- Display download progress in the terminal.
- Automatically save downloaded videos.
- Support multiple downloads in one session.
- Simple and interactive terminal interface.

## Technologies Used

- Python
- yt-dlp
- FFmpeg (Optional)

## Project Structure

```text
YouTube-Downloader/
│
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
│
└── downloads/
```

## Requirements

Before running this project, make sure you have:

- Python 3.8 or later.
- pip (Python package installer).
- An internet connection.

### Optional Dependency: FFmpeg

FFmpeg is not a mandatory installation for every download.

Whether you need it depends on the type of video and the available streams.

Some videos have their audio and video already combined, while others provide separate audio and video streams.

FFmpeg is needed when separate streams must be merged into one playable video file.

If your selected video format requires merging, install FFmpeg and make sure it is available in your system PATH.

Official website: https://ffmpeg.org/download.html

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Dev-Chukwuma/YouTube-Downloader.git
```

### 2. Navigate Into the Project Folder

```bash
cd YouTube-Downloader
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run the application using:

```bash
python main.py
```

Follow the instructions displayed in the terminal.

### How It Works

1. Start the application.
2. Enter a video URL.
3. Preview the video information.
4. Select your preferred video quality.
5. Monitor the download progress.
6. Find the downloaded video inside the downloads folder.

## Download Location

All downloaded videos are saved automatically in the `downloads/` directory.

## Limitations

- Available video qualities depend on the source video.
- Some downloads may require FFmpeg to merge separate audio and video streams.
- An internet connection is required.
- Some videos may be unavailable due to access restrictions.

## Disclaimer

This project is intended for educational purposes and for downloading content that you own or have permission to download.

Users are responsible for respecting copyright laws, content creators' rights, and YouTube's Terms of Service.

This project is not affiliated with, endorsed by, or officially connected to YouTube.

## Future Improvements

- Audio-only download support.
- Custom download location.
- Improved download progress information.
- Better error handling.
- Video format selection.
- Download history.

## Author

**Dev-Chukwuma**

GitHub: https://github.com/Dev-Chukwuma

## Acknowledgements

- yt-dlp: https://github.com/yt-dlp/yt-dlp
- FFmpeg: https://ffmpeg.org/
