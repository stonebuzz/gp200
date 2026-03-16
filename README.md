# Music Analysis Project: Download, Separation, and Analysis

This project allows you to download a video (or audio file) from YouTube by searching for an artist or song, extract the best possible audio quality, separate it into different stems (vocals, drums, bass, other) using Demucs, and then analyze it using Librosa.

## System Prerequisites

Before starting, you must have **Python 3** installed on your system, as well as **FFmpeg** (necessary for audio conversion and manipulation) and **Node.js** (necessary for `yt-dlp` to execute YouTube's JavaScript checks).

On Debian/Ubuntu, install these with the following commands:
```bash
sudo apt update
sudo apt install ffmpeg nodejs
```

## Project Initialization

On recent Linux distributions (such as Ubuntu 23.04+, Debian 12+), global installation of Python packages via `pip` is blocked to prevent breaking the system package manager (which causes the `externally-managed-environment` error).

It is therefore necessary to create a Python virtual environment for this project.

### 1. Create the virtual environment

In the project folder, run the following command to create a virtual environment named `venv`:

```bash
python3 -m venv venv
```

### 2. Activate the virtual environment

Before installing dependencies or running any scripts, you must **always** activate the virtual environment.

```bash
source venv/bin/activate
```
*(Your terminal prompt should now display `(venv)` at the beginning).*

### 3. Install dependencies

Once the virtual environment is activated, install the required libraries using the `requirements.txt` file:

```bash
pip install -r requirements.txt
```

## Usage

### Step 1: Download

Make sure the virtual environment is activated.
Run the download script:

```bash
python step1_download.py
```
Or with arguments and verbose mode for detailed internal yt-dlp/ffmpeg logs:
```bash
python step1_download.py "Daft Punk Get Lucky" --verbose
```

The script will prompt you for a search query if not provided, and will download the automatically converted `.wav` file into a dynamically created `work/[Artist]/[Title]` directory.

---
*(Instructions for Demucs and Librosa will be added in upcoming development steps).*
