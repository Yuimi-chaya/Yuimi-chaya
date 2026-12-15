"""Refresh the contribution badges without changing hand-written profile text."""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urlencode

USER = "Yuimi-chaya"
FILES = (Path("README.md"), Path("README.en.md"))
BADGE = re.compile(
    r'<a href="https://github.com/([\w.-]+/[\w.-]+)/(?:commits|pulls)[^"]*">'
    r'<img src="https://img.shields.io/badge/(commits|PRs)-(\d+)-[^"]+" alt="(\d+) (?:commits|PRs)" />'
)


def api(*args):
    return subprocess.check_output(["gh", "api", *args], text=True)


def counts(repo):
    # No sha parameter: GitHub uses the default branch and resolves the author's account.
    pages = api(f"repos/{repo}/commits?author={USER}&per_page=100",
                "--paginate", "--jq", "length").split()
    if not pages:
        raise RuntimeError(f"No commit response for {repo}")
    query = urlencode({"q": f"repo:{repo} is:pr author:{USER}", "per_page": 1})
    prs = json.loads(api("search/issues?" + query))
    if prs["incomplete_results"]:
        raise RuntimeError(f"Incomplete PR search for {repo}")
    return {"commits": sum(map(int, pages)), "PRs": prs["total_count"]}


def main():
    originals = {path: path.read_text(encoding="utf-8") for path in FILES}
    keys = [(m[1], m[2]) for m in BADGE.finditer(originals[FILES[0]])]
    repos = sorted({repo for repo, _ in keys})
    expected = sorted((repo, kind) for repo in repos for kind in ("commits", "PRs"))
    for path, text in originals.items():
        if not repos or sorted((m[1], m[2]) for m in BADGE.finditer(text)) != expected:
            raise ValueError(f"Missing or duplicate badges in {path}")

    stats = {repo: counts(repo) for repo in repos}
    print(stats)

    def replace(match):
        value = str(stats[match[1]][match[2]])
        return (match[0].replace(f"/badge/{match[2]}-{match[3]}-", f"/badge/{match[2]}-{value}-")
                .replace(f'alt="{match[4]} ', f'alt="{value} '))

    for path, text in originals.items():
        updated = BADGE.sub(replace, text)
        if updated != text:
            path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
