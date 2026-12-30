"""Update Profile README with live statistics from GitHub, Kaggle APIs,
and oss-contributions README (single source of truth for OSS stats)."""

import base64
import csv
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from datetime import date, timedelta
from pathlib import Path

import requests

import dashboard
import skyline

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
CONFIG = ROOT / "config.json"

TEAM_MIRAI_REPOS = {
    "team-mirai-volunteer/action-board": "action-board",
    "team-mirai-volunteer/fact-checker": "fact-checker",
    "team-mirai/marumie": "marumie",
    "team-mirai/mirai-gikai": "mirai-gikai",
    "team-mirai-volunteer/post-checker": "post-checker",
}

COMPETITIONS_REPO = "yasumorishima/kaggle-competitions"

# Filled in by sync_oss_stats() so the dashboard reuses the same numbers.
OSS_TOTALS: dict[str, int] = {}


def gh_env() -> dict:
    """Cross-repo reads need the PAT: the workflow token only sees this repo."""
    env = dict(os.environ)
    pat = env.get("CROSS_REPO_PAT")
    if pat:
        env["GH_TOKEN"] = pat
    return env


def run_env(cmd: list[str], env: dict) -> str | None:
    result = subprocess.run(
        cmd, capture_output=True, text=True, timeout=120, env=env
    )
    if result.returncode != 0:
        return None
    return result.stdout.strip()


def run(cmd: list[str]) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if result.returncode != 0:
        print(f"Command failed: {' '.join(cmd)}", file=sys.stderr)
        print(result.stderr, file=sys.stderr)
    return result.stdout.strip()


# ---------- OSS stats from oss-contributions README ----------


def fetch_oss_readme() -> str | None:
    """Fetch oss-contributions README.md via GitHub API."""
    output = run([
        "gh", "api",
        "repos/yasumorishima/oss-contributions/contents/README.md",
        "--jq", ".content",
    ])
    if not output:
        return None
    try:
        return base64.b64decode(output).decode("utf-8")
    except Exception as e:
        print(f"Failed to decode oss-contributions README: {e}", file=sys.stderr)
        return None


def parse_oss_summary(text: str) -> list[dict]:
    """Parse the summary table from oss-contributions README."""
    entries = []
    for m in re.finditer(
        r"\| \[([^]]+)\]\(https://github\.com/([^)]+)\) \|"
        r" ([^|]+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|",
        text,
    ):
        entries.append({
            "short": m.group(1),
            "repo": m.group(2),
            "total": int(m.group(4)),
            "merged": int(m.group(5)),
            "open": int(m.group(6)),
            "closed": int(m.group(7)),
        })
    return entries


def parse_oss_pr_statuses(text: str) -> dict[str, str]:
    """Build URL -> status mapping from all PR rows."""
    statuses = {}
    for m in re.finditer(
        r"\[#\d+\]\((https://github\.com/[^)]+/pull/\d+)\)"
        r" \| (Merged|Open|Closed|Done)",
        text,
    ):
        statuses[m.group(1)] = m.group(2)
    return statuses


def parse_oss_team_mirai_prs(text: str) -> list[dict]:
    """Extract team-mirai PRs (not issue comments) from oss-contributions README."""
    prs = []
    current_repo = None
    for line in text.splitlines():
        hdr = re.match(r"### \[([^\]]+)\]", line)
        if hdr:
            current_repo = hdr.group(1)
            continue
        if current_repo not in TEAM_MIRAI_REPOS:
            continue
        pr_m = re.match(
            r"\| \d+ \| \[#(\d+)\]\((https://github\.com/[^)]+/pull/\d+)\)"
            r" \| (Merged|Open|Closed) \| (.+?) \|",
            line,
        )
        if pr_m:
            prs.append({
                "pr_number": pr_m.group(1),
                "url": pr_m.group(2),
                "repo_short": TEAM_MIRAI_REPOS[current_repo],
                "status": pr_m.group(3),
                "desc": pr_m.group(4).strip(),
            })
    return prs


def sync_oss_stats(readme: str, oss_text: str) -> str:
    """Sync all OSS stats from oss-contributions README into profile README."""
    summary = parse_oss_summary(oss_text)
    if not summary:
        print("  WARNING: Could not parse oss-contributions summary table")
        return readme

    # 1. OSS_STATS + repo count
    total_prs = sum(e["total"] for e in summary)
    total_merged = sum(e["merged"] for e in summary)
    repo_count = len(summary)

    OSS_TOTALS.update(prs=total_prs, merged=total_merged, repos=repo_count)

    oss_marker_text = f"({total_prs} PRs / {total_merged} Merged)"
    readme = replace_marker(readme, "OSS_STATS", oss_marker_text)
    readme = re.sub(
        r"across \d+ repositories",
        f"across {repo_count} repositories",
        readme,
    )
    print(f"  OSS: {total_prs} PRs / {total_merged} Merged / {repo_count} repos")

    # 2. TEAM_MIRAI_STATS
    tm = {"total": 0, "merged": 0, "open": 0, "closed": 0}
    for e in summary:
        if e["repo"] in TEAM_MIRAI_REPOS:
            for k in tm:
                tm[k] += e[k]

    mirai_text = (
        f"{tm['total']} PRs "
        f"({tm['merged']} Merged / {tm['open']} Open / {tm['closed']} Closed)"
    )
    readme = replace_marker(readme, "TEAM_MIRAI_STATS", mirai_text)
    print(f"  team-mirai: {mirai_text}")

    # 3. Update PR statuses
    pr_statuses = parse_oss_pr_statuses(oss_text)
    status_changes = 0
    for url, new_status in pr_statuses.items():
        for old_status in ["Open", "Closed", "Merged", "Done"]:
            if old_status != new_status:
                old = f"]({url}) | {old_status} |"
                new = f"]({url}) | {new_status} |"
                if old in readme:
                    readme = readme.replace(old, new)
                    status_changes += 1
    if status_changes:
        print(f"  Updated {status_changes} PR status(es)")

    # 4. Add missing team-mirai PRs
    oss_tm_prs = parse_oss_team_mirai_prs(oss_text)
    existing_urls = set(
        re.findall(r"https://github\.com/team-mirai[^)]+/pull/\d+", readme)
    )
    new_prs = [p for p in oss_tm_prs if p["url"] not in existing_urls]
    if new_prs:
        lines = readme.splitlines()
        insert_idx = None
        max_num = 0
        for i, line in enumerate(lines):
            rm = re.match(r"\| (\d+) \| \*\*", line)
            if rm and any(repo in line for repo in TEAM_MIRAI_REPOS.values()):
                if insert_idx is None:
                    insert_idx = i
                num = int(rm.group(1))
                if num > max_num:
                    max_num = num
        if insert_idx is not None:
            new_prs.sort(key=lambda p: int(p["pr_number"]), reverse=True)
            for pr in new_prs:
                max_num += 1
                row = (
                    f"| {max_num} | **{pr['repo_short']}** "
                    f"| [#{pr['pr_number']}]({pr['url']}) "
                    f"| {pr['status']} | {pr['desc']} |"
                )
                lines.insert(insert_idx, row)
            readme = "\n".join(lines)
            print(f"  Added {len(new_prs)} new team-mirai PR(s)")

    return readme


# ---------- Kaggle / MLB ----------


def kaggle_cmd() -> list[str]:
    """Return the kaggle CLI command."""
    try:
        subprocess.run(["kaggle", "--version"], capture_output=True, timeout=10)
        return ["kaggle"]
    except FileNotFoundError:
        return [sys.executable, "-m", "kaggle"]


def kaggle_auth() -> tuple[str, str] | None:
    """Credentials from ~/.kaggle/kaggle.json, falling back to env vars."""
    creds = Path.home() / ".kaggle" / "kaggle.json"
    if creds.exists():
        data = json.loads(creds.read_text(encoding="utf-8"))
        return data["username"], data["key"]
    user = os.environ.get("KAGGLE_USERNAME")
    key = os.environ.get("KAGGLE_KEY")
    return (user, key) if user and key else None


def get_kaggle_dataset_count() -> int | None:
    """Count *public* datasets only.

    The CLI listing returns private datasets as well, which is how the README
    came to claim 28 "published" datasets while only 8 of them were public.
    """
    auth = kaggle_auth()
    if auth is None:
        print("  No credentials, skipping dataset count", file=sys.stderr)
        return None
    try:
        resp = requests.get(
            "https://www.kaggle.com/api/v1/datasets/list",
            params={"user": "yasunorim", "pageSize": 100},
            auth=auth,
            timeout=60,
        )
        resp.raise_for_status()
        items = resp.json()
    except Exception as exc:
        print(f"  Dataset list failed: {exc}", file=sys.stderr)
        return None
    count = sum(1 for d in items if not d.get("isPrivate", False))
    return count if count > 0 else None


def get_kaggle_medals() -> dict | None:
    """Medal totals as Kaggle itself counts them on the public profile.

    Medals follow live vote counts, so one can be lost after it was awarded
    (a voter retracts or is removed). A number copied into config.json goes
    stale silently -- the README claimed 15 bronze while Kaggle showed 14.
    Returns None unless both counts are present, so a bad response never
    overwrites the README with zeros.
    """
    try:
        resp = requests.post(
            "https://www.kaggle.com/api/i/users.ProfileService/GetProfile",
            json={"userName": "yasunorim"},
            timeout=60,
        )
        resp.raise_for_status()
        summaries = resp.json().get("achievementSummaries", [])
    except Exception as exc:
        print(f"  Kaggle profile failed: {exc}", file=sys.stderr)
        return None
    by_type = {s.get("summaryType"): s for s in summaries}
    notebooks = by_type.get("USER_ACHIEVEMENT_TYPE_NOTEBOOKS")
    datasets = by_type.get("USER_ACHIEVEMENT_TYPE_DATASETS")
    # Kaggle omits zero-valued counts, so a missing count can be a real 0;
    # a summary without even its tier is hollow and must not publish 0.
    if not (notebooks and notebooks.get("tier") and datasets and datasets.get("tier")):
        print("  Kaggle profile lacks notebook/dataset summaries", file=sys.stderr)
        return None
    medals = {
        "notebook_bronze": int(notebooks.get("totalBronzeMedals", 0)),
        "dataset_silver": int(datasets.get("totalSilverMedals", 0)),
    }
    # Zero bronze would mean the summary came back hollow, not that every
    # medal vanished: refuse rather than publish it.
    if medals["notebook_bronze"] <= 0:
        print(f"  Implausible medal counts {medals}, skipping", file=sys.stderr)
        return None
    return medals


# ---------- Competition ranks ----------


def kaggle_rank(slug: str, user: str) -> tuple[int, int] | None:
    """Our rank and the number of teams on a Kaggle leaderboard download.

    The download is the public leaderboard, and the README labels each rank
    to match. Any doubt returns None so the README keeps its old value.
    """
    with tempfile.TemporaryDirectory() as tmp:
        result = subprocess.run(
            kaggle_cmd() + ["competitions", "leaderboard", slug, "--download", "-p", tmp],
            capture_output=True, text=True, timeout=300,
        )
        zips = list(Path(tmp).glob("*.zip"))
        if result.returncode != 0 or len(zips) != 1:
            print(f"  {slug}: leaderboard download failed {result.stderr[-300:]}", file=sys.stderr)
            return None
        with zipfile.ZipFile(zips[0]) as zf:
            names = [n for n in zf.namelist() if n.endswith(".csv")]
            if len(names) != 1:
                print(f"  {slug}: unexpected archive {zf.namelist()}", file=sys.stderr)
                return None
            text = zf.read(names[0]).decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(text)))
    mine = [r for r in rows
            if user in [u.strip() for u in (r.get("TeamMemberUserNames") or "").split(",")]]
    if len(mine) != 1:
        print(f"  {slug}: {len(mine)} rows for {user}", file=sys.stderr)
        return None
    rank, total = int(mine[0]["Rank"]), len(rows)
    return (rank, total) if 1 <= rank <= total else None


def signate_rank(leaderboard: str, public_key: str) -> tuple[int, int] | None:
    """Our position and the team count on a published SIGNATE private board.

    The board is read page by page (without fetch_count/fetch_offset the API
    stops at 50 rows). Returns None until the private board is published.
    """
    base = f"https://api.competition.signate.jp/api/leaderboard/{leaderboard}"
    try:
        meta = requests.get(f"{base}/metadata", timeout=60)
        meta.raise_for_status()
        if not meta.json().get("is_private_evaluation_published"):
            print(f"  SIGNATE {leaderboard}: private board not published yet")
            return None
        rows, total = [], None
        for _ in range(200):  # 20,000 rows at most; never loop on a misbehaving API
            if total is not None and len(rows) >= total:
                break
            resp = requests.get(
                f"{base}/private_evaluation/list",
                params={"fetch_count": 100, "fetch_offset": len(rows)}, timeout=60,
            )
            resp.raise_for_status()
            data = resp.json()
            total = int(data["total_count"])
            page = data["leaderboard_list"]
            if not page:
                break
            rows += page
    except Exception as exc:
        print(f"  SIGNATE {leaderboard}: {exc}", file=sys.stderr)
        return None
    if not rows or len(rows) != total:
        print(f"  SIGNATE {leaderboard}: got {len(rows)} of {total} rows", file=sys.stderr)
        return None
    hits = [i for i, row in enumerate(rows, 1)
            if any(m.get("public_key") == public_key for m in row.get("team_member_list") or [])]
    if len(hits) != 1:
        print(f"  SIGNATE {leaderboard}: {len(hits)} rows for our key", file=sys.stderr)
        return None
    return hits[0], total


def update_ranks(readme: str, entries: list[dict]) -> str:
    """Write each configured competition rank between its README markers."""
    for e in entries:
        # One bad board or config entry must not stop the rest of the daily update.
        try:
            marker = e["marker"]
            if (f"<!-- {marker}_START -->" not in readme
                    or f"<!-- {marker}_END -->" not in readme):
                print(f"  WARNING: marker {marker} missing from README", file=sys.stderr)
                continue
            if e["source"] == "kaggle":
                got = kaggle_rank(e["slug"], e["user"])
            elif e["source"] == "signate":
                got = signate_rank(e["leaderboard"], e["public_key"])
            else:
                print(f"  WARNING: unknown source {e['source']}", file=sys.stderr)
                continue
        except Exception as exc:
            print(f"  WARNING: rank {e} failed: {exc!r}", file=sys.stderr)
            continue
        print(f"  {marker}: {got}")
        if got is not None:
            readme = replace_marker(readme, marker, f"{got[0]}/{got[1]}")
    return readme


def get_actions_activity() -> dict | None:
    """Count the automation that actually runs: workflows, cron, runs per month.

    Everything here is measured, not declared: a workflow counts as scheduled
    only if it really fired on `schedule` in the window, and disabled workflows
    are left out.
    """
    env = gh_env()
    since = (date.today() - timedelta(days=30)).isoformat()

    repos = []
    page = 1
    while True:
        out = run_env([
            "gh", "api",
            f"user/repos?per_page=100&affiliation=owner&page={page}",
            "--jq", '.[] | [.full_name, (.private|tostring),'
                    ' (.fork|tostring), (.archived|tostring)] | @tsv',
        ], env)
        if out is None:
            return None
        rows = [x.split("\t") for x in out.split("\n") if x]
        # Page on the raw count: filtering first would end the loop early.
        # Public only: the counts must not depend on which private repositories
        # a given token happens to reach, and a visitor cannot see them anyway.
        repos += [
            r[:2] for r in rows
            if r[1] == "false" and r[2] == "false" and r[3] == "false"
        ]
        if len(rows) < 100:
            break
        page += 1

    if not repos:
        print("  Repo listing empty, skipping activity stats", file=sys.stderr)
        return None

    active = scheduled = runs = 0
    for full, _private in repos:
        out = run_env([
            "gh", "api", f"repos/{full}/actions/workflows?per_page=100",
            "--jq", '.workflows[] | select(.state == "active") | .id',
        ], env)
        ids = [x for x in (out or "").split("\n") if x]
        active += len(ids)

        n = run_env([
            "gh", "api",
            f"repos/{full}/actions/runs?created=%3E%3D{since}&per_page=1",
            "--jq", ".total_count",
        ], env)
        if n and n.isdigit():
            runs += int(n)

        for wid in ids:
            c = run_env([
                "gh", "api",
                f"repos/{full}/actions/workflows/{wid}/runs"
                f"?event=schedule&created=%3E%3D{since}&per_page=1",
                "--jq", ".total_count",
            ], env)
            if c and c.isdigit() and int(c) > 0:
                scheduled += 1

    return {
        "repos": len(repos),
        "active_workflows": active,
        "scheduled": scheduled,
        "runs_30d": runs,
    }


def get_mlb_analysis_count() -> int | None:
    # every notebook in the repo, including analyses-2022-2024/ (merged from
    # mlb-data-analysis); the notebooks/sql/ copies repeat other notebooks
    output = run([
        "gh", "api",
        "repos/yasumorishima/mlb-statcast-visualization/git/trees/HEAD?recursive=1",
        "--jq", '[.tree[] | select(.path | endswith(".ipynb")) | select(.path | contains("/sql/") | not)] | length',
    ])
    try:
        count = int(output)
        return count if count > 0 else None
    except ValueError:
        return None


# The Japanese speech rules for daisy/MathCAT start at #720; #665 has its own row.
# Only PRs whose title starts with "ja" or mentions Japanese are counted, so a
# later PR outside the Japanese rules does not change the number.
MATHCAT_REPO = "daisy/MathCAT"
MATHCAT_FIRST_JA_PR = 720
MATHCAT_MARKER = "MATHCAT_JA"


def get_mathcat_ja_prs() -> tuple[int, int] | None:
    """(count, highest number) of the owner's merged Japanese MathCAT PRs from #720 on."""
    output = run([
        "gh", "pr", "list", "--repo", MATHCAT_REPO, "--author", "yasumorishima",
        "--state", "merged", "--limit", "1000", "--json", "number,title",
        "--jq", (f'[.[] | select(.number >= {MATHCAT_FIRST_JA_PR} and '
                 f'(.title | test("^ja[: ]|Japanese"; "i"))) | .number] | [length, max] | @tsv'),
    ])
    try:
        count, newest = (int(x) for x in output.split("\t"))
    except ValueError:
        return None
    return (count, newest) if count > 0 else None


def mathcat_ja_text(count: int, newest: int) -> str:
    return (f"[#{MATHCAT_FIRST_JA_PR}-{newest}](https://github.com/{MATHCAT_REPO}/pull/{newest})"
            f" | Japanese speech rules, {count} merged PRs")


def update_mathcat_ja(readme: str, prs: tuple[int, int] | None) -> str:
    """Rewrite the MathCAT row. Merged PRs never go away, so a smaller count or
    an older newest PR means the fetch went wrong: keep the old text."""
    m = re.search(rf"<!-- {MATHCAT_MARKER}_START -->\[#\d+-(\d+)\].*?, (\d+) merged PRs<!-- {MATHCAT_MARKER}_END -->", readme)
    if m is None:
        print("  WARNING: MathCAT marker not found, skipping", file=sys.stderr)
        return readme
    if prs is None:
        print("  Skipping MathCAT update (API unavailable)")
        return readme
    count, newest = prs
    old_newest, old_count = int(m.group(1)), int(m.group(2))
    if count < old_count or newest < old_newest:
        print(f"  Skipping MathCAT update: {count} PRs up to #{newest} is below the "
              f"current {old_count} up to #{old_newest}", file=sys.stderr)
        return readme
    return replace_marker(readme, MATHCAT_MARKER, mathcat_ja_text(count, newest))


# ---------- Versions in the tech stack lines ----------

# (marker, repository, [(name in the README, npm package, parts of the version shown)])
STACKS = [
    (marker, repo, [("Next.js", "next", 1), ("TypeScript", "typescript", 2),
                    ("Tailwind CSS", "tailwindcss", 1)])
    for marker, repo in (("STACK_MINAMI", "minami-baseball-ob"),
                         ("STACK_FUNNIES", "yokohama-funnies"))
]


def get_locked_versions(repo: str) -> dict[str, str]:
    """Installed npm versions from package-lock.json; empty when it cannot be read."""
    output = run_env([
        "gh", "api", f"repos/yasumorishima/{repo}/contents/package-lock.json",
        "-H", "Accept: application/vnd.github.raw",
    ], gh_env())
    try:
        packages = json.loads(output or "")["packages"]
        return {name.removeprefix("node_modules/"): str(entry["version"])
                for name, entry in packages.items()
                if name.startswith("node_modules/") and "version" in entry}
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
        return {}


def update_stack(readme: str, marker: str, items: list[tuple[str, str, int]],
                 versions: dict[str, str]) -> str:
    """Rewrite only the numbers inside the marker. An unreadable version keeps the old one."""
    m = re.search(rf"<!-- {marker}_START -->(.*?)<!-- {marker}_END -->", readme, re.DOTALL)
    if m is None:
        print(f"  WARNING: {marker} marker not found, skipping", file=sys.stderr)
        return readme
    text = m.group(1)
    for label, package, parts in items:
        found = re.match(r"\d{1,4}(?:\.\d{1,4})*", versions.get(package, ""))
        if found is None:
            print(f"  WARNING: no version for {package}, keeping the old one", file=sys.stderr)
            continue
        shown = ".".join(found.group(0).split(".")[:parts])
        text = re.sub(rf"{re.escape(label)} \d+(?:\.\d+)*", f"{label} {shown}", text)
    return replace_marker(readme, marker, text)


def replace_marker(text: str, marker: str, replacement: str) -> str:
    pattern = rf"(<!-- {marker}_START -->).*?(<!-- {marker}_END -->)"
    return re.sub(
        pattern, lambda m: f"{m.group(1)}{replacement}{m.group(2)}", text, flags=re.DOTALL
    )


def update_bronze_in_text(text: str, bronze: int) -> str:
    text = re.sub(r"\d+ Bronze Notebook Medals", f"{bronze} Bronze Notebook Medals", text)
    text = re.sub(
        r"Bronze Medal Notebooks \(\d+\)", f"Bronze Medal Notebooks ({bronze})", text
    )
    text = re.sub(r"All \d+ notebooks", f"All {bronze} notebooks", text)
    return text


def update_competitions_readme(bronze: int) -> None:
    token = os.environ.get("CROSS_REPO_PAT", "")
    if not token:
        print("  CROSS_REPO_PAT not set, skipping kaggle-competitions update")
        return

    tmpdir = tempfile.mkdtemp()
    repo_url = f"https://x-access-token:{token}@github.com/{COMPETITIONS_REPO}.git"

    print(f"  Cloning {COMPETITIONS_REPO}...")
    result = subprocess.run(
        ["git", "clone", "--depth=1", repo_url, tmpdir],
        capture_output=True, text=True, timeout=60,
    )
    if result.returncode != 0:
        print(f"  Clone failed: {result.stderr}", file=sys.stderr)
        return

    readme_path = Path(tmpdir) / "README.md"
    original = readme_path.read_text(encoding="utf-8")
    updated = update_bronze_in_text(original, bronze)

    if updated == original:
        print("  No change in kaggle-competitions README")
        return

    readme_path.write_text(updated, encoding="utf-8")

    subprocess.run(
        ["git", "config", "user.name", "github-actions[bot]"], cwd=tmpdir, check=True
    )
    subprocess.run(
        ["git", "config", "user.email", "github-actions[bot]@users.noreply.github.com"],
        cwd=tmpdir, check=True,
    )
    subprocess.run(["git", "add", "README.md"], cwd=tmpdir, check=True)
    subprocess.run(
        ["git", "commit", "-m", f"docs: update bronze medal count to {bronze}"],
        cwd=tmpdir, check=True,
    )
    subprocess.run(["git", "push"], cwd=tmpdir, check=True)
    print(f"  Pushed kaggle-competitions README (bronze={bronze})")


# ---------- Main ----------


def main():
    config = json.loads(CONFIG.read_text(encoding="utf-8"))

    readme = README.read_text(encoding="utf-8")

    # OSS stats from oss-contributions (single source of truth)
    print("Fetching oss-contributions README...")
    oss_readme = fetch_oss_readme()
    if oss_readme:
        readme = sync_oss_stats(readme, oss_readme)
    else:
        print("  WARNING: Could not fetch oss-contributions README, skipping OSS sync")

    # Kaggle datasets
    print("Fetching Kaggle dataset count...")
    dataset_count = get_kaggle_dataset_count()
    print(f"  Datasets: {dataset_count}")
    if dataset_count is not None:
        readme = replace_marker(
            readme, "KAGGLE_DS_STATS", f"{dataset_count} public datasets"
        )
    else:
        print("  Skipping Kaggle dataset update (API unavailable)")

    # Kaggle competitions
    kaggle_title = config.get("kaggle_title", "Notebooks Expert")
    print("Fetching Kaggle medal counts...")
    medals = get_kaggle_medals()
    print(f"  Medals: {medals}")
    if medals is not None:
        bronze = medals["notebook_bronze"]
        kaggle_comp_text = f"{kaggle_title} | \U0001f949 {bronze} Bronze Notebook Medals"
        readme = replace_marker(readme, "KAGGLE_COMP_STATS", kaggle_comp_text)
        readme = update_bronze_in_text(readme, bronze)
    else:
        print("  Skipping medal update (Kaggle profile unavailable)")

    # Competition ranks (an old value stays when a board cannot be read)
    print("Fetching competition ranks...")
    readme = update_ranks(readme, config.get("competition_ranks", []))

    # MLB analysis count
    print("Fetching MLB analysis count...")
    mlb_count = get_mlb_analysis_count()
    print(f"  MLB analyses: {mlb_count}")
    if mlb_count is not None:
        readme = replace_marker(readme, "MLB_STATS", f"{mlb_count} analyses")
    else:
        print("  Skipping MLB analysis update (API unavailable)")

    # Japanese speech rules in daisy/MathCAT
    print("Fetching MathCAT Japanese PR count...")
    mathcat = get_mathcat_ja_prs()
    print(f"  MathCAT ja PRs: {mathcat}")
    readme = update_mathcat_ja(readme, mathcat)

    # Versions in the tech stack lines
    print("Fetching installed versions...")
    for marker, repo, items in STACKS:
        readme = update_stack(readme, marker, items, get_locked_versions(repo))

    # Career years (started 2008)
    career_years = date.today().year - 2008
    readme = replace_marker(readme, "CAREER_YEARS", str(career_years))
    print(f"  Career years: {career_years}")

    README.write_text(readme, encoding="utf-8")
    print("Profile README.md updated.")

    print("Rendering contribution skyline...")
    try:
        for path in skyline.write("yasumorishima"):
            print(f"  Wrote {path.name}")
    except Exception as e:
        print(f"  WARNING: skyline failed: {e}", file=sys.stderr)

    print("Measuring GitHub Actions activity...")
    activity = get_actions_activity()
    print(f"  Activity: {activity}")

    # At-a-glance dashboard (self-hosted SVG, no third-party badge service)
    # Fail closed: if a source was unreachable the README keeps its old numbers,
    # so the card must keep its old numbers too rather than publish zeros.
    if not OSS_TOTALS or activity is None or medals is None:
        print("Skipping dashboard: incomplete stats this run")
        return

    print("Rendering dashboard...")
    tiles = [
        (str(OSS_TOTALS.get("prs", 0)), "open-source pull requests",
         f"{OSS_TOTALS.get('merged', 0)} merged"),
        (str(OSS_TOTALS.get("repos", 0)), "upstream repositories", "contributed to"),
        (str(config.get("pypi_packages", 0)), "PyPI packages", "published and maintained"),
        (f"{activity['active_workflows']:,}", "active workflows",
         f"across {activity['repos']} public repositories"),
        (f"{activity['scheduled']:,}", "of them on a schedule", "fired on cron this month"),
        (f"{activity['runs_30d']:,}", "workflow runs", "in the last 30 days"),
        (str(medals["notebook_bronze"]), "Kaggle notebook medals",
         f"bronze, {kaggle_title}"),
        (str(medals["dataset_silver"]), "Kaggle dataset medals", "silver"),
        (str(config.get("production_sites", 0)), "web apps in production",
         "on Vercel and the Internet Computer"),
    ]
    for path in dashboard.write(tiles, date.today().isoformat()):
        print(f"  Wrote {path.name}")

    # Cross-repo: kaggle-competitions
    print("\nUpdating kaggle-competitions README...")
    try:
        update_competitions_readme(medals["notebook_bronze"])
    except Exception as e:
        print(f"  WARNING: kaggle-competitions update failed: {e}", file=sys.stderr)
        print("  Continuing without kaggle-competitions update.")


if __name__ == "__main__":
    main()
