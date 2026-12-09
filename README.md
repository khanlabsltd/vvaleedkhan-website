# vvaleedkhan.com

Static site served by Cloudflare Workers (`public/`).

- Main pages: plain HTML in `public/`.
- Blog: Markdown posts in `content/blog/`, built into `public/blog/` by `python3 tools/build.py`
  (Cloudflare build command: `pip install -r requirements.txt && python3 tools/build.py`).
- Editor: `/admin/` (Sveltia CMS, signs in with GitHub through `worker.js`, which handles `/auth` and `/callback`; it needs the secrets `GITHUB_CLIENT_ID` and `GITHUB_CLIENT_SECRET` on the Worker). It edits `content/blog/*.md` and commits to `main`.
- Blog images: `public/assets/blog/`.
- Post fields are documented in the structure doc; the build stops with a clear message if one is wrong.
