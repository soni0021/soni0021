#!/usr/bin/env python3
"""Refresh the BUILDER-LOG section of the profile README with latest public repo activity."""
import json, re, urllib.request, os

USER = "soni0021"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
SKIP = {"soni0021"}

req = urllib.request.Request(
    f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=30&type=owner",
    headers={"Accept": "application/vnd.github+json",
             **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})},
)
repos = json.load(urllib.request.urlopen(req))
lines = []
for r in repos:
    if r["name"] in SKIP or r["archived"] or r["fork"]:
        continue
    desc = (r["description"] or "").strip()
    date = r["pushed_at"][:10]
    lines.append(f"- [{r['name']}]({r['html_url']}) — {desc} · {date}" if desc
                 else f"- [{r['name']}]({r['html_url']}) · {date}")
    if len(lines) == 5:
        break

block = "<!-- BUILDER-LOG:START -->\n**Recently updated**\n" + "\n".join(lines) + "\n<!-- BUILDER-LOG:END -->"
readme = open("README.md").read()
new = re.sub(r"<!-- BUILDER-LOG:START -->.*?<!-- BUILDER-LOG:END -->", block, readme, flags=re.S)
open("README.md", "w").write(new)
print(block)
