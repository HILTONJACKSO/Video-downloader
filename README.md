# YouTube Video Downloader

A simple, powerful, and beautiful YouTube video downloader built with Python and Django.

## Features

- **Download Videos**: Easily download YouTube videos by pasting the URL.
- **Modern UI**: A clean, responsive interface inspired by modern design trends.
- **Dark Mode**: Toggle between light and dark themes.
- **Reliable**: Powered by the robust `yt-dlp` library.

## Tech Stack

- **Backend**: Python, Django
- **Frontend**: HTML, CSS, JavaScript
- **Core Library**: `yt-dlp`

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/HILTONJACKSO/Video-downloader.git
    cd Video-downloader
    ```

2.  **Create and activate a virtual environment (optional but recommended):**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Apply migrations:**
    ```bash
    python manage.py migrate
    ```

## Usage

1.  **Start the server:**
    ```bash
    python manage.py runserver
    ```

2.  **Open your browser:**
    Navigate to [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

3.  **Download:**
    Paste a YouTube link and click "Download".

## Repository Link

[https://github.com/HILTONJACKSO/Video-downloader](https://github.com/HILTONJACKSO/Video-downloader)

## License

This project is open source and available under the [MIT License](LICENSE).
