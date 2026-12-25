# CLAUDE.md

GitHub profile repository. `README.md` is what appears on https://github.com/yasumorishima.

## Editing README.md

- **Never remove visuals**: images, GIFs, tables, badges, the dashboard SVG and `<details>` sections stay. People judge the page by how it looks.
- **Never remove project links**: the README is the owner's index of their projects. When text is too long, shorten it or move it into a `<details>` block; do not drop the project.
- Text can be cut hard. Put long explanations inside `<details>` rather than in the visible page.
- Keep every auto-update marker and the text the scripts rewrite:
  - `<!-- NAME_START -->…<!-- NAME_END -->`: `CAREER_YEARS`, `OSS_STATS`, `TEAM_MIRAI_STATS`, `KAGGLE_COMP_STATS`, `KAGGLE_DS_STATS`, `MLB_STATS`, `MATHCAT_JA`, and every `RANK_*` listed in `config.json`
  - `<!--ob:*-->` / `<!--fn:*-->` (written from the baseball site repos)
  - The phrases `across N repositories`, `N Bronze Notebook Medals`, `Bronze Medal Notebooks (N)` and `All N notebooks`
- After editing, check that no link from the old README went missing and that each marker is still present.
- Private repositories are linked as: [name](url) 🔒 *(private, what it holds)*.

## Automation

- `.github/workflows/update-profile.yml` runs `scripts/update_readme.py` daily and whenever `config.json` or `scripts/skyline.py` is pushed. It updates the stats in `README.md` and commits them to `main`.
- `scripts/dashboard.py` generates `assets/dashboard-{light,dark}.svg`.
- `scripts/skyline.py` generates `assets/skyline-{light,dark}.svg` daily and, on Mondays, `assets/skyline.stl` and the ```` ```stl ```` block between the `SKYLINE_STL` markers of `README.md` (the model GitHub lets visitors turn; about 300 KB of text, so search the README instead of reading it whole; GitHub cuts a README off at 500 KiB), from the contribution calendar. `scripts/pitch3d.py` makes `assets/cards/pitch3d.gif` and is run by hand.
- Competition ranks: add an entry to `competition_ranks` in `config.json`, and put the matching `RANK_*` marker in the README.

## Workflow

- Only `main` appears on the profile. When a change is meant to be shown, go all the way: branch, PR, then merge. Do not stop at a pushed branch.
- Reply to the owner in Japanese.
- Never suggest paid plans, upgrades or paid services (e.g. GitHub Pro), not even as a side note. If a feature is not available for free, say so and work around it for free or leave it (owner, 2026-12-01).
- Do not force-push from a cloud session; the permission check blocks it. To restart a branch whose PR was already merged, merge the old remote branch into the new one and push normally.

## 一時ファイルの置き方（2026-12-20）

- 一時ファイル（確認用スクリプト・画面写真・ログ・PR の本文の下書き）はリポジトリに置かず、セッションの一時フォルダ（クラウドは scratchpad、ローカルは決めた作業用フォルダ）に置く。
- 一時フォルダの直下にはファイルを置かない。`tasks/<作業名>/` を作り、その中だけに置く。何度も使う道具は `bin/`、終わった作業は `archive/` に移す。
- 一時フォルダの `README.md` にこの決まりを書いておき、作業の前に読む。
