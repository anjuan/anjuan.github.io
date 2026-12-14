#!/usr/bin/env python3
"""Keep post images, thumbnails, web-sized copies and image sizes up to date.

The blog list (blog/index.html) shows each post's header image to the left of
the post. It reads the image from an `image:` line in the post's front matter
and, when one exists, uses a small copy from /images/thumbs/ so the page
doesn't download full-size originals.

For every post in _posts/, this script:
  1. Adds an `image:` line to the front matter if the post doesn't have one,
     copied from the first {% include image.html url="..." %} in the post.
  2. Creates /images/thumbs/<name>.jpg for the post's image (and for the
     default image in _config.yml) if that thumbnail doesn't exist yet.

  3. For every picture placed with {% include image.html %} in a post or a
     page, records its width and height in _data/images.yml and makes WebP
     copies 800 and 1600 pixels wide in /images/web/ (only sizes smaller than
     the original). _includes/image.html uses these so the browser reserves
     the right space before a picture loads and downloads a copy sized for
     the screen instead of a full-size original.
  4. For each post's `image:` (and the default image), makes a 1200 pixel
     wide JPEG in /images/social/ for sharing previews (_includes/seo.html).

It never changes a post that already has an `image:` line, and never
overwrites an existing thumbnail or copy, so it's safe to run any time.

Run it from the repo root after writing a new post:

    python3 script/post_images.py

It needs Pillow (python3 -m pip install Pillow).
"""

import os
import re
import sys

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow is required: python3 -m pip install Pillow")

POSTS_DIR = "_posts"
PAGE_DIRS = [".", "talks"]
THUMBS_DIR = os.path.join("images", "thumbs")
WEB_DIR = os.path.join("images", "web")
SOCIAL_DIR = os.path.join("images", "social")
DATA_FILE = os.path.join("_data", "images.yml")
WEB_WIDTHS = (800, 1600)
WEB_QUALITY = 80
# A picture no wider than the largest web copy still gets a WebP copy at its
# own width when the original file is bigger than this.
WEB_NATIVE_MIN_BYTES = 300 * 1024
SOCIAL_WIDTH = 1200
SOCIAL_QUALITY = 82
THUMB_WIDTH = 640
THUMB_QUALITY = 80

INCLUDE_URLS = re.compile(r'\{%-?\s*include\s+image\.html\b[^%]*?\burl="([^"]+)"')
INCLUDE_URL = re.compile(r'\{%-?\s*include\s+image\.html\b[^%]*?\burl="([^"]+)"')
IMAGE_LINE = re.compile(r"^image:\s*(.*?)\s*$", re.MULTILINE)
DEFAULT_LINE = re.compile(r"^default_post_image:\s*(.*?)\s*$", re.MULTILINE)


def split_front_matter(text):
    """Return (front_matter, body) or (None, text) if there is none."""
    match = re.match(r"---\r?\n(.*?\r?\n)---\r?\n", text, re.DOTALL)
    if not match:
        return None, text
    return match.group(1), text[match.end():]


def unquote(value):
    return value.strip().strip("\"'")


def add_image_line(path):
    """Add `image:` to a post's front matter. Returns the post's image URL."""
    with open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    front, body = split_front_matter(text)
    if front is None:
        return None

    existing = IMAGE_LINE.search(front)
    if existing:
        return unquote(existing.group(1)) or None

    found = INCLUDE_URL.search(body)
    if not found:
        return None
    url = found.group(1)

    newline = "\r\n" if "\r\n" in front else "\n"
    new_front = front + 'image: "' + url + '"' + newline
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("---" + newline + new_front + "---" + newline + body)
    print("added image to " + os.path.basename(path))
    return url


def make_thumbnail(url):
    """Create images/thumbs/<stem>.jpg for a local /images/ URL."""
    if not url or not url.startswith("/"):
        return
    source = url.lstrip("/")
    stem = os.path.splitext(os.path.basename(source))[0]
    target = os.path.join(THUMBS_DIR, stem + ".jpg")
    if os.path.exists(target):
        return
    if not os.path.exists(source):
        print("missing image, no thumbnail: " + url)
        return

    with Image.open(source) as im:
        im = im.convert("RGBA")
        flat = Image.new("RGB", im.size, (255, 255, 255))
        flat.paste(im, mask=im.split()[3])
        if flat.width > THUMB_WIDTH:
            height = round(flat.height * THUMB_WIDTH / flat.width)
            flat = flat.resize((THUMB_WIDTH, height), Image.LANCZOS)
        os.makedirs(THUMBS_DIR, exist_ok=True)
        flat.save(target, "JPEG", quality=THUMB_QUALITY, optimize=True,
                  progressive=True)
    print("made " + target)


def flatten(im):
    """Return an RGB copy of an image on a white background."""
    im = im.convert("RGBA")
    flat = Image.new("RGB", im.size, (255, 255, 255))
    flat.paste(im, mask=im.split()[3])
    return flat


def resized(im, width):
    if im.width <= width:
        return im
    height = round(im.height * width / im.width)
    return im.resize((width, height), Image.LANCZOS)


def copy_name(directory, url, suffix):
    """images/web/<path under images>-<suffix> for a /images/ URL."""
    rel = os.path.splitext(url[len("/images/"):])[0]
    return os.path.join(directory, rel + suffix)


def describe_image(url, want_social):
    """Make the web and social copies for one picture; return its data."""
    source = url.lstrip("/")
    if not url.startswith("/images/") or not os.path.isfile(source):
        return None
    if source.lower().endswith(".svg"):
        return None

    info = {}
    with Image.open(source) as raw:
        animated = getattr(raw, "n_frames", 1) > 1
        im = ImageOps.exif_transpose(raw)
        info["width"], info["height"] = im.size

        has_alpha = im.mode in ("RGBA", "LA") or "transparency" in im.info
        base = im.convert("RGBA" if has_alpha else "RGB")

        if not animated:
            widths = [w for w in WEB_WIDTHS if w < im.width]
            if (im.width <= WEB_WIDTHS[-1]
                    and os.path.getsize(source) > WEB_NATIVE_MIN_BYTES):
                widths.append(im.width)
            entries = []
            for width in widths:
                target = copy_name(WEB_DIR, url, "-%d.webp" % width)
                if not os.path.exists(target):
                    os.makedirs(os.path.dirname(target), exist_ok=True)
                    copy = resized(base, width)
                    copy.save(target, "WEBP", quality=WEB_QUALITY, method=6)
                    print("made " + target)
                entries.append("/%s %dw" % (target.replace(os.sep, "/"), width))
            if entries:
                info["srcset"] = ", ".join(entries)

        if want_social:
            target = copy_name(SOCIAL_DIR, url, ".jpg")
            if not os.path.exists(target):
                os.makedirs(os.path.dirname(target), exist_ok=True)
                resized(flatten(im), SOCIAL_WIDTH).save(
                    target, "JPEG", quality=SOCIAL_QUALITY, optimize=True,
                    progressive=True)
                print("made " + target)
            info["social"] = "/" + target.replace(os.sep, "/")
    return info


def included_urls():
    """Every picture placed with image.html in a post or a page."""
    files = [os.path.join(POSTS_DIR, n) for n in os.listdir(POSTS_DIR)]
    for directory in PAGE_DIRS:
        files += [os.path.join(directory, n) for n in os.listdir(directory)]
    urls = set()
    for path in files:
        if not path.endswith((".md", ".markdown", ".html")):
            continue
        if not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8") as f:
            urls.update(INCLUDE_URLS.findall(f.read()))
    return urls


def write_data(data):
    lines = [
        "# Made by script/post_images.py. Don't edit by hand: run the script.",
        "# Size of each picture placed with _includes/image.html, its smaller",
        "# WebP copies (srcset) and its sharing preview image (social).",
    ]
    for url in sorted(data):
        lines.append('"%s":' % url)
        for key in ("width", "height", "srcset", "social"):
            if key in data[url]:
                value = data[url][key]
                if isinstance(value, str):
                    value = '"%s"' % value
                lines.append("  %s: %s" % (key, value))
    text = "\n".join(lines) + "\n"
    old = None
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, encoding="utf-8") as f:
            old = f.read()
    if text != old:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            f.write(text)
        print("updated " + DATA_FILE)


def main():
    if not os.path.isdir(POSTS_DIR):
        sys.exit("Run this from the root of the site repo.")

    urls = []
    for name in sorted(os.listdir(POSTS_DIR)):
        if name.endswith((".md", ".markdown", ".html")):
            urls.append(add_image_line(os.path.join(POSTS_DIR, name)))

    with open("_config.yml", encoding="utf-8") as f:
        default = DEFAULT_LINE.search(f.read())
    if default:
        urls.append(unquote(default.group(1)))

    for url in urls:
        make_thumbnail(url)

    social_urls = {u for u in urls if u}
    data = {}
    for url in sorted(included_urls() | social_urls):
        info = describe_image(url, url in social_urls)
        if info:
            data[url] = info
    write_data(data)


if __name__ == "__main__":
    main()
