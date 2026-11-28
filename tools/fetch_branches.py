"""Print {"repo": ["default_branch", branch_count], ...} as JSON for the given repos.

Usage: python3 -I fetch_branches.py OWNER REPO [REPO ...] > branches.json
Uses $GH_TOKEN if set (higher rate limit). On any error a repo is skipped,
and sections.py falls back to ("main", 1) for it.
"""
import json
import os
import sys
import urllib.request


def get(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-card-builder"}
    token = os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        return json.load(r)


owner, repos = sys.argv[1], sys.argv[2:]
out = {}
for repo in repos:
    try:
        default = get(f"https://api.github.com/repos/{owner}/{repo}")["default_branch"]
        count = len(get(f"https://api.github.com/repos/{owner}/{repo}/branches?per_page=100"))
        out[repo] = [default, count]
    except Exception as e:  # keep going; card falls back to defaults
        print(f"warning: {repo}: {e}", file=sys.stderr)
print(json.dumps(out, indent=2))
