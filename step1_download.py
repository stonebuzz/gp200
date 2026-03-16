import os
import re
import argparse
import yt_dlp


def download_youtube_audio(query: str, base_folder: str = "work", verbose: bool = False):
    """
    Search YouTube and download the best audio quality of the first result.
    """
    print(f"Searching YouTube for: '{query}'...")
    
    # We first extract info without downloading to get the artist and title for folder creation
    base_info_opts = {
        'quiet': not verbose, 
        'noplaylist': True,
        'js_runtimes': {'node': {}},
        'remote_components': {'ejs:github': {}},
    }
    
    with yt_dlp.YoutubeDL(base_info_opts) as ydl_info:
        try:
            info = ydl_info.extract_info(f"ytsearch1:{query}", download=False)
            if 'entries' in info and len(info['entries']) > 0:
                video_info = info['entries'][0]
            else:
                video_info = info
                
            artist = video_info.get('uploader', 'Unknown_Artist')
            title = video_info.get('title', 'Unknown_Title')
            
            # Smart title cleaning:
            if " - " in title:
                title = title.split(" - ", 1)[1]
            title = re.sub(r'[\(\[].*?[\)\]]', '', title).strip()
            
            # Clean names for valid folder creation
            clean_artist = re.sub(r'[\\/*?:"<>|]', "", artist).strip()
            clean_title = re.sub(r'[\\/*?:"<>|]', "", title).strip()
            
            output_folder = os.path.join(base_folder, clean_artist, clean_title)
            os.makedirs(output_folder, exist_ok=True)
            
            # Now configure the actual downloader
            ydl_opts = {
                'format': 'bestaudio/best',           
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'wav',          
                    'preferredquality': '192',
                }],
                # We save specifically in our new output folder
                'outtmpl': f'{output_folder}/{clean_title}.%(ext)s', 
                'noplaylist': True,                   
                'quiet': not verbose, # Allow base progress logs if not verbose, full logs if verbose
                # Fix for YouTube EJS warning (No supported JavaScript runtime)
                # By explicitly providing a runtime and enabling the ejs remote component solver
                'js_runtimes': {'node': {}},
                'remote_components': {'ejs:github': {}},
            }
            
            print(f"Found: {artist} - {clean_title}")
            print(f"Downloading into: {output_folder}/")
            
            # Actual download execution
            with yt_dlp.YoutubeDL(ydl_opts) as ydl_download:
                ydl_download.download([video_info['webpage_url']])
                
            print(f"\n✅ Download and conversion successfully completed!")
            print(f"🎵 File ready in: {output_folder}")
            
        except Exception as e:
            print(f"\n❌ An error occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download audio from YouTube")
    parser.add_argument("query", nargs="?", help="The song name, artist, or band")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output for yt-dlp and ffmpeg")
    args = parser.parse_args()

    user_query = args.query
    if not user_query:
        user_query = input("Enter the song name, artist, or band: ")
        
    download_youtube_audio(user_query, verbose=args.verbose)
