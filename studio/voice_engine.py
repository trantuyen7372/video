#!/usr/bin/env python3
"""Multi-provider cinematic English voice engine for Signal Zero Studio.

Priority:
1. ElevenLabs API (ELEVENLABS_API_KEY + ELEVENLABS_VOICE_ID) — Hollywood emotional acting (~$5-11/mo)
2. OpenAI TTS HD (OPENAI_API_KEY) — crisp studio narration
3. Microsoft Neural edge-tts (en-US-AndrewNeural) — $0 fallback for instant drafts & previews
"""

from __future__ import annotations

import asyncio
import os
import subprocess
from pathlib import Path

import edge_tts
import imageio_ffmpeg
import requests


def _synth_elevenlabs(text: str, out_mp3: Path) -> bool:
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    voice_id = os.environ.get("ELEVENLABS_VOICE_ID", "").strip()
    if not (api_key and voice_id):
        return False
    r = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
        headers={"xi-api-key": api_key, "Content-Type": "application/json"},
        json={
            "text": text,
            "model_id": os.environ.get("ELEVENLABS_MODEL", "eleven_multilingual_v2"),
            "voice_settings": {"stability": 0.42, "similarity_boost": 0.80, "style": 0.35},
        },
        timeout=45,
    )
    if r.status_code == 200 and len(r.content) > 1000:
        out_mp3.write_bytes(r.content)
        return True
    return False


def _synth_openai(text: str, out_mp3: Path) -> bool:
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        return False
    r = requests.post(
        "https://api.openai.com/v1/audio/speech",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={
            "model": os.environ.get("OPENAI_TTS_MODEL", "tts-1-hd"),
            "voice": os.environ.get("OPENAI_TTS_VOICE", "onyx"),
            "input": text,
            "speed": 0.94,
        },
        timeout=45,
    )
    if r.status_code == 200 and len(r.content) > 1000:
        out_mp3.write_bytes(r.content)
        return True
    return False


async def _synth_edge(text: str, voice: str, out_mp3: Path, rate: str, pitch: str) -> None:
    await edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch).save(str(out_mp3))


def synthesize_line(text: str, out_wav: Path, voice_filter: str = "clean", voice: str = "en-US-AndrewNeural") -> Path:
    """Synthesize a line and apply optional walkie-talkie bandpass + static filter."""
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    raw_mp3 = out_wav.with_suffix(".raw.mp3")

    ok = _synth_elevenlabs(text, raw_mp3) or _synth_openai(text, raw_mp3)
    if not ok:
        rate = "-4%" if voice_filter == "radio" else "-8%"
        pitch = "-2Hz" if voice_filter == "radio" else "-3Hz"
        asyncio.run(asyncio.wait_for(_synth_edge(text, voice, raw_mp3, rate, pitch), timeout=20.0))

    if voice_filter == "radio":
        flt = (
            "[0:a]highpass=f=480,lowpass=f=2200,acompressor=threshold=-18dB:ratio=6,"
            "volume=1.35,aresample=44100[v];"
            "anoisesrc=c=pink:r=44100:d=8.0,highpass=f=700,lowpass=f=3200,volume=0.055[st];"
            "[v][st]amix=inputs=2:duration=first:normalize=0,aformat=channel_layouts=stereo[out]"
        )
        subprocess.run([ff, "-y", "-v", "error", "-i", str(raw_mp3), "-filter_complex", flt, "-map", "[out]", str(out_wav)], check=True)
    else:
        subprocess.run(
            [ff, "-y", "-v", "error", "-i", str(raw_mp3), "-af", "aresample=44100,volume=1.25,aformat=channel_layouts=stereo", str(out_wav)],
            check=True,
        )
    raw_mp3.unlink(missing_ok=True)
    return out_wav
