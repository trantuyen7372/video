#!/usr/bin/env python3
"""Dedicated YouTube Data API v3 publisher for Signal Zero Studio (strictly isolated credentials).

Complies with YouTube 2025-2026 Synthetic Media disclosure (containsSyntheticMedia=True).
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
ENV_PATH = ROOT / ".env"
SEASONS_DIR = ROOT / "seasons"
SHORTS_DIR = ROOT / "rendered" / "shorts"

TOKEN_URL = "https://oauth2.googleapis.com/token"
API_BASE = "https://www.googleapis.com/youtube/v3"
UPLOAD_URL = "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status"


def load_dotenv() -> None:
    if not ENV_PATH.exists():
        return
    for line in ENV_PATH.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def get_access_token() -> str:
    r = requests.post(
        TOKEN_URL,
        data={
            "client_id": os.environ["SIGNAL_ZERO_YT_CLIENT_ID"],
            "client_secret": os.environ["SIGNAL_ZERO_YT_CLIENT_SECRET"],
            "refresh_token": os.environ["SIGNAL_ZERO_YT_REFRESH_TOKEN"],
            "grant_type": "refresh_token",
        },
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["access_token"]


def upload_episode(video_path: Path, ep_data: dict, season_title: str) -> str:
    tok = get_access_token()
    metadata = {
        "snippet": {
            "title": ep_data["yt_title"][:100],
            "description": (
                f"{ep_data['yt_title']}\n\n"
                f"{season_title} · Episode {ep_data['ep']}\n"
                f"Subscribe to Signal Zero for the next episode!\n\n"
                "#SignalZero #TheLastRadioCall #POV #AnimatedThriller #Shorts"
            ),
            "tags": ep_data.get("tags", [])[:15],
            "categoryId": "1",  # Film & Animation
            "defaultLanguage": "en",
        },
        "status": {
            "privacyStatus": os.environ.get("YT_PRIVACY_STATUS", "public"),
            "selfDeclaredMadeForKids": False,
            "containsSyntheticMedia": True,
        },
    }
    raw = video_path.read_bytes()
    init = requests.post(
        UPLOAD_URL,
        headers={
            "Authorization": f"Bearer {tok}",
            "Content-Type": "application/json; charset=UTF-8",
            "X-Upload-Content-Length": str(len(raw)),
            "X-Upload-Content-Type": "video/mp4",
        },
        data=json.dumps(metadata, ensure_ascii=False).encode("utf-8"),
        timeout=30,
    )
    init.raise_for_status()
    put = requests.put(
        init.headers["Location"],
        headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4", "Content-Length": str(len(raw))},
        data=raw,
        timeout=300,
    )
    put.raise_for_status()
    vid = put.json()["id"]
    print(f"Published YouTube Short: https://youtube.com/shorts/{vid}")
    return vid


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Publish a rendered Signal Zero episode to YouTube")
    parser.add_argument("--season", default="s01_the_other_bank")
    parser.add_argument("--ep", type=int, required=True)
    args = parser.parse_args()

    season_data = json.loads((SEASONS_DIR / args.season / "season.json").read_text(encoding="utf-8"))
    ep_data = next(e for e in season_data["episodes"] if e["ep"] == args.ep)
    video_path = SHORTS_DIR / f"{season_data['season_id']}_{ep_data['slug']}.mp4"
    if not video_path.exists():
        raise FileNotFoundError(f"Render episode first: {video_path}")
    upload_episode(video_path, ep_data, season_data["season_title"])


if __name__ == "__main__":
    main()
