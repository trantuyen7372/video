#!/usr/bin/env python3
"""Pluggable AI Video clip resolver for Signal Zero Studio.

Resolution priority per shot:
1. Pre-generated / manually dropped AI video clip in assets/clips/<season_id>/<ep_slug>/<shot_id>.mp4
   (works with Kling AI, Runway Gen-4, Luma, or Google Veo downloads)
2. Google Gemini Veo API (when GEMINI_API_KEY + VEO_ENABLED=true are configured in .env)
3. Clean atmospheric dark twilight placeholder (for $0 instant animatic previews before spending AI video credits)
"""

from __future__ import annotations

import os
import subprocess
import time
from pathlib import Path

import imageio_ffmpeg
import requests

ROOT = Path(__file__).resolve().parents[1]
CLIPS_ROOT = ROOT / "assets" / "clips"


def _generate_with_veo(prompt: str, dst: Path) -> bool:
    """Generate a vertical 9:16 AI video clip via Google Gemini Veo API (requires GEMINI_API_KEY)."""
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key or os.environ.get("VEO_ENABLED", "false").lower() != "true":
        return False

    model = os.environ.get("VEO_MODEL", "veo-2.0-generate-001")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:predictLongRunning?key={api_key}"
    payload = {
        "instances": [{"prompt": prompt}],
        "parameters": {"aspectRatio": "9:16", "personGeneration": "allow_adult"},
    }
    resp = requests.post(url, json=payload, timeout=30)
    if resp.status_code != 200:
        print(f"Veo init failed ({resp.status_code}): {resp.text[:160]}")
        return False

    op_name = resp.json().get("name")
    if not op_name:
        return False

    poll_url = f"https://generativelanguage.googleapis.com/v1beta/{op_name}?key={api_key}"
    for _ in range(45):
        time.sleep(6)
        pr = requests.get(poll_url, timeout=30)
        if pr.status_code != 200:
            continue
        data = pr.json()
        if data.get("done"):
            samples = data.get("response", {}).get("generateVideoResponse", {}).get("generatedSamples", [])
            if samples and samples[0].get("video", {}).get("uri"):
                dl_url = samples[0]["video"]["uri"]
                sep = "&" if "?" in dl_url else "?"
                with requests.get(f"{dl_url}{sep}key={api_key}", stream=True, timeout=120) as dl:
                    dl.raise_for_status()
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    with dst.open("wb") as fh:
                        for ch in dl.iter_content(131072):
                            if ch:
                                fh.write(ch)
                return dst.exists() and dst.stat().st_size > 50_000
            return False
    return False


def _make_animatic_clip(dur: float, dst: Path) -> Path:
    """Create a moody dark teal twilight atmospheric clip for $0 animatic testing."""
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            ff, "-y", "-v", "error",
            "-f", "lavfi", "-i", f"color=c=#081018:s=1080x1920:r=30:d={dur:.2f}",
            "-c:v", "libx264", "-preset", "ultrafast", "-crf", "22", "-pix_fmt", "yuv420p",
            str(dst),
        ],
        check=True,
    )
    return dst


def resolve_shot_clip(season_id: str, ep_slug: str, shot: dict, tmp_dir: Path) -> Path:
    """Return the video clip path for a shot (existing AI clip -> Veo API -> $0 animatic fallback)."""
    cached = CLIPS_ROOT / season_id / ep_slug / f"{shot['id']}.mp4"
    if cached.exists() and cached.stat().st_size > 50_000:
        return cached

    if _generate_with_veo(shot["ai_video_prompt"], cached):
        print(f"[Veo AI] Generated {cached.relative_to(ROOT)}")
        return cached

    return _make_animatic_clip(float(shot["dur"]), tmp_dir / f"animatic_{shot['id']}.mp4")
