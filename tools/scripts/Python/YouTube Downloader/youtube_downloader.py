
import os
import yt_dlp

DOWNLOAD_FOLDER = "downloads"

os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


def show_header():
    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 45)
    print("       YOUTUBE VIDEO DOWNLOADER")
    print("=" * 45)


def get_video_info(url):
    try:
        with yt_dlp.YoutubeDL({"quiet": True}) as ydl:
            return ydl.extract_info(url, download=False)
    except Exception as error:
        print(f"\nCouldn't get video information: {error}")
        return None


def get_qualities(info):
    qualities = set()

    for fmt in info.get("formats", []):
        height = fmt.get("height")

        if height and fmt.get("vcodec") != "none":
            qualities.add(height)

    return sorted(qualities, reverse=True)




def show_progress(data):
    if data["status"] == "downloading":
        total = data.get("total_bytes") or data.get("total_bytes_estimate")
        speed = data.get("speed")

        if total:
            downloaded = data.get("downloaded_bytes", 0)
            percentage = downloaded / total * 100

            length = 30
            filled = int(length * percentage / 100)

            bar = "#" * filled + "-" * (length - filled)

            speed_text = (
                f"{speed / (1024 * 1024):.2f} MiB/s"
                if speed else "Calculating..."
            )

            print(
                f"\r[{bar}] {percentage:.1f}% | {speed_text}",
                end="",
                flush=True
            )

    elif data["status"] == "finished":
        print("\nProcessing video...")



def download_video(url, quality):
    options = {
        "format": (
            f"bestvideo[height<={quality}]+bestaudio/"
            f"best[height<={quality}]"
        ),
        "outtmpl": os.path.join(
            DOWNLOAD_FOLDER,
            "%(title)s.%(ext)s"
        ),
        "merge_output_format": "mp4",
        "progress_hooks": [show_progress],
        "noplaylist": True
    }

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            ydl.download([url])

        print("\nDownload completed!")

    except Exception as error:
        print(f"\nDownload failed: {error}")


def process_video():
    url = input("\nEnter video URL: ").strip()

    if not url:
        print("Please enter a URL.")
        return

    print("\nGetting video information...")

    info = get_video_info(url)

    if not info:
        return

    print("\nVIDEO DETAILS")
    print("-" * 45)
    print(f"Title: {info.get('title', 'Unknown')}")
    print(f"Uploader: {info.get('uploader', 'Unknown')}")
    print(f"Duration: {info.get('duration', 'Unknown')} seconds")

    qualities = get_qualities(info)

    if not qualities:
        print("\nNo available video qualities found.")
        return

    print("\nAVAILABLE QUALITIES")

    for number, quality in enumerate(qualities, start=1):
        print(f"{number}. {quality}p")

    while True:
        choice = input("\nChoose quality (Q to cancel): ").strip()

        if choice.lower() == "q":
            print("Download cancelled.")
            return

        try:
            selected = int(choice)

            if 1 <= selected <= len(qualities):
                quality = qualities[selected - 1]
                break

            print("Please choose a valid option.")

        except ValueError:
            print("Enter a number or Q.")

    print(f"\nStarting {quality}p download...")

    download_video(url, quality)


def main():
    while True:
        show_header()

        print("\n1. Download video")
        print("2. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            process_video()
            input("\nPress Enter to continue...")

        elif choice == "2":
            print("\nThanks for using the downloader!")
            break

        else:
            print("\nInvalid option.")
            input("Press Enter to try again...")


if __name__ == "__main__":
    main()
