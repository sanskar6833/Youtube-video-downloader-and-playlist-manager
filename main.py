import os
import json
from pytube import YouTube, Playlist

DOWNLOAD_PATH = "downloads"
PLAYLIST_FILE = "playlists.json"

if not os.path.exists(DOWNLOAD_PATH):
    os.makedirs(DOWNLOAD_PATH)

if not os.path.exists(PLAYLIST_FILE):
    with open(PLAYLIST_FILE, "w") as f:
        json.dump({}, f)


def load_playlists():
    with open(PLAYLIST_FILE, "r") as f:
        return json.load(f)


def save_playlists(playlists):
    with open(PLAYLIST_FILE, "w") as f:
        json.dump(playlists, f, indent=4)


def download_video(url, folder=DOWNLOAD_PATH):
    yt = YouTube(url)
    stream = yt.streams.get_highest_resolution()
    print(f"Downloading: {yt.title}")
    stream.download(folder)
    print(f"✅ Downloaded: {yt.title}")


def download_playlist(url, folder=DOWNLOAD_PATH):
    pl = Playlist(url)
    print(f"Downloading playlist: {pl.title}")
    for video_url in pl.video_urls:
        download_video(video_url, folder)
    print(f"✅ Playlist downloaded: {pl.title}")


def add_to_playlist(playlist_name, url):
    playlists = load_playlists()
    if playlist_name not in playlists:
        playlists[playlist_name] = []
    playlists[playlist_name].append(url)
    save_playlists(playlists)
    print(f"✅ Added to playlist: {playlist_name}")


def show_playlists():
    playlists = load_playlists()
    if not playlists:
        print("⚠️ No playlists found.")
        return
    for name, urls in playlists.items():
        print(f"\n📂 {name}:")
        for i, u in enumerate(urls, 1):
            print(f"   {i}. {u}")


def download_custom_playlist(playlist_name, folder=DOWNLOAD_PATH):
    playlists = load_playlists()
    if playlist_name not in playlists:
        print("⚠️ Playlist not found.")
        return
    for url in playlists[playlist_name]:
        download_video(url, folder)
    print(f"✅ Custom playlist downloaded: {playlist_name}")
