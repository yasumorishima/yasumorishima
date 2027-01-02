# Yasunori Morishima (盛島康徳)
Manufacturing Engineer & Data Analyst with <!-- CAREER_YEARS_START -->19<!-- CAREER_YEARS_END --> years of experience, specializing in data analysis, open source contribution, and business automation.

[![Findy Skill Deviation](https://img.shields.io/badge/Findy_Skill_Deviation-73.0-blue)](https://findy-code.io/skills-share/f6fUT0vdoVeI4) <sub>2026-06-01時点: 73.0</sub>

[![Kaggle](https://img.shields.io/badge/Kaggle-Notebooks%20Expert-20BEFF?logo=kaggle&logoColor=white)](https://www.kaggle.com/yasunorim)
[![Zenn](https://img.shields.io/badge/Zenn-JP%20articles-3EA8FF?logo=zenn&logoColor=white)](https://zenn.dev/shogaku)
[![DEV.to](https://img.shields.io/badge/DEV.to-EN%20articles-0A0A0A?logo=devdotto&logoColor=white)](https://dev.to/yasumorishima)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-profile-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/morishima-yasunori-b70229241)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/dashboard-dark.svg">
  <img alt="At a glance: open-source, GitHub Actions automation, Kaggle and package metrics" src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/dashboard-light.svg">
</picture>

<a href="https://github.com/yasumorishima?tab=repositories"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/skyline-dark.svg">
  <img alt="3D skyline of my GitHub contributions over the last year, one bar per day" src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/skyline-light.svg">
</picture></a>

**Jump to** — [Civic tech](#️-civic-tech) · [Robotics](#-robotics--embedded) · [3D cities](#️-3d-cities) · [Baseball websites](#-baseball-websites) · [Baseball analytics](#-baseball-analytics) · [Realtime open data](#-realtime-open-data) · [Document OCR](#-document-ocr) · [Open source](#-open-source-contributions) · [Competitions](#-data--competitions) · [Mobile and web apps](#-mobile--web-apps) · [PyPI](#-pypi-packages) · [Learning projects](#-learning-projects) · [Tech stack](#️-tech-stack) · [Career](#-career) · [Patents](#-patents) · [Contact](#-contact--blog)

## 🏛️ Civic Tech

<table>
<tr>
<td align="center" width="50%" valign="top"><a href="https://mirai-gikai-yokohama.vercel.app"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/mirai-yokohama.png" height="150" alt="みらい議会＠横浜市 top page"></a><br><b><a href="https://mirai-gikai-yokohama.vercel.app">みらい議会＠横浜市</a></b> · <a href="https://github.com/yasumorishima/mirai-gikai/tree/yokohama/develop">Code</a><br><sub>Yokohama city-council bills, in plain words for residents</sub></td>
<td align="center" width="50%" valign="top"><a href="https://github.com/yasumorishima/mirai-gikai-yokohama-notes"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/mirai-yokohama-notes.svg" height="150" alt="Working notes for みらい議会＠横浜市"></a><br><b><a href="https://github.com/yasumorishima/mirai-gikai-yokohama-notes">mirai-gikai-yokohama-notes</a></b> 🔒 <i>(private, working notes)</i><br><sub>How the bills are collected and summarized</sub></td>
</tr>
</table>

## 🤖 Robotics / Embedded

<table>
<tr>
<td align="center" width="50%" valign="top"><a href="https://github.com/yasumorishima/stackchan-lab"><img src="https://raw.githubusercontent.com/yasumorishima/stackchan-lab/main/docs/media/stackchan.jpg" height="150" alt="Stack-chan, a small desk robot"></a><br><b><a href="https://github.com/yasumorishima/stackchan-lab">stackchan-lab</a></b><br><sub>A desk robot that talks and sings cheer songs</sub></td>
<td align="center" width="50%" valign="top"><a href="https://github.com/yasumorishima/rpi5-infra"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/rpi5-infra.svg" height="150" alt="The robot's Raspberry Pi 5 home server"></a><br><b><a href="https://github.com/yasumorishima/rpi5-infra">rpi5-infra</a></b> 🔒 <i>(private, config record)</i><br><sub>The robot's home server, saved so it can be rebuilt</sub></td>
</tr>
</table>

<details>
<summary>🎬 See it sing, and what it can do</summary>

<table>
<tr>
<td align="center"><img src="https://raw.githubusercontent.com/yasumorishima/stackchan-lab/main/docs/media/kyoda-cheer-song.gif" height="200" alt="Stack-chan singing a cheer song"><br><sub>Singing a cheer song</sub></td>
<td align="center"><img src="https://raw.githubusercontent.com/yasumorishima/stackchan-lab/main/docs/media/readme/can.png" width="260" alt="What it can do: weather, news, baseball, cheer songs, money, quake and typhoon alerts, trains and more"><br><sub>What it can do</sub></td>
</tr>
<tr>
<td align="center"><img src="https://raw.githubusercontent.com/yasumorishima/stackchan-lab/main/docs/media/readme/how.png" width="260" alt="How it works: you talk, the Pi at home listens, an AI thinks, looks things up, and answers by voice"><br><sub>How it works</sub></td>
<td align="center"><img src="https://raw.githubusercontent.com/yasumorishima/stackchan-lab/main/docs/media/readme/wait.png" width="260" alt="It says 'just a moment' within 1.8 seconds instead of going silent"><br><sub>Never leaves you waiting in silence</sub></td>
</tr>
</table>

</details>

<details>
<summary>🔧 Technical details</summary>

**Voice loop** — Stack-chan (`M5STACK-K151`) on a self-hosted Raspberry Pi 5 server — 22 server tools · 11 device tools over MCP · sings 14 team cheer songs and 14 for players · stock firmware

| Stage | |
| --- | --- |
| Speech in | sherpa-onnx / ReazonSpeech, on the Pi |
| Reply | hosted 120B model, free tier |
| Speech out | Open JTalk on the Pi (0.27s / sentence), tuned for a small speaker |
| Tools | weather, markets, single stocks, news, Wikipedia, quake / typhoon, trains, baseball, cheer songs, … |
| Device tools | camera, head, LED, volume, screen, battery |
| Interrupting | server stops audio and listens at a silent point |
| Latency | spoken sentence by sentence while the reply streams |
| Shipping | Pi polls `main`, tests on staging, swaps in, rolls back on failure |

**What went wrong, and what it turned out to be**

| Symptom | Cause |
| --- | --- |
| Pairing failed (`No devices found`) | factory firmware nine releases behind; USB was the only way in |
| Kept talking to the stock server | hand-written NVS key padded with `0xFF` instead of `0x00` |
| OOM-killed at 7GB, twice | VAD never fired on an always-streaming mic |
| Speech in slow motion | some real sentences synthesise slow; the server re-splits them |
| Rhythm would not come back | the measuring method was the limit; timed against note onsets, it sings |
| Speech quieter than singing | speech energy sits below 500Hz, which the speaker cannot play |

More in the [server notes](https://github.com/yasumorishima/stackchan-lab/tree/main/server#readme).

Write-up: [stackchan-lab](https://github.com/yasumorishima/stackchan-lab#readme) · [stackchan-logs](https://github.com/yasumorishima/stackchan-logs) 🔒 *(private, server logs)* · [stackchan-cache](https://github.com/yasumorishima/stackchan-cache) 🔒 *(private, song cache)*

`M5Stack CoreS3 (ESP32-S3) / Raspberry Pi 5 / Python (aiohttp, WebSocket) / sherpa-onnx + ReazonSpeech / Open JTalk / MCP / Opus`

**rpi5-infra** — config record for the robot's Pi 5, so it can be rebuilt after an SD failure.

| | |
| --- | --- |
| Recorded | firewall, systemd units, cron, listening ports, running services |
| Left out | secrets and credential files |

`Raspberry Pi OS / systemd / ufw / cron / Tailscale`

</details>

---

## 🖨️ 3D Printing

<table>
<tr>
<td align="center" width="50%" valign="top"><a href="https://github.com/yasumorishima/3d-prints"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/prints.webp" height="150" alt="3D models of a Yokohama high school and Yokohama Stadium, and a printed bookend"></a><br><b><a href="https://github.com/yasumorishima/3d-prints">3d-prints</a></b><br><sub>What I designed and printed, with links to the original models</sub></td>
<td align="center" width="50%" valign="top"><a href="https://github.com/yasumorishima/3d-prints-private"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/3d-prints-private.svg" height="150" alt="Private 3D models"></a><br><b><a href="https://github.com/yasumorishima/3d-prints-private">3d-prints-private</a></b> 🔒 <i>(private, models I can't share)</i><br><sub>Downloaded models and personal measurements</sub></td>
</tr>
</table>

`FlashForge Adventurer 3 / FlashPrint / PLA · ABS`

---

## 🏙️ 3D Cities

<table>
<tr>
<td align="center" width="50%" valign="top"><a href="https://github.com/yasumorishima/plateau-3d"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/plateau-fly.webp" width="400" alt="Flying over Minato Mirai at sunset, Asakusa by day and Tokyo Tower at night, all in 3D"></a><br><b><a href="https://github.com/yasumorishima/plateau-3d">plateau-3d</a></b> · <a href="https://yasumorishima.github.io/plateau-3d/">▶ Fly</a><br><sub>Fly over 64 places in 51 Japanese cities, by day, at sunset or at night</sub></td>
<td align="center" width="50%" valign="top"><a href="https://github.com/yasumorishima/plateau-3d#街を歩く横浜関内"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/plateau-walk.webp" width="400" alt="A seagull walks through Kannai, Yokohama, then the water of the assumed tsunami rises around it"></a><br><b><a href="https://github.com/yasumorishima/plateau-3d#街を歩く横浜関内">Walk in Yokohama</a></b> · <a href="https://yasumorishima.github.io/plateau-3d/walk.html">▶ Walk</a><br><sub>Walk as a seagull and see assumed flood depths and shelters (for reference only)</sub></td>
</tr>
</table>

<sub>Made from 3D city models (Project PLATEAU, MLIT) and GSI tiles.</sub>

`Project PLATEAU / 3D Tiles / three.js`

---

## ⚾ Baseball Websites

<table>
<tr>
<td align="center" width="50%" valign="top"><a href="https://github.com/yasumorishima/minami-baseball-ob-docs"><img src="https://raw.githubusercontent.com/yasumorishima/minami-baseball-ob-docs/main/screenshots/top-pc.png" height="150" alt="Minami Baseball OB site, top page"></a><br><b><a href="https://github.com/yasumorishima/minami-baseball-ob-docs">Minami Baseball OB</a></b> · <a href="https://minami-baseball-ob.vercel.app/">▶ Site</a><br><sub>Alumni association site, game records back to 1955</sub></td>
<td align="center" width="50%" valign="top"><a href="https://github.com/yasumorishima/yokohama-funnies-docs"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/yokohama-funnies.jpg" height="150" alt="Yokohama Funnies team site, top page"></a><br><b><a href="https://github.com/yasumorishima/yokohama-funnies-docs">Yokohama Funnies</a></b> · <a href="https://yokohama-funnies.vercel.app/">▶ Site</a><br><sub>Amateur baseball team site with player stats</sub></td>
</tr>
</table>

<details>
<summary>📸 More screenshots</summary>

<a href="https://minami-baseball-ob.vercel.app/"><img src="https://raw.githubusercontent.com/yasumorishima/minami-baseball-ob-docs/main/screenshots/results.png" width="240" alt="Minami Baseball OB game results page"></a>

<sub>Minami Baseball OB: game results back to 1955</sub>

</details>

<details>
<summary>🔧 Technical details</summary>

**[Minami Baseball OB](https://minami-baseball-ob.vercel.app/)** (in production) — <!--ob:active_users-->11<!--/ob--> active users · <!--ob:pages-->50<!--/ob--> pages · <!--ob:db_tables-->23<!--/ob--> DB tables · <!--ob:e2e_tests-->19<!--/ob--> e2e tests · <!--ob:cost-->¥0<!--/ob-->/mo (<!--ob:ts_files-->180<!--/ob--> files, <!--ob:loc-->~24500<!--/ob--> LOC)

- **5-tier RBAC**: Next.js Proxy + Supabase RLS
- **Member pipeline**: Google Form → Apps Script → GitHub Actions → Supabase; no names in Git
- **Custom CMS**: editors, soft delete, change history, audit logs
- **<!--ob:senseki-->686<!--/ob--> match records** (1955–present)
- **Security**: RLS on all tables, CODEOWNERS, secret scanning
- **Silent-fail monitoring**: hourly health check, auto-opened issues, email alerts

**[Technical Documentation](https://github.com/yasumorishima/minami-baseball-ob-docs)**

<!-- STACK_MINAMI_START -->`Next.js 16 / TypeScript 5.9 / Tailwind CSS 4 / Supabase / Vercel / GitHub Actions / Google Apps Script / GA4`<!-- STACK_MINAMI_END -->

**[Yokohama Funnies](https://yokohama-funnies.vercel.app/)** (in production) — forked from Minami Baseball OB — <!--fn:players-->23<!--/fn-->-player roster · <!--fn:pages-->55<!--/fn--> pages · <!--fn:db_tables-->41<!--/fn--> DB tables · <!--fn:e2e_tests-->19<!--/fn--> e2e tests · <!--fn:cost-->¥0<!--/fn-->/mo (<!--fn:ts_files-->191<!--/fn--> files, <!--fn:loc-->~28200<!--/fn--> LOC)

- **5-tier RBAC** with Google OAuth
- **Approve by merge**: a form request becomes a PR; merging grants the role
- **Stats schema**: per-game batting / pitching / attendance → 打率 / OPS / ERA / WHIP
- **Stat input**: spreadsheet migration, then scorebook photos read by Claude Code (Opus 5.5) and checked by arithmetic before saving
- **Security & monitoring**: RLS, gitleaks, hourly health check

**[Technical Documentation](https://github.com/yasumorishima/yokohama-funnies-docs)** · **[Scorebook → stats how-to (JP)](https://github.com/yasumorishima/baseball-scorebook-ocr-docs/blob/main/stats-from-scorebook.md)** · [Runbook](https://github.com/yasumorishima/yokohama-funnies/blob/main/docs/scorebook-to-stats.md) 🔒

<!-- STACK_FUNNIES_START -->`Next.js 16 / TypeScript 5.9 / Tailwind CSS 4 / Supabase / Vercel / GitHub Actions / Google Apps Script`<!-- STACK_FUNNIES_END -->

</details>

---

## ⚾ Baseball Analytics

<table>
<tr>
<td align="center" width="55%" valign="top"><a href="https://github.com/yasumorishima/mlb-statcast-visualization"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/pitch3d.gif" height="220" alt="Rotating 3D view of Yoshinobu Yamamoto's four-seam, splitter and curveball paths in 2026"></a><br><sub>Real pitch paths from Statcast: they leave the hand together and arrive about a foot apart</sub></td>
<td align="center" width="45%" valign="top"><a href="https://github.com/yasumorishima/baseball-cv"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/cv.webp" height="220" alt="3D replay of a pitch made from one phone video, with the elbow angle and stride length"></a><br><b><a href="https://github.com/yasumorishima/baseball-cv">Phone video → 3D replay</a></b> · <a href="https://yasumorishima.github.io/baseball-cv/replay.html">▶ Turn it</a><br><sub>One phone clip of a pitch, turned into 3D</sub></td>
</tr>
</table>

<table>
<tr>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/mlb-win-probability"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/winprob.webp" height="120" alt="A walk-off home run replayed in a 3D ballpark while the win probability goes from 29% to 100%"></a><br><b><a href="https://github.com/yasumorishima/mlb-win-probability">MLB Win Probability</a></b> · <a href="https://yasumorishima.github.io/mlb-win-probability/">▶ App</a><br><sub>Games replayed in 3D, with win chances play by play</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/npb-prediction"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/npb.webp" height="120" alt="Predicted and real wins of the 12 NPB teams as columns in 3D ballparks"></a><br><b><a href="https://github.com/yasumorishima/npb-prediction">NPB Prediction</a></b> · <a href="https://yasumorishima.github.io/npb-prediction/">▶ App</a><br><sub>Season forecasts, checked against the real 2026 results</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/wbc-scouting"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/wbc.webp" height="120" alt="The go-ahead double of the WBC 2026 final replayed in 3D"></a><br><b><a href="https://github.com/yasumorishima/wbc-scouting">WBC 2026 Scouting</a></b> · <a href="https://yasumorishima.github.io/wbc-scouting/">▶ App</a><br><sub>All 47 games replayed in 3D</sub></td>
</tr>
<tr>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/mlb-statcast-visualization"><img src="https://raw.githubusercontent.com/yasumorishima/mlb-statcast-visualization/main/update-2026/kikuchi_2026.gif" height="120" alt="Yusei Kikuchi pitch mix by year"></a><br><b><a href="https://github.com/yasumorishima/mlb-statcast-visualization">Statcast Analyses</a></b><br><sub>How Japanese MLB pitchers changed</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/baseball-bayes"><img src="https://raw.githubusercontent.com/yasumorishima/baseball-bayes/main/aging/curve.gif" height="120" alt="Aging curve animation"></a><br><b><a href="https://github.com/yasumorishima/baseball-bayes">Aging Curve</a></b><br><sub>How hitters rise and fall with age</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/mlb-pitch-forecast"><img src="https://raw.githubusercontent.com/yasumorishima/mlb-pitch-forecast/main/docs/images/example_prediction.png" height="120" alt="Next pitch prediction chart"></a><br><b><a href="https://github.com/yasumorishima/mlb-pitch-forecast">Next-Pitch Forecast</a></b><br><sub>Guessing the next pitch type</sub></td>
</tr>
<tr>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/mlb-bat-tracking-dashboard"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/bat.webp" height="120" alt="Ohtani, Judge and an average hitter swinging side by side in 3D"></a><br><b><a href="https://github.com/yasumorishima/mlb-bat-tracking-dashboard">Bat Tracking</a></b> · <a href="https://yasumorishima.github.io/mlb-bat-tracking-dashboard/">▶ App</a><br><sub>Swings compared side by side in 3D</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/baseball-mlops"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/mlops.webp" height="120" alt="Player forecasts for 2026 dropping as balls where the real result landed"></a><br><b><a href="https://github.com/yasumorishima/baseball-mlops">Baseball MLOps</a></b> · <a href="https://yasumorishima.github.io/baseball-mlops/">▶ App</a><br><sub>Next-season forecasts, checked against 2026</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/pitching-pose-one-camera"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/pose.gif" height="120" alt="Pitching skeleton from one camera"></a><br><b><a href="https://github.com/yasumorishima/pitching-pose-one-camera">Pitching Pose</a></b><br><sub>Pitching form from one video</sub></td>
</tr>
</table>

<details>
<summary>🔧 All projects, results and articles (5 groups)</summary>

<details>
<summary>About this section</summary>

Organised like a club's data-science group. MLB Statcast and public NPB stats, free tiers only; forecasts are pre-registered.

</details>

### 1. Strategy & In-Game Decisions

<details>
<summary>4 projects — Win Probability · Team Simulation · Next-Pitch · Pitch × Swing</summary>

| Project | What it answers | Links |
|---|---|---|
| **[MLB Win Probability Engine](https://github.com/yasumorishima/mlb-win-probability)** | Win probability from 915K plate appearances + a Claude bench coach | [Live](https://yasumorishima.github.io/mlb-win-probability/) · [Result](https://github.com/yasumorishima/mlb-win-probability/blob/master/research/steal_claude/RESULTS.md) |
| **[NPB Team Simulation](https://github.com/yasumorishima/npb-prediction)** | Monte Carlo season simulation | [Live](https://yasumorishima.github.io/npb-prediction/) · [Result](https://github.com/yasumorishima/npb-prediction/blob/main/data/backtest/2026_team_result.md) |
| **[Next-Pitch Forecast](https://github.com/yasumorishima/mlb-pitch-forecast)** | Which pitch type comes next? Beats usage tables for 97.5% of pitchers | [Results](https://github.com/yasumorishima/mlb-pitch-forecast/blob/main/RESULTS.md) |
| **[Pitch Shape × Swing Shape](https://github.com/yasumorishima/kaggle-datasets/tree/matchup-diag/pitch-swing-matchup)** *(in progress)* | Does pitch shape vs swing shape change the outcome? | [Plan & results](https://github.com/yasumorishima/kaggle-datasets/tree/matchup-diag/pitch-swing-matchup) |

</details>

**Tracking-data player evaluation** — <!-- MLB_STATS_START -->11 analyses<!-- MLB_STATS_END --> of Japanese MLB pitchers and Ohtani.

<details>
<summary>All analyses</summary>

| Analysis | Key Finding | Article |
|----------|-------------|---------|
| **Kikuchi Slider Revolution (2019-2025)** | SL 17%→37% after Astros trade | [Zenn](https://zenn.dev/shogaku/articles/kikuchi-slider-revolution-2019-2025) / [DEV.to](https://dev.to/yasumorishima/yusei-kikuchis-pitching-evolution-a-statcast-analysis-2019-2025-2a4a) / [Kaggle](https://www.kaggle.com/code/yasunorim/yusei-kikuchi-slider-revolution-2019-2025) |
| **Senga Ghost Fork (2023-2025)** | FO whiff rate 58%→39% | [Zenn](https://zenn.dev/shogaku/articles/senga-ghost-fork-analysis-2023-2025) / [DEV.to](https://dev.to/yasumorishima/kodai-sengas-ghost-fork-analyzed-with-statcast-data-2023-2025-1k1d) / [Kaggle](https://www.kaggle.com/code/yasunorim/kodai-senga-ghost-fork-analysis-2023-2025) |
| **Imanaga 2nd Year (2024-2025)** | 3-pitch concentration (97%) | [Zenn](https://zenn.dev/shogaku/articles/imanaga-2nd-year-analysis-2024-2025) / [DEV.to](https://dev.to/yasumorishima/shota-imanagas-sophomore-year-what-statcast-data-reveals-2024-2025-235) / [Kaggle](https://www.kaggle.com/code/yasunorim/imanaga-rookie-to-sophomore-pitching) |
| **Darvish Evolution (2021-2025)** | SL/ST halved, CU became putaway pitch | [Zenn](https://zenn.dev/shogaku/articles/darvish-pitching-evolution-2021-2025) / [DEV.to](https://dev.to/yasumorishima/yu-darvishs-pitching-evolution-2021-2025-a-statcast-data-analysis-fij) / [Kaggle](https://www.kaggle.com/code/yasunorim/yu-darvish-pitching-evolution-2021-2025) |
| **Ohtani Spray Chart** | pybaseball's spraychart() in one line | [Zenn](https://zenn.dev/shogaku/articles/pybaseball-spraychart-builtin) |
| **Ohtani Heatmap** | Stadium in matplotlib + hit density | [Zenn](https://zenn.dev/shogaku/articles/pybaseball-spraychart-matplotlib) |
| **2022-2024 analyses (5)** | WBC 2023, Ohtani 2022-2023, 2024 HR race | [Folder](https://github.com/yasumorishima/mlb-statcast-visualization/tree/main/analyses-2022-2024) |
| **2026 update** | Four pitchers' arsenals 2019-2026 as GIFs | [Folder](https://github.com/yasumorishima/mlb-statcast-visualization/tree/main/update-2026) |

</details>

### 2. Scouting & Player Development

<details>
<summary>6 projects — NPB Prediction · Foreign Players · Aging Curve · KPI Carry-over · Condition · Jev</summary>

| Project | What it answers | Links |
|---|---|---|
| **[NPB Season Prediction](https://github.com/yasumorishima/npb-prediction)** | Player projections: Bayesian ensemble (Marcel + Stan/Ridge + ML) | [Live](https://yasumorishima.github.io/npb-prediction/) · Article [JP](https://zenn.dev/shogaku/articles/npb-bayes-integration-production) / [EN](https://dev.to/yasumorishima/adding-bayesian-ensemble-monte-carlo-to-an-npb-prediction-app-58po) |
| **[NPB Foreign Player Study](https://github.com/yasumorishima/npb-foreign-statcast)** | Does MLB Statcast predict a foreign player's first NPB season? | [Repo](https://github.com/yasumorishima/npb-foreign-statcast) |
| **[Aging Curve & Development Tracker](https://github.com/yasumorishima/baseball-bayes)** | Stan aging model + each hitter against his expected band | [Repo](https://github.com/yasumorishima/baseball-bayes) · [Tracker](https://github.com/yasumorishima/baseball-bayes/tree/main/development) |
| **[Which KPIs Carry Over](https://github.com/yasumorishima/mlb-data-pipeline)** | Which numbers repeat next season? Skill does, luck does not | Article [JP](https://qiita.com/ussu_ussu_ussu/items/81b75c0020bf2e1d84f3) / [EN](https://dev.to/yasumorishima/does-a-pitchs-performance-carry-over-to-next-season-whiff-rate-vs-run-value-on-8022-mlb-pairs-bj) |
| **[Player Condition Monitoring](https://github.com/yasumorishima/kaggle-datasets#4-mlb-statcast--bat-tracking-2024-2026)** | Can an injury be seen early? Arm IL signal found (AUC 0.61) | [Ohtani](https://www.kaggle.com/code/yasunorim/ohtani-2026-could-the-slump-be-seen-early) / [All hitters](https://www.kaggle.com/code/yasunorim/ohtani-2026-pattern-across-every-mlb-hitter) / [Anomaly](https://www.kaggle.com/code/yasunorim/do-hitters-drift-from-normal-before-the-il) |
| **[Jev as a Baseball Prior](https://github.com/yasumorishima/jev-baseball)** | Can a decision-only AI forecast next-season wOBA zero-shot? | Article [JP](https://qiita.com/ussu_ussu_ussu/items/cc28f711396515c1fb31) / [EN](https://dev.to/yasumorishima/asking-a-decision-only-ai-typesafe-jev-to-forecast-next-seasons-hitting-worth-about-20-to-50-360k) |

</details>

<details>
<summary>Prediction accuracy & details</summary>

| System | Key Metric | Articles |
|--------|-----------|----------|
| **NPB 2026** | Final 2026 check: closer than each player's last season; not distinguishable from Marcel | [JP](https://zenn.dev/shogaku/articles/npb-bayes-integration-production) / [EN](https://dev.to/yasumorishima/adding-bayesian-ensemble-monte-carlo-to-an-npb-prediction-app-58po) |
| **NPB 2026 Teams** | Median-wins MAE 5.83; win ranges too narrow | [Result](https://github.com/yasumorishima/npb-prediction/blob/main/data/backtest/2026_team_result.md) |
| **NPB 2026 Foreign Arrivals** | Fixed in advance, scored once: Statcast process stats closer for the 6 hitters, not for the 9 pitchers; too few players to confirm | [Result](https://github.com/yasumorishima/npb-foreign-statcast#readme) |
| **NPB 2021 Backtest** | MAE **10.90W** | [Repo](https://github.com/yasumorishima/npb-prediction/tree/main/research/2021-backtest) |
| **MLB WP Engine** | Held-out 2026 Brier 0.158 | [Live](https://yasumorishima.github.io/mlb-win-probability/) |
| **MLB Aging Curve** | 2026 test: better than the same model without aging; not distinguishable from Marcel (2025: neither) | [Result](https://github.com/yasumorishima/baseball-bayes/blob/main/aging/RESULTS_2026.md) |
| **Baseball MLOps** | 2026 out-of-sample: wOBA MAE .0270 (Marcel .0285) / xFIP MAE 0.449 (Marcel 0.483) | [Live](https://yasumorishima.github.io/baseball-mlops/) |

</details>

### 3. Delivery to Staff: Dashboards & Apps

<details>
<summary>4 tools — Scouting Dashboards · WBC 2026 · Bat Tracking · Amateur Stats</summary>

| Tool | For whom / what | Links |
|---|---|---|
| **Scouting dashboards** | Leaderboards and pitch reliability on the dbt marts | [Looker](https://lookerstudio.google.com/reporting/9c1d9fa2-c796-45a0-85de-633a888c4fd9) · [Tableau](https://public.tableau.com/app/profile/y.m7878/viz/MLBScoutingDashboard/1) |
| **[WBC 2026 Scouting](https://github.com/yasumorishima/wbc-scouting)** | Tournament results next to each player's MLB data | [Site](https://yasumorishima.github.io/wbc-scouting/) / [Japan](https://yasumorishima.github.io/wbc-scouting/#team/JPN) |
| **[MLB Bat Tracking Dashboard](https://github.com/yasumorishima/mlb-bat-tracking-dashboard)** | Leaderboard, comparison, lineup builder | [Live](https://yasumorishima.github.io/mlb-bat-tracking-dashboard/) |
| **Amateur team stats** | Real team stats read from paper scorebooks | [Site](https://yokohama-funnies.vercel.app/) · [How-to (JP)](https://github.com/yasumorishima/baseball-scorebook-ocr-docs/blob/main/stats-from-scorebook.md) · [Runbook](https://github.com/yasumorishima/yokohama-funnies/blob/main/docs/scorebook-to-stats.md) 🔒 |

</details>

### 4. MLOps & Data Platform

<details>
<summary>5 projects — Data Pipeline · Pitch API · Baseball MLOps · savant-extras · Kaggle Datasets</summary>

| Project | What it does | Links |
|---|---|---|
| **[MLB Data Pipeline](https://github.com/yasumorishima/mlb-data-pipeline)** | Public HF dataset, refreshed weekly + dbt / DuckDB marts | [HF Dataset](https://huggingface.co/datasets/yasumorishima/mlb-stats) |
| **[Next-Pitch Forecast API](https://github.com/yasumorishima/mlb-pitch-forecast#api)** | Free JSON API, refreshed daily in season | [API](https://mlb-pitch-forecast.vercel.app/api/predict) |
| **[Baseball MLOps Pipeline](https://github.com/yasumorishima/baseball-mlops)** | Forecasts fixed before 2026, scored once, shown in 3D | [Live](https://yasumorishima.github.io/baseball-mlops/) |
| **[savant-extras](https://github.com/yasumorishima/savant-extras)** | PyPI package for Baseball Savant leaderboards | [PyPI](https://pypi.org/project/savant-extras/) |
| **Gated Kaggle datasets** | Statcast + bat tracking (2.14M pitches), published only when checks pass | [Statcast](https://www.kaggle.com/datasets/yasunorim/mlb-statcast-bat-tracking-2024-2025) |

</details>

### 5. Unstructured Data: Vision & Language

**[Baseball Skeleton Analysis](https://github.com/yasumorishima/baseball-cv)** — 3D skeletons from Driveline OpenBiomechanics C3D data

<table>
<tr>
<td align="center"><b>Pitching Skeleton (3D C3D)</b></td>
<td align="center"><b>Hitting Skeleton (3D C3D)</b></td>
</tr>
<tr>
<td><img src="https://raw.githubusercontent.com/yasumorishima/baseball-cv/master/data/output/skeleton_pitching_anim.gif" width="400"></td>
<td><img src="https://raw.githubusercontent.com/yasumorishima/baseball-cv/master/data/output/skeleton_hitting_anim.gif" width="400"></td>
</tr>
</table>

<img src="https://raw.githubusercontent.com/yasumorishima/baseball-cv/master/data/output/published/bat_path.gif" width="600" alt="3D bat path of one professional hitter's swing, coloured by bat speed">

[3D bat path](https://github.com/yasumorishima/baseball-cv#バットの軌道-3d--3d-bat-path-bat_path-2026-12-24) of one professional hitter's swing, from motion-capture markers on the bat (not estimated from video). Just before contact: bat speed 117 km/h, attack angle +3°, bat tilt −36°.

**Try it with your own phone clip:** one pitching video → a 3D replay you can turn in the browser. [How to film and use it (JP)](https://yasumorishima.github.io/baseball-cv/), nothing to install.

<details>
<summary>Finding & articles</summary>

100 pitchers: faster torso rotation, more layback and a stronger front-leg push go with faster pitches; stride length was not shown to ([analysis](https://github.com/yasumorishima/baseball-cv#what-goes-with-ball-speed)). Bug fix [PR #384](https://github.com/pyomeca/ezc3d/pull/384) to ezc3d. [Article (JP)](https://zenn.dev/shogaku/articles/baseball-cv-skeleton-biomechanics) / [Article (EN)](https://dev.to/yasumorishima/3d-skeleton-detection-from-baseball-motion-capture-data-with-driveline-c3d-29ja)

</details>

**[One-Camera Pitching Pose](https://github.com/yasumorishima/pitching-pose-one-camera)** — how much of a throw one camera can measure, scored against Theia3D (8 synchronized 360 fps cameras, Driveline OpenBiomechanics)

<img src="https://raw.githubusercontent.com/yasumorishima/pitching-pose-one-camera/main/results/score/one_camera_skeleton.gif" width="600">

Knee-flexion RMSE 2.6–4.2° from the best angle (front-right) but 19–28° from directly behind; elbow-flexion RMSE 14–41° from every single camera. Every setting frozen in one commit, then scored once. One throw, one athlete.

Real phone clips (pitcher and batter): [video-pose-eval](https://github.com/yasumorishima/video-pose-eval) 🔒 *(private, clips, labels and evaluation)*

Also in baseball-cv: [comparison with professional players](https://github.com/yasumorishima/baseball-cv#compare-with-professional-players-compare_to_prospy) and a release-frame check on [167 broadcast pitch clips](https://github.com/yasumorishima/baseball-cv#how-far-to-trust-it).

<details>
<summary>Method</summary>

2D keypoints (RTMPose) and a 3D lift (MotionBERT-Lite) per camera vs Theia3D and a 7-camera RANSAC triangulation (2.0 cm from Theia). Release frame re-checked on video (975, not the stated 950). Each check verified with planted defects. Data: OpenBiomechanics / Driveline Baseball, CC BY-NC-SA 4.0.

</details>

- **Handwritten scorebook reading** — see [Document OCR](#-document-ocr)
- **[Ask the marts in Japanese](https://github.com/yasumorishima/stackchan-lab/blob/main/server/mlb_ask.py)** — spoken MLB questions → DuckDB, on Stack-chan

</details>

---

## 🌍 Realtime Open Data

<table>
<tr>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/japan-geohazard-monitor"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/geohazard.webp" height="120" alt="Turning 3D map of earthquakes under Japan"></a><br><b><a href="https://github.com/yasumorishima/japan-geohazard-monitor">Japan Geohazard Monitor</a></b><br><sub>Research on forecasting big earthquakes</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/hormuz-ship-tracker"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/ship.webp" height="120" alt="3D map of radar detections in the Strait of Hormuz"></a><br><b><a href="https://github.com/yasumorishima/hormuz-ship-tracker">Persian Gulf Ship Tracker</a></b> · <a href="https://yasumorishima.github.io/hormuz-ship-tracker/">▶ App</a><br><sub>Ships seen by radio and satellite radar</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/japan-wildlife-sightings"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/wildlife.webp" height="120" alt="Turning 3D map of wildlife sightings around Akita, taller columns where there were more"></a><br><b><a href="https://github.com/yasumorishima/japan-wildlife-sightings">Wildlife Sightings</a></b> · <a href="https://yasumorishima.github.io/japan-wildlife-sightings/">▶ App</a><br><sub>Bear sightings across Japan on one map</sub></td>
</tr>
<tr>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/earth-vital-signs"><img src="https://raw.githubusercontent.com/yasumorishima/earth-vital-signs/charts/globe.gif" height="120" alt="Turning globe showing where the sea is warmer or colder than normal"></a><br><b><a href="https://github.com/yasumorishima/earth-vital-signs">Earth Vital Signs</a></b> · <a href="https://yasumorishima.github.io/earth-vital-signs/globe.html">▶ App</a><br><sub>Sea ice, CO2 and temperature, daily</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/japan-road-traffic"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/road.webp" height="120" alt="Turning 3D map of traffic across Japan through a workday"></a><br><b><a href="https://github.com/yasumorishima/japan-road-traffic">Japan Road Traffic</a></b> · <a href="https://yasumorishima.github.io/japan-road-traffic/">▶ App</a><br><sub>A day of highway traffic, animated</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/realtime-open-data"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/geo.png" height="120" alt="Japan earthquake map"></a><br><b><a href="https://github.com/yasumorishima/realtime-open-data">All open-data projects</a></b><br><sub>Index of every realtime project</sub></td>
</tr>
</table>

<details>
<summary>🔧 Details, evaluation and data notes</summary>

<table>
<tr>
<td align="center"><a href="https://github.com/yasumorishima/japan-geohazard-monitor"><b>Japan Geohazard Monitor</b></a></td>
<td align="center"><a href="https://github.com/yasumorishima/hormuz-ship-tracker"><b>Persian Gulf Ship Tracker</b></a></td>
</tr>
<tr>
<td><a href="https://github.com/yasumorishima/japan-geohazard-monitor"><img src="https://raw.githubusercontent.com/yasumorishima/japan-geohazard-monitor/master/docs/screenshot.png" width="420"></a></td>
<td><a href="https://github.com/yasumorishima/hormuz-ship-tracker"><img src="https://raw.githubusercontent.com/yasumorishima/hormuz-ship-tracker/master/docs/screenshot.png" width="420"></a></td>
</tr>
<tr>
<td>Telling Japan's first (isolated) mainshocks from quiet days: AUC 0.781, goal 0.90 + monitoring dashboard</td>
<td>Vessel tracking via AIS + Sentinel-1 radar, all on GitHub Actions · <a href="https://yasumorishima.github.io/hormuz-ship-tracker/">map</a></td>
</tr>
</table>

`Real-time API / WebSocket → SQLite → FastAPI + Leaflet.js` — [All projects](https://github.com/yasumorishima/realtime-open-data)

**[Earth Vital Signs](https://github.com/yasumorishima/earth-vital-signs)** — sea ice, CO2, temperature, El Niño, rebuilt daily

**[Japan Road Traffic](https://github.com/yasumorishima/japan-road-traffic)** — ~2,000 highway counters, archived daily before the source drops them

**[Japan Geohazard Monitor](https://github.com/yasumorishima/japan-geohazard-monitor)** — Earthquake prediction research

<details>
<summary>Evaluation and the Kumamoto InSAR result</summary>

| Japan's first (isolated) M5+ mainshocks against quiet days | AUC |
| --- | --- |
| 2003-2024, every quiet day counted | **0.781** |
| 2025-2026, two years that played no part in building the model | 0.790 (0.746-0.829) |
| map of where quakes happened before, alone (1998-2024) | 0.759 |

- **Target**: the first earthquake, an isolated M5+ with nothing as large before it nearby; goal AUC 0.90. Until 2026-12 the test ran worldwide on M6+ (0.778); that is a past record. Older 0.90-0.92 figures were pooled with aftershocks and are not sudden-mainshock skill
- **Evaluation**: tested year by year with only the years before each test, on the Japan Meteorological Agency catalogue. Research, not a warning service
- **Rules**: pre-registered, frozen scripts, compared against permutation floors — [RESEARCH-LOG.md](https://github.com/yasumorishima/japan-geohazard-monitor/blob/master/RESEARCH-LOG.md)
- **Data**: public HF dataset, weekly CI; licensed inputs in [geohazard-restricted-inputs](https://github.com/yasumorishima/geohazard-restricted-inputs) 🔒 *(private, licensed inputs)*
- **InSAR**: 2026 Kumamoto M7.1 displacement from Sentinel-1 ([details](https://github.com/yasumorishima/japan-geohazard-monitor/tree/master/research/kumamoto2026_insar))

</details>

**[Japan Wildlife Sightings](https://github.com/yasumorishima/japan-wildlife-sightings)** — Bear and wildlife sighting open data, normalized · [map](https://yasumorishima.github.io/japan-wildlife-sightings/)

<details>
<summary>What is collected, and what is withheld</summary>

- **40 sources, about 103,000 records** in one schema (2026-12), rebuilt daily
- **Only what licences allow is published** (about 56,800 records, 2026-12) — [docs/licenses.md](https://github.com/yasumorishima/japan-wildlife-sightings/blob/main/docs/licenses.md)
- **Map**: MapLibre GL JS over GSI tiles, no external CDN

</details>

</details>

---

## 🧾 Document OCR

<table>
<tr>
<td align="center" width="50%" valign="top"><a href="https://github.com/yasumorishima/baseball-scorebook-reader"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/score.gif" height="150" alt="Reading a handwritten scorebook"></a><br><b><a href="https://github.com/yasumorishima/baseball-scorebook-reader">Scorebook Reader</a></b><br><sub>Photo of a paper scorebook → stats</sub></td>
<td align="center" width="50%" valign="top"><a href="https://github.com/yasumorishima/document-extraction-lab"><img src="https://raw.githubusercontent.com/yasumorishima/document-extraction-lab/main/topics/glyph-table/images/blog/fig-problem-en.png" height="150" alt="A normal PDF next to one with no text inside"></a><br><b><a href="https://github.com/yasumorishima/document-extraction-lab">Document Extraction Lab</a></b><br><sub>Reading PDFs whose text cannot be copied</sub></td>
</tr>
</table>

<details>
<summary>🖼 How the PDF reader works</summary>

<img src="https://raw.githubusercontent.com/yasumorishima/document-extraction-lab/main/topics/glyph-table/images/blog/fig-flow-en.png" width="420" alt="Collect glyph shapes, group them, four AI models name each group, a person checks disagreements, then every month is a table lookup">

</details>

<details>
<summary>🔧 Technical details and results</summary>

<details>
<summary>Approach</summary>

Scorebooks: Claude reads each column and the rules of baseball check the result. PDFs: a glyph table, no generative model at run time, so the same page always reads the same.

</details>

### [Handwritten Scorebook OCR](https://github.com/yasumorishima/baseball-scorebook-reader) *(open source, active)*

<details>
<summary>Where it stands</summary>

Paper scorebook photos → line score and batting stats · Claude reads one inning column at a time · a person checks the marked cells

| 33 sheets, one team, one printed form (2026-10-21) | Match |
| --- | --- |
| Plate-appearance results, cell by cell | 859 / 941 = **91%** |
| Runs scored, cell by cell | 913 / 923 = 99% |
| Whole line score, every inning right | 25 / 33 sheets |

Before 2026-10 the reader was my own OpenCV + constraint solver, on a Raspberry Pi 5:

| Configuration | Score |
| --- | --- |
| Default at the time | 366 / 396 = **92%** |
| No grid facts handed over | 363 / 396 = 92% |
| Every recognition in-house | 321 / 396 = 81% (with ledger), **283 / 396 = 71%** (none) |
| Hardest mark class: template → + solver | 76% → **93%** |
| Consecutive held-out sheets | 31 |
| Paid vision model on the same corners | 370 / 396 = 93% |
| Real output | my team's 2026 batting stats |

</details>

<details>
<summary>What the last rounds of the old reader changed</summary>

| Change | Result |
| --- | --- |
| Inning columns read off the paper, not the ledger | truth reachable on all 31 sheets (was 3) |
| "Max three outs per inning" made a price, not a gate | +36 corners in-house |
| Adversarial review of that claim | first run was mis-flagged; re-measured |
| Nine fixes for spurious marks | all null |

</details>

Code: [baseball-scorebook-reader](https://github.com/yasumorishima/baseball-scorebook-reader) (MIT) · Write-up: [docs](https://github.com/yasumorishima/baseball-scorebook-ocr-docs) · [Notation guide](https://github.com/yasumorishima/baseball-scorebook-ocr-docs/blob/main/notation.md) (JP) · [baseball-scorebook-ocr](https://github.com/yasumorishima/baseball-scorebook-ocr) 🔒 *(private, ground truth with names)* · Blog: [DEV.to](https://dev.to/yasumorishima/reading-paper-baseball-scorebooks-with-claude-code-and-checking-them-with-arithmetic-2f23) / [Qiita](https://qiita.com/ussu_ussu_ussu/items/c9ecfde3d172a0069c65) (JP)

### [Document Extraction Lab](https://github.com/yasumorishima/document-extraction-lab) *(active)*

Getting data out of documents (PDFs, scans, images), one topic per folder. Self-made or public samples only.

| Topic | Status |
| --- | --- |
| [glyph-table](https://github.com/yasumorishima/document-extraction-lab/tree/main/topics/glyph-table): PDFs whose text cannot be copied | evaluated against OCR, 4 Claude models and two related OSS tools on self-made samples and a real monthly report, then read more than ten public statistics reports. On 404 unread pages: **0 silent errors, 2.4% left as "?"**. Later reports with other layouts did show misreads; the causes were fixed ([details, Japanese](https://github.com/yasumorishima/document-extraction-lab/blob/main/topics/glyph-table/results/font-2026-12.md)) |

Reported upstream (2026-11): [pdf-glyph-mapping #10](https://github.com/shreevatsa/pdf-glyph-mapping/issues/10#issuecomment-7093906215) · [CUNY pdf-accessibility-app #92](https://github.com/CUNY-AI-Lab/pdf-accessibility-app/issues/92) and [#93](https://github.com/CUNY-AI-Lab/pdf-accessibility-app/issues/93) (both addressed by the maintainers) · [docling #2963](https://github.com/docling-project/docling/issues/2963#issuecomment-7120958919) ([follow-up](https://github.com/docling-project/docling/issues/2963#issuecomment-7247746464))

Also tried (2026-12): a small ML reader for the shapes the table leaves as "?" — it fills many of them but adds silent errors on near-identical characters (一/ー, I/l), so it is kept as a suggestion for a person, not used automatically ([results, Japanese](https://github.com/yasumorishima/document-extraction-lab/blob/main/topics/glyph-table/results/ml-2026-12.md)).

<details>
<summary>PDFs with no extractable text, without a per-call AI API</summary>

Characters drawn as vector outlines, so there is no text to copy. The usual answer is to send every page to a generative-AI API. Here a generative model only **drafts a glyph → character table once**, a human checks it, and every run after that is a lookup.

| Point | What it means |
| --- | --- |
| Cost per run | **none**: no API calls, works offline |
| Hallucination | **none**: only characters in the table come out; an unknown shape stays unassigned |
| Not "no errors" | a wrong table entry repeats every run (one unchecked entry: 200 silent errors in 11 months), so drafts from 4 models are compared and a person checks only where they disagree (11% of entries) |
| Thin data | characters seen only a few times are named, so they get checked by eye |
| Measured | self-made samples (17 conditions, English/Japanese) and a real government monthly report: **0 silent errors**; full-page OCR misread thousands. Not a promise for every report: later ones had 1,859 misreads on 215 pages (a comma, a chart marker); after the fix, 1,437 → 0 on 118 other unread pages of the same kinds of reports ([results](https://github.com/yasumorishima/document-extraction-lab/tree/main/topics/glyph-table/results)) |
| vs. generative AI | top models also read the real report without errors; the difference is cost per page and the same answer every run |

</details>

</details>

---

## 🌐 Open Source Contributions

**Open source:** <!-- OSS_STATS_START -->(256 PRs / 208 Merged)<!-- OSS_STATS_END --> across 49 repositories. See [oss-contributions](https://github.com/yasumorishima/oss-contributions) for full details.

<a href="https://github.com/dfinity/icp-js-core/pull/1270"><img src="https://github.com/dfinity.png?size=96" width="44" height="44" alt="dfinity" title="dfinity"></a> <a href="https://github.com/line/line-bot-mcp-server/pull/369"><img src="https://github.com/line.png?size=96" width="44" height="44" alt="line" title="line"></a> <a href="https://github.com/daisy/MathCAT/pull/936"><img src="https://github.com/daisy.png?size=96" width="44" height="44" alt="daisy" title="daisy"></a> <a href="https://github.com/codeforjapan/mapprint/pull/563"><img src="https://github.com/codeforjapan.png?size=96" width="44" height="44" alt="codeforjapan" title="codeforjapan"></a> <a href="https://github.com/team-mirai"><img src="https://github.com/team-mirai.png?size=96" width="44" height="44" alt="team-mirai" title="team-mirai"></a> <a href="https://github.com/pyomeca/ezc3d/pull/384"><img src="https://github.com/pyomeca.png?size=96" width="44" height="44" alt="pyomeca" title="pyomeca"></a> <a href="https://github.com/hotosm/openaerialmap/pull/289"><img src="https://github.com/hotosm.png?size=96" width="44" height="44" alt="hotosm" title="hotosm"></a> <a href="https://github.com/apache/fineract-backoffice-ui/pull/321"><img src="https://github.com/apache.png?size=96" width="44" height="44" alt="apache" title="apache"></a> <a href="https://github.com/MobilityData/gtfs-validator/pull/2177"><img src="https://github.com/MobilityData.png?size=96" width="44" height="44" alt="MobilityData" title="MobilityData"></a> <a href="https://github.com/PHPOffice/PHPPresentation/pull/897"><img src="https://github.com/PHPOffice.png?size=96" width="44" height="44" alt="PHPOffice" title="PHPOffice"></a> <a href="https://github.com/sugarlabs/musicblocks-v4/pull/774"><img src="https://github.com/sugarlabs.png?size=96" width="44" height="44" alt="sugarlabs" title="sugarlabs"></a>

<sub>Projects I have contributed to. Tap a logo to see one of the changes.</sub>

<details>
<summary>PR highlights (click to expand)</summary>

| Repository | PR | Description |
|---|---|---|
| **dfinity/icp-js-core** | [#1270](https://github.com/dfinity/icp-js-core/pull/1270) | Candid decode error messages |
| **dfinity/icp-js-core** | [#1278](https://github.com/dfinity/icp-js-core/pull/1278) | Deduplicate parallel subnet key fetches |
| **dfinity/pic-js** | [#235](https://github.com/dfinity/pic-js/pull/235) | `fetchCanisterLogs` for PocketIC |
| **dfinity/icp-js-bindgen** | [#125](https://github.com/dfinity/icp-js-bindgen/pull/125) | WASM double-initialization with concurrent plugins |
| **line/line-bot-mcp-server** | [#369](https://github.com/line/line-bot-mcp-server/pull/369) | Add get_follower_ids tool |
| **pyomeca/ezc3d** | [#384](https://github.com/pyomeca/ezc3d/pull/384) | Fix `__eq__` early return bug |
| **codeforjapan/mapprint** | [#556](https://github.com/codeforjapan/mapprint/pull/556) | Share buttons on the disaster print map |
| **codeforjapan/mapprint** | [#564](https://github.com/codeforjapan/mapprint/pull/564) | Deterministic list order |
| **codeforjapan/mapprint** | [#563](https://github.com/codeforjapan/mapprint/pull/563) | 2026 Kumamoto earthquake paper map |
| **codeforjapan/BirdXplorer** | [#281](https://github.com/codeforjapan/BirdXplorer/pull/281) | Statement timeouts for the API |
| **hotosm/openaerialmap** | [#289](https://github.com/hotosm/openaerialmap/pull/289) | STAC ingester dropping the wrong record |
| **apache/fineract-backoffice-ui** | [#321](https://github.com/apache/fineract-backoffice-ui/pull/321) | Accounting screen translations |
| **daisy/MathCAT** | [#665](https://github.com/daisy/MathCAT/pull/665) | Chemistry assertions that could never fail |
| **daisy/MathCAT** | <!-- MATHCAT_JA_START -->[#720-1509](https://github.com/daisy/MathCAT/pull/1509) | Japanese speech rules, 132 merged PRs<!-- MATHCAT_JA_END -->, now in main ([#936](https://github.com/daisy/MathCAT/pull/936)), plus math braille |
| **daisy/MathCAT** | [#746](https://github.com/daisy/MathCAT/pull/746) | Japanese navigation announcements |
| **PHPOffice/PHPPresentation** | [#897](https://github.com/PHPOffice/PHPPresentation/pull/897) | PHP 8.4/8.5 static analysis, 144 findings fixed |
| **project-inclusive/OpenFisca-Japan** | [#479-484](https://github.com/project-inclusive/OpenFisca-Japan/pull/479), [#508](https://github.com/project-inclusive/OpenFisca-Japan/pull/508) | Seven welfare benefits added |
| **MobilityData/gtfs-validator** | [#2177](https://github.com/MobilityData/gtfs-validator/pull/2177) | Require stop IDs on transfers |
| **sugarlabs/musicblocks-v4** | [#774](https://github.com/sugarlabs/musicblocks-v4/pull/774) | Palette interaction tests |
| **AtsushiSakai/PythonRobotics** | [#1408](https://github.com/AtsushiSakai/PythonRobotics/pull/1408) | CI on Python 3.14 |
| **optuna/optuna** | — | Hyperparameter optimization framework |
| **pandas-dev/pandas** | — | Data analysis library |

<details>
<summary>team-mirai — Civic Tech OSS (<!-- TEAM_MIRAI_STATS_START -->26 PRs (14 Merged / 4 Open / 8 Closed)<!-- TEAM_MIRAI_STATS_END -->)</summary>

| Repository | Highlights |
|---|---|
| **action-board** | [48 unit tests](https://github.com/team-mirai-volunteer/action-board/pull/1969), [RPC tests](https://github.com/team-mirai-volunteer/action-board/pull/1869), [breadcrumb nav](https://github.com/team-mirai-volunteer/action-board/pull/1849), [cache fix](https://github.com/team-mirai-volunteer/action-board/pull/1845) + 5 more |
| **mirai-gikai** | [seed permission fix](https://github.com/team-mirai/mirai-gikai/pull/930), [Safari/iOS ruby spacing](https://github.com/team-mirai/mirai-gikai/pull/932) |
| **fact-checker** | [X API investigation](https://github.com/team-mirai-volunteer/fact-checker/issues/69#issuecomment-3811711591) + 5 PRs |

</details>

</details>

<details>
<summary>🔧 How my own PRs are reviewed</summary>

PR review: CodeRabbit ([coderabbit](https://github.com/yasumorishima/coderabbit) 🔒 *(private, central config)*) and CodeQL on public repos and forks ([codeql](https://github.com/yasumorishima/codeql) 🔒 *(private, triage notes)*).

</details>

---

## 📊 Data & Competitions

<table>
<tr>
<td align="center" width="33%" valign="top"><a href="https://www.kaggle.com/yasunorim"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/kaggle.svg" height="120" alt="Kaggle"></a><br><b><a href="https://www.kaggle.com/yasunorim">Kaggle</a></b><br><sub>Competitions, notebooks and datasets</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/signate-comp"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/signate.svg" height="120" alt="SIGNATE"></a><br><b><a href="https://github.com/yasumorishima/signate-comp">SIGNATE</a></b> 🔒 <i>(private, competition code)</i><br><sub>Japanese AI competitions</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/drivendata-comp"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/drivendata.svg" height="120" alt="DrivenData"></a><br><b><a href="https://github.com/yasumorishima/drivendata-comp">DrivenData</a></b><br><sub>Competitions run on GitHub Actions + GPU</sub></td>
</tr>
</table>

### Kaggle

**Kaggle:** <!-- KAGGLE_COMP_STATS_START -->Notebooks Expert | 🥉 15 Bronze Notebook Medals<!-- KAGGLE_COMP_STATS_END -->

**Active:** [Santa 2026](https://www.kaggle.com/competitions/santa-2026) ([search](https://github.com/yasumorishima/kaggle-competitions/tree/main/santa-2026), <!-- RANK_SANTA2026_START -->793/8451<!-- RANK_SANTA2026_END -->) · [Generalist Gaming Agent](https://www.kaggle.com/competitions/generalist-gaming-agent) ([agent](https://github.com/yasumorishima/kaggle-competitions/tree/main/gga), <!-- RANK_GGA_START -->1376/4239<!-- RANK_GGA_END -->) · [Name That LLM](https://www.kaggle.com/competitions/name-that-llm) ([code](https://github.com/yasumorishima/kaggle-competitions/tree/main/name-that-llm), <!-- RANK_NAMETHATLLM_START -->5627/12632<!-- RANK_NAMETHATLLM_END -->) · [Google Quantum Circuit Compilation](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation) ([code](https://github.com/yasumorishima/kaggle-competitions/tree/main/qcc), <!-- RANK_QCC_START -->2825/6246<!-- RANK_QCC_END -->)

**Finished 2026:** [Kaggriculture](https://www.kaggle.com/competitions/kaggriculture) ([agent](https://github.com/yasumorishima/kaggle-competitions/tree/main/kaggriculture), <!-- RANK_KAGGRICULTURE_START -->6047/10148<!-- RANK_KAGGRICULTURE_END -->) · [ROGII Wellbore Geology](https://www.kaggle.com/competitions/rogii-wellbore-geology-prediction) (<!-- RANK_ROGII_START -->2545/6125<!-- RANK_ROGII_END -->) · [PS S6E6](https://www.kaggle.com/competitions/playground-series-s6e6) (F1 0.95939) · [Stanford RNA 3D Folding 2](https://www.kaggle.com/competitions/stanford-rna-3d-folding-2) · [BirdCLEF+ 2026](https://www.kaggle.com/competitions/birdclef-2026)

<details>
<summary>Links — profile, competition code, notebooks, datasets</summary>

🔗 **[Kaggle Profile](https://www.kaggle.com/yasunorim)** · **[Competition Code (GitHub)](https://github.com/yasumorishima/kaggle-competitions)** · **[Notebooks](https://www.kaggle.com/yasunorim/code)** · **[Datasets](https://www.kaggle.com/yasunorim/datasets)** · [kaggle-notes](https://github.com/yasumorishima/kaggle-notes) 🔒 *(private, check logs and backlog)*

</details>

<details>
<summary>Bronze Medal Notebooks (15)</summary>

| Notebook | Topic |
|----------|-------|
| [savant-extras Defense & Pitching Quality](https://www.kaggle.com/code/yasunorim/savant-extras-defense-pitching-quality) | Defense & pitching quality |
| [MLB Statcast Spray Charts for WBC 2026](https://www.kaggle.com/code/yasunorim/mlb-statcast-spray-charts-for-wbc-2026-players) | WBC 2026 spray + zone charts |
| [March Machine Learning Mania 2026](https://www.kaggle.com/code/yasunorim/march-machine-learning-mania-2026-baseline) | NCAA prediction (LightGBM) |
| [NFL Geometric Rules Baseline](https://www.kaggle.com/code/yasunorim/geometric-rules-baseline-2-921-rmse-no-ml) | Rules only, RMSE 2.921 |
| [CAFA 6 Baseline](https://www.kaggle.com/code/yasunorim/baseline-with-regularization) | Protein function (PyTorch MLP) |

[All 15 notebooks →](https://www.kaggle.com/yasunorim/code)

</details>

### Kaggle Datasets

| Dataset | Description |
|---------|-------------|
| 🥈 [MLB Bat Tracking Leaderboard (2024-2025)](https://www.kaggle.com/datasets/yasunorim/mlb-bat-tracking-2024-2025) | 452 batters, 19 swing metrics |
| 🥈 [WBC 2026 Scouting](https://www.kaggle.com/datasets/yasunorim/wbc-2026-scouting) | 306 players, 20 countries |

<details>
<summary>Other datasets (9)</summary>

**Datasets:** <!-- KAGGLE_DS_STATS_START -->11 public datasets<!-- KAGGLE_DS_STATS_END --> · **[All datasets on Kaggle →](https://www.kaggle.com/yasunorim/datasets)**

| Dataset | Description |
|---------|-------------|
| [Earth Vital Signs - Daily Climate Indicators](https://www.kaggle.com/datasets/yasunorim/earth-vital-signs-daily) | Climate indicators, rebuilt daily ([repo](https://github.com/yasumorishima/earth-vital-signs)) |
| [Japan Road Traffic Volume (Hourly Archive)](https://www.kaggle.com/datasets/yasunorim/japan-road-traffic-volume) | ~2,000 highway counters ([repo](https://github.com/yasumorishima/japan-road-traffic) · [starter](https://www.kaggle.com/code/yasunorim/japan-road-traffic-a-forecasting-starter)) |
| [ABS Challenges: Triple-A 2025 to MLB 2026](https://www.kaggle.com/datasets/yasunorim/mlb-abs-challenges-aaa-2025-to-mlb-2026) | 15 challenge boards · [JP](https://qiita.com/ussu_ussu_ussu/items/57c5760b3f9917b3883f) / [EN](https://dev.to/yasumorishima/abs-challenges-from-triple-a-to-mlb-catchers-win-most-and-batters-who-dont-chase-win-more-499a) |
| [Baseball Savant Leaderboards (2024-2026)](https://www.kaggle.com/datasets/yasunorim/baseball-savant-leaderboards-2024) | 20 leaderboards |
| [Japanese MLB Players Statcast (2015-2026)](https://www.kaggle.com/datasets/yasunorim/japan-mlb-pitchers-batters-statcast) | 38 players, 198k pitches |
| [MLB Pitcher Arsenal (2020-2026)](https://www.kaggle.com/datasets/yasunorim/mlb-pitcher-arsenal-2020-2025) | 5,716 pitcher-seasons · [notebook](https://www.kaggle.com/code/yasunorim/pitcher-arsenal-analysis) |
| [MLB Statcast + Bat Tracking (2024-2026)](https://www.kaggle.com/datasets/yasunorim/mlb-statcast-bat-tracking-2024-2025) | Every pitch 2024-2026 (2.14M) |
| [XC BirdCLEF 2026 Target Recordings (URLs)](https://www.kaggle.com/datasets/yasunorim/xc-birdclef-2026-target-urls) | Xeno-canto URLs |
| [BEATs iter3+ AS2M Pretrained](https://www.kaggle.com/datasets/yasunorim/beats-pretrained) | Audio checkpoint for offline notebooks |

</details>

### SIGNATE

**Finished 2026:** NEDO Baggage-Loading Optimization (<!-- RANK_NEDO_START -->167/591<!-- RANK_NEDO_END -->) · NIR Moisture Prediction · AI Engineering Challenge — [signate-ai-engineering-challenge](https://github.com/yasumorishima/signate-ai-engineering-challenge) 🔒 *(private, RAG agent)*

<details>
<summary>Competitions and tooling</summary>

🔗 **[signate-comp](https://github.com/yasumorishima/signate-comp)** 🔒 *(private, competition code)* · **Tooling:** [signate-deploy](https://github.com/yasumorishima/signate-deploy) (submit via GitHub Actions) · [signate-wandb-sync](https://github.com/yasumorishima/signate-wandb-sync) (scores to W&B)

**Active:** 3rd MLIT Geospatial Data Challenge — foot-traffic forecasting for new stores (to 2027-01-12)

**Finished 2026:** 5th Air Combat AI Challenge

</details>

### DrivenData

<details>
<summary>Pipeline and latest competition</summary>

**[DrivenData Competitions](https://github.com/yasumorishima/drivendata-comp)** — GitHub Actions + GPU pipeline · now: Where the Wild Features Are · [drivendata-private](https://github.com/yasumorishima/drivendata-private) 🔒 *(private, working notes)*

</details>

---

## 📱 Mobile & Web Apps

<table>
<tr>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/diary-app-flutter"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/diary.png" height="120" alt="Daily Diary app screens"></a><br><b><a href="https://github.com/yasumorishima/diary-app-flutter">Daily Diary</a></b> · <a href="https://play.google.com/store/apps/details?id=com.diary.daily">▶ Google Play</a><br><sub>A diary app in 10 languages, on Google Play</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/yasumorishima.github.io/tree/main/fire-gapps"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/cards/fire.jpg" height="120" alt="Fire tablet helper page"></a><br><b><a href="https://github.com/yasumorishima/yasumorishima.github.io/tree/main/fire-gapps">Fire Tablet Helper</a></b> · <a href="https://yasumorishima.github.io/fire-gapps/">▶ App</a><br><sub>Step-by-step Google Play setup for Fire tablets</sub></td>
<td align="center" width="33%" valign="top"><a href="https://github.com/yasumorishima/icrc167-android"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/icrc167-flow-light.svg" height="120" alt="Internet Identity sign-in flow"></a><br><b><a href="https://github.com/yasumorishima/icrc167-android">icrc167-android</a></b><br><sub>Sign in with a fingerprint, no server needed</sub></td>
</tr>
</table>

<details>
<summary>2 apps — Daily Diary (Google Play) · Fire Tablet Google Play Helper</summary>

| App | Description | Link |
|---|---|---|
| **[Daily Diary](https://github.com/yasumorishima/diary-app-flutter)** | Flutter, 10 languages, offline-first, screen-reader checked in CI, text contrast checked in tests, no ads, released to Google Play from CI on a version bump | [Google Play](https://play.google.com/store/apps/details?id=com.diary.daily) |
| **[Fire Tablet Google Play Helper](https://github.com/yasumorishima/yasumorishima.github.io/tree/main/fire-gapps)** | Step-by-step APK install guide for Fire OS | [Live](https://yasumorishima.github.io/fire-gapps/) |

</details>

### [icrc167-android](https://github.com/yasumorishima/icrc167-android) — Internet Identity login for native Android (Active)

<details>
<summary>🖼 How the sign-in works, and what was measured</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/icrc167-flow-dark.svg">
  <img alt="Signing in to an Android app with Internet Identity: tap sign in, Internet Identity opens in the browser, unlock the passkey with a fingerprint or face, back in the app the phone checks it, then the app talks to the IC directly" src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/icrc167-flow-light.svg">
</picture>

<details>
<summary>Seven things that were measured rather than assumed</summary>

ICRC-167 for Android: sign in with Internet Identity and call canisters directly, no backend.

| Question | What the measurement said |
| --- | --- |
| Does the URL fragment survive an App Link? | Yes, byte-exact |
| Does the device test prove anything? | Only the negative cases do |
| Is the hash right? | Now pinned to the spec's worked example |
| Do negative tests reach their check? | Not at first; now pinned with a mutation in CI |
| Testable before Internet Identity? | Yes, with a locally signed chain |
| Do published vectors settle the rules? | No, they predate the subnet-type rule |
| Does the certificate bind to the canister? | Not on its own |

Demo passed on a real phone (2026-09-14) · passkey issue [dfinity/internet-identity#4334](https://github.com/dfinity/internet-identity/issues/4334)

</details>

`Kotlin / Android / BLS12-381 · Ed25519 · ECDSA P-256 / CBOR / GitHub Actions`

</details>

---

## 📦 PyPI Packages

<table>
<tr>
<td align="center" width="33%" valign="top"><b><a href="https://github.com/yasumorishima/savant-extras">savant-extras</a></b><br><a href="https://pypi.org/project/savant-extras/"><img src="https://img.shields.io/pypi/v/savant-extras?label=PyPI" alt="PyPI version"></a> <img src="https://img.shields.io/pypi/dm/savant-extras?label=downloads" alt="downloads per month"><br><sub>Baseball Savant leaderboards</sub></td>
<td align="center" width="33%" valign="top"><b><a href="https://github.com/yasumorishima/baseball-field-viz">baseball-field-viz</a></b><br><a href="https://pypi.org/project/baseball-field-viz/"><img src="https://img.shields.io/pypi/v/baseball-field-viz?label=PyPI" alt="PyPI version"></a> <img src="https://img.shields.io/pypi/dm/baseball-field-viz?label=downloads" alt="downloads per month"><br><sub>Draw a ballpark and spray charts</sub></td>
<td align="center" width="33%" valign="top"><b><a href="https://github.com/yasumorishima/kaggle-notebook-deploy">kaggle-notebook-deploy</a></b><br><a href="https://pypi.org/project/kaggle-notebook-deploy/"><img src="https://img.shields.io/pypi/v/kaggle-notebook-deploy?label=PyPI" alt="PyPI version"></a> <img src="https://img.shields.io/pypi/dm/kaggle-notebook-deploy?label=downloads" alt="downloads per month"><br><sub>Kaggle notebooks via git push</sub></td>
</tr>
<tr>
<td align="center" width="33%" valign="top"><b><a href="https://github.com/yasumorishima/kaggle-wandb-sync">kaggle-wandb-sync</a></b><br><a href="https://pypi.org/project/kaggle-wandb-sync/"><img src="https://img.shields.io/pypi/v/kaggle-wandb-sync?label=PyPI" alt="PyPI version"></a> <img src="https://img.shields.io/pypi/dm/kaggle-wandb-sync?label=downloads" alt="downloads per month"><br><sub>Kaggle runs to W&B</sub></td>
<td align="center" width="33%" valign="top"><b><a href="https://github.com/yasumorishima/signate-deploy">signate-deploy</a></b><br><a href="https://pypi.org/project/signate-deploy/"><img src="https://img.shields.io/pypi/v/signate-deploy?label=PyPI" alt="PyPI version"></a> <img src="https://img.shields.io/pypi/dm/signate-deploy?label=downloads" alt="downloads per month"><br><sub>SIGNATE via GitHub Actions</sub></td>
<td align="center" width="33%" valign="top"><b><a href="https://github.com/yasumorishima/signate-wandb-sync">signate-wandb-sync</a></b><br><a href="https://pypi.org/project/signate-wandb-sync/"><img src="https://img.shields.io/pypi/v/signate-wandb-sync?label=PyPI" alt="PyPI version"></a> <img src="https://img.shields.io/pypi/dm/signate-wandb-sync?label=downloads" alt="downloads per month"><br><sub>SIGNATE scores to W&B</sub></td>
</tr>
</table>

<details>
<summary>6 packages (click to expand)</summary>

| Package | Description |
|---------|-------------|
| [savant-extras](https://github.com/yasumorishima/savant-extras) | 20+ Baseball Savant leaderboards · [PyPI](https://pypi.org/project/savant-extras/) |
| [baseball-field-viz](https://github.com/yasumorishima/baseball-field-viz) | Field drawing, spray and zone charts · [PyPI](https://pypi.org/project/baseball-field-viz/) |
| [kaggle-notebook-deploy](https://github.com/yasumorishima/kaggle-notebook-deploy) | Deploy Kaggle Notebooks via `git push` · [PyPI](https://pypi.org/project/kaggle-notebook-deploy/) |
| [kaggle-wandb-sync](https://github.com/yasumorishima/kaggle-wandb-sync) | Sync W&B offline runs from Kaggle · [PyPI](https://pypi.org/project/kaggle-wandb-sync/) |
| [signate-deploy](https://github.com/yasumorishima/signate-deploy) | SIGNATE workflow via GitHub Actions · [PyPI](https://pypi.org/project/signate-deploy/) |
| [signate-wandb-sync](https://github.com/yasumorishima/signate-wandb-sync) | SIGNATE scores to W&B · [PyPI](https://pypi.org/project/signate-wandb-sync/) |

</details>

---

## 🔬 Learning Projects

<a href="https://iqjbc-7aaaa-aaaaj-qnnsa-cai.icp0.io/"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/sansuu-shogi-sora.gif" width="360" alt="Learning Site: an arithmetic drill, a block program where a cat catches apples, a box unfolding into its net and filling with cubes, tonight's sky and a shogi game, running on three phones"></a> <a href="https://iqjbc-7aaaa-aaaaj-qnnsa-cai.icp0.io/#/program"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/robot-baseball.gif" width="360" alt="Left: a child draws a room, programs the robot vacuum to clean it, and gets a QR code for a friend. Right: a baseball robot programmed with blocks turns a triple play. The block in use lights up"></a> <a href="https://iqjbc-7aaaa-aaaaj-qnnsa-cai.icp0.io/#/program/craft"><img src="https://raw.githubusercontent.com/yasumorishima/yasumorishima/main/assets/craft.gif" width="360" alt="A step-by-step guide for building contraptions in Minecraft: a child walks through an automatic door, a hidden door slides open, a button harvests sugar cane, one command builds a house, a sheep changes colour, and a firework goes up"></a>

**[Learning Site](https://iqjbc-7aaaa-aaaaj-qnnsa-cai.icp0.io/)** — a free learning site for kids on the Internet Computer: arithmetic, block programming, robots to program (vacuum, baseball), Minecraft contraptions (unofficial), 3D shapes, shogi, chess and tonight's sky. No ads, no sign-up, records stay on the device.<br>
<sub>こども向けの無料の「学習サイト」。算数ドリル・ブロックをつなぐプログラミング・順番・くり返し・センサーで動かす掃除ロボットと野球ロボット（守備とバッティング。ダブルプレーやトリプルプレーも。2つ合わせて107問、自分で作って友だちにも出せる）・回して開ける立体・将棋とチェス・今の星空。広告なし・登録なし・記録は端末の中だけ。</sub>

<details>
<summary>4 projects — Learning Site · OpenClaw Bot · alexa-rpi5 · Slide Decks</summary>

| Project | Description |
|---|---|
| **[Learning Site](https://github.com/yasumorishima/icp-counter-learning)** | Arithmetic, block programming in 3 grade levels, a robot vacuum and a baseball robot to program, a guide to 25 Minecraft contraptions (unofficial), 3D shapes, shogi, chess, planetarium, toddler games · usable without sight · [Live](https://iqjbc-7aaaa-aaaaj-qnnsa-cai.icp0.io/) |
| **[OpenClaw Twitter Bot](https://github.com/yasumorishima/raspi-baseball-bot)** | Pi 5 + Gemini auto-tweet bot (stopped) · [Article (JP)](https://zenn.dev/shogaku/articles/raspi-baseball-bot-openclaw-gemini) |
| **[alexa-rpi5](https://github.com/yasumorishima/alexa-rpi5)** 🔒 | Pi 5 → Fire TV Cube control hub |
| **[Slide Decks with Claude Code](https://github.com/yasumorishima/slide-deck-with-claude-code)** 🔒 | Notes on HTML / PDF slides with Claude Code |

</details>

<details>
<summary>Past Projects</summary>

| Project | Description |
|---|---|
| [GAS Calendar Tool](https://github.com/yasumorishima/gas-calendar-tool) | Batch calendar registration |
| [Gmail Auto-Label](https://github.com/yasumorishima/gas-gmail-auto-label) 🔒 · [Gmail Auto-Delete](https://github.com/yasumorishima/gas-gmail-auto-delete) 🔒 | Gmail labeling and cleanup in Apps Script, deployed by GitHub Actions |
| [Dune Analytics](https://github.com/yasumorishima/dune-analytics) | [JPYC Stablecoin Dashboard](https://dune.com/shogaku_toushi/jpyc-date) |
| **[selenium-to-playwright](https://github.com/yasumorishima/selenium-to-playwright)** 🔒 | Playwright automation + night batch |
| [Archived Projects](https://github.com/yasumorishima/archived-projects) | Selenium, business tools, etc. |

</details>

---

## 🛠️ Tech Stack

<details>
<summary>Python · ML · DuckDB · BigQuery · Streamlit · Next.js · Flutter · GitHub Actions</summary>

| Category | Technologies |
| --- | --- |
| **Data Analysis & ML** | Python, pandas, scikit-learn, LightGBM, XGBoost, CatBoost, PyTorch, DuckDB, W&B |
| **Data Platform** | Hugging Face Datasets, SQLite, BigQuery sandbox (dbt) |
| **Data Sources** | Baseball Savant (Statcast), pybaseball, USGS, NASA Earthdata, AIS |
| **Web & Dashboards** | Streamlit, Next.js, TypeScript, Supabase, Vercel |
| **Mobile App** | Flutter, Dart |
| **Automation & DevOps** | GitHub Actions, Google Apps Script, VBA, Power Query |
| **Tools** | Claude Code, Kaggle, Colab, Excel, Looker Studio, Tableau Public |
| **Manufacturing** | Statistical Quality Control, Process Engineering |

</details>

---

## 📈 Career
* **2024 - Present:** Business automation with generative AI @ a semiconductor distributor
* **2008 - 2024:** Semiconductor Manufacturing Process Engineer
  * **2008 - 2014:** Toppan Printing
  * **2014 - 2017:** Toshiba → Toshiba Memory (now Kioxia)

---

## 🏆 Patents
**Stencil mask and manufacturing method thereof** — Patent No. 6307851, Inventor · [Google Patents (JP6307851B2)](https://patents.google.com/patent/JP6307851B2/ja)

---

## 📫 Contact & Blog
* **Site:** [https://yasumorishima.github.io](https://yasumorishima.github.io)
* **Blog:** [DEV.to (EN)](https://dev.to/yasumorishima) / [Zenn (JP)](https://zenn.dev/shogaku) / [Quarto Blog (EN)](https://yasumorishima.github.io/quarto-blog/) · article sources: [zenn-content](https://github.com/yasumorishima/zenn-content) / [qiita-content](https://github.com/yasumorishima/qiita-content)
* **Claude Code notes:** [claude-code-notes](https://github.com/yasumorishima/claude-code-notes) (index of my Claude Code write-ups + small verified snippets)
* **Kaggle:** [https://www.kaggle.com/yasunorim](https://www.kaggle.com/yasunorim)
* **Wantedly:** [https://www.wantedly.com/id/yasunori_morishima_b](https://www.wantedly.com/id/yasunori_morishima_b)
* **LinkedIn:** [https://www.linkedin.com/in/morishima-yasunori-b70229241](https://www.linkedin.com/in/morishima-yasunori-b70229241?trk=contact-info)
