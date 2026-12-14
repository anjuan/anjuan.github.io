anjuan.github.io
============

This is my GitHub-hosted (and powered by Jekyll) personal site which you can find at [AnjuanSimmons.com](https://AnjuanSimmons.com).

This site has changed hosts over the years (e.g., Yahoo, WordPress, Squarespace, and Google Sites), but I think that GitHub Pages will be its home for the foreseeable future. There are many reasons for this, but I think that the ability to simply manage text files instead of a backend database is near the top of the list.

This site is a detached fork of [Steven V. Miller's site](http://svmiller.com/) which is based on his [template](https://github.com/svmiller/steve-ngvb-jekyll-template) on GitHub. 

## Adding a blog post

The blog list at `/blog/` shows 10 posts per page, with each post's header image to its left. Each post needs an `image:` front matter line and a small copy of the image in `images/thumbs/` so the list loads quickly. `script/post_images.py` makes both: it copies the URL from the post's first `{% include image.html url="..." %}` into `image:` and creates the thumbnail. It also makes web-sized WebP copies of every picture used with `image.html` (in `images/web/`), a 1200-pixel sharing preview for each post (in `images/social/`), and records each picture's size in `_data/images.yml`, so pages load small pictures and don't jump around while they load.

When you add a picture with `image.html`, give it `alt="..."` text that describes it for people who can't see it.

You don't need to run it yourself. The **Post images** GitHub Action (`.github/workflows/post-images.yml`) runs it whenever a post or image is pushed to `master`, commits anything it adds, and asks GitHub Pages to rebuild. Expect a commit from `github-actions[bot]` a minute or so after you add a post, so pull before editing locally. If the post and its image are uploaded separately, it catches up when the second one lands.

To run it by hand instead, use "Run workflow" on the Actions tab, or run this from the repo root and commit what it changes (it needs Pillow: `python3 -m pip install Pillow`):

```
python3 script/post_images.py
```

Until it runs, a new post still appears in the list using the default image from `default_post_image` in `_config.yml` (or the full-size image if the post has an `image:` line but no thumbnail yet).

## Adding a talk

The Talks page at `/talks/` shows each talk as a tile with a still from its recording. The list lives in `_data/talks.yml`: add the talk's title, its page, and the YouTube ID of the recording to use for the still. The **Talk images** GitHub Action (`.github/workflows/talk-images.yml`) then runs `script/talk_images.py`, which saves that video's thumbnail to `images/talks/` and commits it. Until it does, the tile loads the thumbnail straight from YouTube. A talk with no `youtube:` ID gets a plain tile with its title on a colored background.

A talk's own page lives in `talks/` and uses the `talk` layout (`_layouts/talk.html`), so every talk page has the same design. The page holds only front matter; the layout decides the order and look. Its main recording and its group label come from the talk's entry in `_data/talks.yml`. The fields, all optional except `layout`, `title` and `permalink`:

- `abstract`: a short summary shown under the title (Markdown).
- `description`: the longer description under "About this talk" (Markdown).
- `pitch`: why you give the talk, shown under "Why I give this talk" (Markdown).
- `slides_note`: a note about the slides, shown under "About the slides" (Markdown).
- `photo`: a stage photo beside the description, with `src`, `width`, `height` and `caption`. Use a copy about 1200 pixels wide in `images/talks/photos/`.
- `slides`: the link for the "View the slides" button.
- `outline`: the talk's sections, in order. An entry can be a group with `group` and `items`.
- `recordings`: other recordings of the talk, each with a `title` (the event) and one of `youtube` (a video ID), `drive` (a Google Drive file ID) or `url` plus `site` (the site's name, like InfoQ). YouTube recordings get a still from the same Talk images Action.
- `podcasts`: each with any of `title`, `url`, `youtube` (a video ID) or `player` (an audio player's embed address) plus `height`.
- `testimonials`: groups with an `event` and `quotes`, each quote with `text` and optionally `name` and `url`. A group with more than six quotes shows the rest behind a "Show more" button.


I'm not sure this will help with search engine optimization, but, here goes: Anjuan operates at the intersection of business and technology by relentlessly focusing on delivering delight to customers while effectively using engineering resources. He’s currently a Technical Program Manager at Questback. When leading projects, he prefers Agile practices but will choose the right approach for the conditions on the ground. Anjuan works primarily in web application development and contributes to open source projects as often as possible.
