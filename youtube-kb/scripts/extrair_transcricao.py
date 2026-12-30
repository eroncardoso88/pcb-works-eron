#!/usr/bin/env python3
"""
Extrai transcrições do YouTube com timestamps clicáveis em Markdown.

Uso:
  python3 extrair_transcricao.py <URL_DO_VIDEO> <DIRETORIO_SAIDA> [--lang pt,en]

Dependência recomendada (em .venv):
  pip install youtube-transcript-api
"""

import argparse
import os
import re
import sys
from urllib.parse import parse_qs, urlparse


def extract_video_id(url: str) -> str:
    parsed = urlparse(url)
    if parsed.hostname in ("youtu.be",):
        return parsed.path.lstrip("/")
    if parsed.hostname in ("www.youtube.com", "youtube.com", "m.youtube.com"):
        if parsed.path == "/watch":
            return parse_qs(parsed.query).get("v", [""])[0]
        if parsed.path.startswith("/shorts/") or parsed.path.startswith("/live/"):
            return parsed.path.split("/")[2]
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", url):
        return url
    raise ValueError(f"Não foi possível extrair o ID do vídeo de: {url}")


def format_ts(seconds: float) -> str:
    total = int(seconds)
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    if h > 0:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Extrator de transcrição YouTube com timestamps.")
    parser.add_argument("url", help="URL ou ID do vídeo do YouTube")
    parser.add_argument("output", help="Caminho do arquivo .md de saída")
    parser.add_argument("--lang", default="pt,pt-BR,en", help="Idiomas preferidos separados por vírgula")
    args = parser.parse_args()

    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError:
        print(
            "ERRO: 'youtube-transcript-api' não está instalado.\n"
            "Crie um venv e instale com:\n"
            "  python3 -m venv .venv && .venv/bin/pip install youtube-transcript-api",
            file=sys.stderr,
        )
        return 1

    video_id = extract_video_id(args.url)
    langs = [l.strip() for l in args.lang.split(",") if l.strip()]

    api = YouTubeTranscriptApi()
    transcript = api.fetch(video_id, languages=langs)

    base_url = f"https://www.youtube.com/watch?v={video_id}"
    lines = [
        f"# Transcrição: {video_id}",
        "",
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
        clean_text = " ".join(str(text).split())
        lines.append(f"- **[{ts}]({base_url}&t={sec}s)** {clean_text}")

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Transcrição salva em: {args.output} ({len(transcript)} segmentos)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
