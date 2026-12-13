#!/usr/bin/env python3
"""Save a still from each talk's recording for the Talks page tiles.

The Talks page (talks.md, via _includes/talk-tiles.html) shows each talk in
_data/talks.yml as a tile with a still from its recording. When a talk has a
`youtube:` video ID, the tile uses images/talks/<id>.jpg if it exists, and
otherwise loads YouTube's thumbnail directly. Keeping a copy in the repo makes
the page faster and keeps the tile working if YouTube's image URLs change.

For every talk with a `youtube:` ID, no `image:` of its own and no
images/talks/<id>.jpg yet, this
script downloads the video's best available thumbnail from YouTube, crops it
to 16:9 (YouTube pads smaller sizes with black bars), resizes it to 640x360
and saves it as a JPEG. It never overwrites an existing file, so to change a
still, replace or delete the file by hand.

Run it from the repo root:

    python3 script/talk_images.py

It needs Pillow and PyYAML (python3 -m pip install Pillow PyYAML). You don't
need to run it yourself: the Talk images GitHub Action
(.github/workflows/talk-images.yml) runs it when _data/talks.yml changes.
"""

import io
import os
import sys
import urllib.error
import urllib.request

try:
    import yaml
    from PIL import Image
except ImportError:
    sys.exit("Pillow and PyYAML are required: python3 -m pip install Pillow PyYAML")

DATA_FILE = os.path.join("_data", "talks.yml")
OUT_DIR = os.path.join("images", "talks")
WIDTH, HEIGHT = 640, 360
QUALITY = 82

# Largest first. maxresdefault is missing for some videos; hqdefault always exists.
SIZES = ["maxresdefault", "sddefault", "hqdefault"]


def fetch(video_id):
    """Return the largest real thumbnail for a video as a PIL image, or None."""
    for size in SIZES:
        url = f"https://i.ytimg.com/vi/{video_id}/{size}.jpg"
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                data = resp.read()
        except urllib.error.HTTPError:
            continue
        image = Image.open(io.BytesIO(data))
        image.load()
        # A missing size can come back as YouTube's 120x90 grey placeholder.
        if image.width <= 120:
            continue
        return image
    return None


def crop_16_9(image):
    """Crop to the central 16:9 area, which drops YouTube's letterbox bars."""
    w, h = image.size
    target_h = round(w * 9 / 16)
    if target_h <= h:
        top = (h - target_h) // 2
        return image.crop((0, top, w, top + target_h))
    target_w = round(h * 16 / 9)
    left = (w - target_w) // 2
    return image.crop((left, 0, left + target_w, h))


def talks():
    with open(DATA_FILE, encoding="utf-8") as f:
        groups = yaml.safe_load(f) or []
    for group in groups:
        for talk in group.get("talks") or []:
            yield talk


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    made, failed = 0, []
    for talk in talks():
        video_id = str(talk.get("youtube") or "").strip()
        # A talk with its own `image` doesn't use the recording's still.
        if not video_id or talk.get("image"):
            continue
        path = os.path.join(OUT_DIR, f"{video_id}.jpg")
        if os.path.exists(path):
            continue
        image = fetch(video_id)
        if image is None:
            failed.append(talk.get("title", video_id))
            continue
        still = crop_16_9(image.convert("RGB")).resize((WIDTH, HEIGHT), Image.LANCZOS)
        still.save(path, "JPEG", quality=QUALITY, optimize=True, progressive=True)
        print(f"Saved {path} for {talk.get('title', video_id)}")
        made += 1
    print(f"{made} new still(s).")
    for title in failed:
        print(f"No thumbnail found for {title}; its tile loads YouTube's image instead.")


if __name__ == "__main__":
    main()
