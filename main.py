#!/usr/bin/python3

import sys
import os
import requests

def make_dir(dir_name:str) -> str:
    """Make a dir on `($pwd)/dir_name` and return its absolute path"""
    save_dir = os.path.join(os.getcwd(), f"{dir_name}")

    os.makedirs(save_dir, exist_ok=True)
    return save_dir

def download(url:str) -> None:
    # parse url
    url_end = url.find("&") if url.find("&") != -1 else len(url)
    vid_id = url[url.find("watch?v=")+len("watch?v="):url_end]

    src = f"https://img.youtube.com/vi/{vid_id}/maxresdefault.jpg"

    # download image file
    print(f"[INFO] download image from: {src}")
    resp = requests.get(src, stream=True)
    image_content = resp.content

    # save image file
    save_dir = make_dir("images")
    with open(os.path.join(save_dir, vid_id+".jpg"), "wb") as f:
        f.write(image_content)
    print(f"[DONE] image saved to: `{os.path.join(save_dir, vid_id+".jpg")}`")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for url in sys.argv[1:]:
            download(url)
    else:
        print("Usage: `python main.py <URL>`")