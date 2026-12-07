#!/usr/bin/env python3
"""Cinematic 9:16 Episode Composer & Season Long-Form Compiler for Signal Zero Studio.

Usage:
  python3 studio/composer.py --season s01_the_other_bank --ep 1
  python3 studio/composer.py --season s01_the_other_bank --compile-season
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import tempfile
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from video_gen import resolve_shot_clip
from voice_engine import synthesize_line

ROOT = Path(__file__).resolve().parents[1]
SEASONS_DIR = ROOT / "seasons"
SHORTS_DIR = ROOT / "rendered" / "shorts"
LONGFORM_DIR = ROOT / "rendered" / "longform"
ENV_PATH = ROOT / ".env"

W, H, FPS = 1080, 1920, 30


def load_dotenv() -> None:
    if not ENV_PATH.exists():
        return
    for line in ENV_PATH.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def load_font(size: int) -> ImageFont.FreeTypeFont:
    for candidate in [
        ROOT / "assets" / "fonts" / "BeVietnamPro-Bold.ttf",
        Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
        Path("/System/Library/Fonts/Helvetica.ttc"),
    ]:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size=size)
    return ImageFont.load_default()


def build_subtitle_overlay(series_title: str, ep_num: int, speaker: str | None, line_text: str | None, show_header: bool, out_png: Path) -> None:
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ov)

    for y in range(0, 340):
        a = int(195 * ((1.0 - y / 340.0) ** 1.4))
        draw.line([(0, y), (W, y)], fill=(4, 8, 12, a))
    for y in range(1220, H):
        r = (y - 1220) / (H - 1220)
        a = int(235 * (r ** 1.35))
        draw.line([(0, y), (W, y)], fill=(3, 6, 9, a))

    if show_header:
        f_top = load_font(28)
        t_str = f"{series_title}  ·  EP {ep_num:02d}"
        tb = draw.textbbox((0, 0), t_str, font=f_top)
        draw.text(((W - (tb[2] - tb[0])) // 2, 148), t_str, font=f_top, fill=(228, 196, 120, 230))

    if speaker and line_text:
        f_spk = load_font(30)
        f_sub = load_font(46)
        spk_col = (246, 196, 98, 255) if speaker == "RADIO" else (245, 224, 130, 255)
        quoted = f"“{line_text}”"
        words = quoted.split()
        if len(quoted) <= 26:
            lines = [quoted]
        else:
            best_i, best_d = len(words) // 2, 999
            for i in range(1, len(words)):
                d = abs(len(" ".join(words[:i])) - len(" ".join(words[i:])))
                if d < best_d:
                    best_d, best_i = d, i
            lines = [" ".join(words[:best_i]), " ".join(words[best_i:])]

        sb = draw.textbbox((0, 0), speaker, font=f_spk)
        sx, sy = (W - (sb[2] - sb[0])) // 2, 1360
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        sd.text((sx, sy + 3), speaker, font=f_spk, fill=(0, 0, 0, 235))
        cy = 1412
        for ln in lines:
            lb = draw.textbbox((0, 0), ln, font=f_sub)
            sd.text(((W - (lb[2] - lb[0])) // 2, cy + 5), ln, font=f_sub, fill=(0, 0, 0, 240))
            cy += 64
        ov = Image.alpha_composite(ov, shadow.filter(ImageFilter.GaussianBlur(radius=8)))
        draw = ImageDraw.Draw(ov)

        draw.text((sx, sy), speaker, font=f_spk, fill=spk_col)
        cy = 1412
        for ln in lines:
            lb = draw.textbbox((0, 0), ln, font=f_sub)
            draw.text(((W - (lb[2] - lb[0])) // 2, cy), ln, font=f_sub, fill=(248, 250, 252, 255), stroke_width=2, stroke_fill=(5, 8, 12, 225))
            cy += 64

    ov.save(out_png, "PNG")


def build_endcard(series_title: str, ep_num: int, ep_title: str, is_finale: bool, out_png: Path) -> None:
    img = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(img)
    f1, f2, f3 = load_font(60), load_font(34), load_font(30)
    next_txt = "SEASON 1 FINALE  ·  SUBSCRIBE FOR SEASON 2" if is_finale else f"Part {ep_num + 1}  →"
    for txt, font, y, col in [
        (series_title, f1, 820, (246, 248, 250)),
        (f"EPISODE {ep_num}  ·  {ep_title.upper()}", f2, 910, (232, 190, 88)),
        (next_txt, f3, 1020, (175, 182, 190)),
    ]:
        bb = d.textbbox((0, 0), txt, font=font)
        d.text(((W - (bb[2] - bb[0])) // 2, y), txt, font=font, fill=col)
    img.save(out_png, "PNG")


def render_episode(season_data: dict, ep_data: dict) -> Path:
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    season_id = season_data["season_id"]
    series_title = season_data["series_title"]
    ep_num = ep_data["ep"]
    slug = ep_data["slug"]
    is_finale = ep_num == len(season_data["episodes"])

    SHORTS_DIR.mkdir(parents=True, exist_ok=True)
    out_mp4 = SHORTS_DIR / f"{season_id}_{slug}.mp4"

    with tempfile.TemporaryDirectory() as tmp:
        td = Path(tmp)
        shot_files: list[Path] = []
        audio_inputs: list[str] = []
        audio_mix_labels: list[str] = []
        audio_filters: list[str] = []
        t_cursor = 0.0
        dlg_idx = 0

        for s_idx, shot in enumerate(ep_data["shots"]):
            dur = float(shot["dur"])
            src_clip = resolve_shot_clip(season_id, slug, shot, td)

            ov_clean = td / f"ov_{s_idx}_clean.png"
            ov_sub = td / f"ov_{s_idx}_sub.png"
            build_subtitle_overlay(series_title, ep_num, None, None, s_idx == 0, ov_clean)
            build_subtitle_overlay(series_title, ep_num, shot.get("speaker"), shot.get("line"), s_idx == 0, ov_sub)

            line_start = float(shot.get("line_start") or 0.8)
            shot_mp4 = td / f"shot_{s_idx}.mp4"
            subprocess.run(
                [
                    ff, "-y", "-v", "error",
                    "-stream_loop", "-1", "-i", str(src_clip),
                    "-i", str(ov_clean),
                    "-i", str(ov_sub),
                    "-filter_complex",
                    f"[0:v]scale={W + 60}:{H + 60}:force_original_aspect_ratio=increase,"
                    f"crop={W}:{H}:'(iw-ow)/2+12*sin(t*1.2)':'(ih-oh)/2+8*cos(t*0.9)',fps={FPS}[bg];"
                    f"[bg][1:v]overlay=0:0:enable='lt(t,{line_start:.2f})'[v1];"
                    f"[v1][2:v]overlay=0:0:enable='gte(t,{line_start:.2f})',format=yuv420p[v]",
                    "-map", "[v]", "-t", f"{dur:.2f}",
                    "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-an", str(shot_mp4),
                ],
                check=True,
            )
            shot_files.append(shot_mp4)

            if shot.get("line"):
                wav = synthesize_line(shot["line"], td / f"dlg_{dlg_idx}.wav", voice_filter=shot.get("filter") or "clean")
                audio_inputs.extend(["-i", str(wav)])
                delay_ms = int((t_cursor + line_start) * 1000)
                audio_filters.append(f"[{dlg_idx}:a]adelay={delay_ms}|{delay_ms}[dlg{dlg_idx}]")
                audio_mix_labels.append(f"[dlg{dlg_idx}]")
                dlg_idx += 1

            t_cursor += dur

        # Hard cut-to-black endcard (1.8s)
        end_png = td / "endcard.png"
        build_endcard(series_title, ep_num, ep_data["title"], is_finale, end_png)
        end_mp4 = td / "endcard.mp4"
        subprocess.run(
            [
                ff, "-y", "-v", "error", "-loop", "1", "-i", str(end_png),
                "-vf", f"fps={FPS},fade=t=in:st=0.25:d=0.4,format=yuv420p",
                "-t", "1.8", "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-an", str(end_mp4),
            ],
            check=True,
        )
        shot_files.append(end_mp4)

        concat_txt = td / "concat.txt"
        concat_txt.write_text("\n".join(f"file '{p}'" for p in shot_files), encoding="utf-8")
        vid_all = td / "vid_all.mp4"
        subprocess.run([ff, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(vid_all)], check=True)

        # Master thriller soundscape (river + rain + 55Hz drone + cut-to-black boom + -14 LUFS)
        total_dur = t_cursor + 1.8
        boom_ms = int(t_cursor * 1000)
        audio_filters.extend(
            [
                f"anoisesrc=c=brown:r=44100:d={t_cursor:.2f},lowpass=f=650,volume=0.20[river]",
                f"anoisesrc=c=pink:r=44100:d={t_cursor:.2f},highpass=f=2200,lowpass=f=6500,volume=0.04[rain]",
                f"sine=f=55:r=44100:d={t_cursor:.2f},volume=0.10[drone]",
                f"sine=f=42:r=44100:d=1.6,afade=t=in:st=0:d=0.02,afade=t=out:st=0.15:d=1.45,volume=0.65,adelay={boom_ms}|{boom_ms}[boom]",
            ]
        )
        all_labels = ["[river]", "[rain]", "[drone]", "[boom]"] + audio_mix_labels
        audio_filters.append(
            f"{''.join(all_labels)}amix=inputs={len(all_labels)}:duration=longest:normalize=0,"
            f"loudnorm=I=-14:TP=-1.5:LRA=9,atrim=0:{total_dur:.2f}[aout]"
        )

        master_wav = td / "master.wav"
        subprocess.run(
            [ff, "-y", "-v", "error", *audio_inputs, "-filter_complex", ";".join(audio_filters), "-map", "[aout]", "-ar", "44100", "-ac", "2", str(master_wav)],
            check=True,
        )
        subprocess.run(
            [
                ff, "-y", "-v", "error", "-i", str(vid_all), "-i", str(master_wav),
                "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                "-shortest", "-movflags", "+faststart", str(out_mp4),
            ],
            check=True,
        )

    print(f"RENDERED: {out_mp4} ({out_mp4.stat().st_size // 1024} KB)")
    return out_mp4


def compile_season_longform(season_data: dict) -> Path:
    """Stitch all rendered Shorts of a season into a single Long-Form Full Season compilation."""
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    season_id = season_data["season_id"]
    ep_files = [SHORTS_DIR / f"{season_id}_{ep['slug']}.mp4" for ep in season_data["episodes"]]
    missing = [p.name for p in ep_files if not p.exists()]
    if missing:
        raise FileNotFoundError(f"Render all episodes first. Missing: {missing}")

    LONGFORM_DIR.mkdir(parents=True, exist_ok=True)
    out_mp4 = LONGFORM_DIR / f"{season_id}_full_season.mp4"
    with tempfile.TemporaryDirectory() as tmp:
        cfile = Path(tmp) / "season_concat.txt"
        cfile.write_text("\n".join(f"file '{p}'" for p in ep_files), encoding="utf-8")
        subprocess.run([ff, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(cfile), "-c", "copy", str(out_mp4)], check=True)
    print(f"COMPILED FULL SEASON: {out_mp4} ({out_mp4.stat().st_size // 1024} KB)")
    return out_mp4


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Signal Zero Studio Episode Composer")
    parser.add_argument("--season", default="s01_the_other_bank")
    parser.add_argument("--ep", type=int, help="Episode number (1..6)")
    parser.add_argument("--compile-season", action="store_true", help="Stitch all 6 episodes into 1 Long-Form film")
    args = parser.parse_args()

    season_data = json.loads((SEASONS_DIR / args.season / "season.json").read_text(encoding="utf-8"))
    if args.compile_season:
        compile_season_longform(season_data)
        return

    targets = [e for e in season_data["episodes"] if args.ep is None or e["ep"] == args.ep]
    for ep in targets:
        render_episode(season_data, ep)


if __name__ == "__main__":
    main()
