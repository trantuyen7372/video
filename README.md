# SIGNAL ZERO Studio

**Global English Multi-Series Animated Thriller & Science Studio** (YouTube Shorts + Long-Form Compilations + TikTok).

- **Season 1 (`s01_the_other_bank`):** *The Last Radio Call — The Other Bank* (6 POV mystery episodes on the Amazon at twilight; 22–28s each + Full Season Compilation).
- **Season 2 (`s02_deep_earth`):** *Deep Earth — The Mariana Descent* (6 visual science episodes from `0m` to `10,984m` Challenger Deep).

---

## Monthly Budget Allocation (\$20–\$50/month)

| Layer | Recommended Tool | Monthly Cost | Role |
| :--- | :--- | :---: | :--- |
| **AI Video Generation** | **Kling AI Standard / Pro** (or **Google Gemini Veo API**) | **\$15 – \$35** | Generates 18–36 real 5s animated 9:16 shots/month (1–2 full 6-episode seasons!) |
| **Hollywood Voiceover** | **ElevenLabs Starter** | **\$5** | Emotional whispering/tense English voice acting (30,000 chars/mo = ~40+ episodes!) |
| **Audio SFX, Subtitles & Compositing** | **Python + FFmpeg (`studio/composer.py`)** | **\$0** | Walkie-talkie bandpass filter, 15-layer rain/river/drone/boom mix, `-14 LUFS`, hard cuts & Season Long-Form stitcher |
| **Total** | | **\$20 – \$40/mo** | Studio-grade global channel targeting US/UK/EU RPM |

---

## Quick Start

```bash
# 1. Copy env template (keep keys 100% isolated from other channels)
cp .env.example .env

# 2. Test-render Episode 1 animatic right now ($0)
python3 studio/composer.py --season s01_the_other_bank --ep 1

# 3. Drop real AI video clips (Kling / Veo) into:
#    assets/clips/s01_the_other_bank/ep01_blink_twice/shot_1.mp4
#    assets/clips/s01_the_other_bank/ep01_blink_twice/shot_2.mp4
#    assets/clips/s01_the_other_bank/ep01_blink_twice/shot_3.mp4
#    Then re-run composer.py — it automatically uses your real AI clips!

# 4. After all 6 episodes are rendered, compile the Full Season Long-Form movie:
python3 studio/composer.py --season s01_the_other_bank --compile-season
```

## 90-Day Path to Million Views & YPP
1. **Weeks 1–2:** Produce & publish Season 1 (*The Last Radio Call*, 6 episodes, 3x/week) across **YouTube Shorts + TikTok + Reels**, then release the **Full Season 1 Compilation** (Long-form).
2. **Weeks 3–4:** Produce & publish Season 2 (*Deep Earth: Mariana Descent*, 6 episodes + Long-form).
3. **Months 2–3:** Double down on whichever series hits >100% Average View Percentage and highest comment velocity; aim for 1,000 subs + 10M Shorts views (or 4,000 long-form watch hours from Full Season compilations).
