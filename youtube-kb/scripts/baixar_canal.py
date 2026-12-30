#!/usr/bin/env python3
"""
Baixa todas as transcrições com timestamps de um canal ou playlist do YouTube.

Uso:
  .venv/bin/python3 youtube-kb/scripts/baixar_canal.py <URL_CANAL> <NOME_PASTA_CANAL> [--limit N]
"""

import argparse
import os
import re
import subprocess
import sys
import unicodedata

from youtube_transcript_api import YouTubeTranscriptApi


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return text[:80] or "video"


def format_ts(seconds: float) -> str:
    total = int(seconds)
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    if h > 0:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Baixa transcrições de um canal YouTube.")
    parser.add_argument("channel_url", help="URL do canal (ex: https://www.youtube.com/@Canal/videos)")
    parser.add_argument("channel_name", help="Nome da pasta em youtube-kb/")
    parser.add_argument("--limit", type=int, default=0, help="Limite máximo de vídeos (0 = todos)")
    parser.add_argument("--lang", default="pt,pt-BR,en,en-US", help="Idiomas preferidos")
    args = parser.parse_args()

    url = args.channel_url.rstrip("/")
    if not url.endswith("/videos") and "/@" in url:
        url += "/videos"

    yt_dlp = os.path.join(os.path.dirname(sys.executable), "yt-dlp")
    cmd = [yt_dlp, "--flat-playlist", "--print", "%(id)s|%(title)s", url]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    videos = [line.split("|", 1) for line in res.stdout.strip().splitlines() if "|" in line]
    if args.limit > 0:
        videos = videos[: args.limit]

    out_dir = os.path.join("youtube-kb", args.channel_name, "transcricoes")
    skills_dir = os.path.join("youtube-kb", args.channel_name, "skills")
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(skills_dir, exist_ok=True)

    langs = [l.strip() for l in args.lang.split(",") if l.strip()]
    api = YouTubeTranscriptApi()

    ok = 0
    failed = []
    for vid, title in videos:
        slug = f"{slugify(title)}-{vid}"
        out_path = os.path.join(out_dir, f"{slug}.md")
        if os.path.exists(out_path):
            print(f"[SKIP] {slug}")
            ok += 1
            continue
        try:
            transcript = api.fetch(vid, languages=langs)
            base_url = f"https://www.youtube.com/watch?v={vid}"
            lines = [
                f"# {title}",
                "",
                f"- **Canal:** {args.channel_name}",
                f"- **URL:** {base_url}",
                "",
                "---",
                "",
            ]
            for entry in transcript:
                start = getattr(entry, "start", None)
                text = getattr(entry, "text", None)
                if start is None and isinstance(entry, dict):
                    start = entry["start"]
                    text = entry["text"]
                sec = int(start)
                ts = format_ts(start)
                clean = " ".join(str(text).split())
                lines.append(f"- **[{ts}]({base_url}&t={sec}s)** {clean}")
            with open(out_path, "w", encoding="utf-8") as f:
                f.write("\n".join(lines) + "\n")
            print(f"[OK] {slug} ({len(transcript)} segs)")
            ok += 1
        except Exception as e:
            print(f"[ERR] {vid} ({title}): {e}")
            failed.append((vid, title, str(e)))

    print(f"\nConcluído: {ok}/{len(videos)} transcrições salvas em {out_dir}")
    if failed:
        print(f"Falhas ({len(failed)}):")
        for vid, title, err in failed:
            print(f"  - {vid}: {title} -> {err}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
