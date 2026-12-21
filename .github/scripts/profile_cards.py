#!/usr/bin/env python3
"""Build the profile README's stats and language cards as static SVGs.

Reads public data from the GitHub GraphQL API and writes light and dark
versions of each card to the output folder. Needs GITHUB_TOKEN and a user name.
Usage: profile_cards.py <user> <output-dir>
"""
import json
import os
import sys
import urllib.request
from html import escape
from pathlib import Path

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    pullRequests { totalCount }
    issues { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      contributionCalendar { totalContributions }
    }
  }
}
"""

THEMES = {
    "light": {"bg": "#ffffff", "border": "#d1d9e0", "title": "#1f2328", "text": "#59636e", "value": "#1f2328", "icon": "#0969da", "track": "#eff2f5"},
    "dark": {"bg": "#0d1117", "border": "#3d444d", "title": "#f0f6fc", "text": "#9198a1", "value": "#f0f6fc", "icon": "#4493f8", "track": "#212830"},
}

# 16x16 Octicons paths (MIT licensed, github.com/primer/octicons)
ICONS = {
    "star": "M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.751.751 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Z",
    "commit": "M11.93 8.5a4.002 4.002 0 0 1-7.86 0H.75a.75.75 0 0 1 0-1.5h3.32a4.002 4.002 0 0 1 7.86 0h3.32a.75.75 0 0 1 0 1.5Zm-1.43-.75a2.5 2.5 0 1 0-5 0 2.5 2.5 0 0 0 5 0Z",
    "pr": "M1.5 3.25a2.25 2.25 0 1 1 3 2.122v5.256a2.251 2.251 0 1 1-1.5 0V5.372A2.25 2.25 0 0 1 1.5 3.25Zm5.677-.177L9.573.677A.25.25 0 0 1 10 .854V2.5h1A2.5 2.5 0 0 1 13.5 5v5.628a2.251 2.251 0 1 1-1.5 0V5a1 1 0 0 0-1-1h-1v1.646a.25.25 0 0 1-.427.177L7.177 3.427a.25.25 0 0 1 0-.354Z",
    "issue": "M8 9.5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM8 0a8 8 0 1 1 0 16A8 8 0 0 1 8 0ZM1.5 8a6.5 6.5 0 1 0 13 0 6.5 6.5 0 0 0-13 0Z",
    "repo": "M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z",
    "graph": "M1.5 1.75V13.5h13.75a.75.75 0 0 1 0 1.5H.75a.75.75 0 0 1-.75-.75V1.75a.75.75 0 0 1 1.5 0Zm14.28 2.53-5.25 5.25a.75.75 0 0 1-1.06 0L7 7.06 4.28 9.78a.751.751 0 0 1-1.042-.018.751.751 0 0 1-.018-1.042l3.25-3.25a.75.75 0 0 1 1.06 0L10 7.94l4.72-4.72a.751.751 0 0 1 1.042.018.751.751 0 0 1 .018 1.042Z",
}

W, H = 420, 195
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def fetch(login: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors"):
        sys.exit(f"GraphQL error: {body['errors']}")
    return body["data"]["user"]


def frame(t: dict, title: str, inner: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title>"
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="6" fill="{t["bg"]}" stroke="{t["border"]}"/>'
        f'<g font-family="{FONT}">'
        f'<text x="24" y="36" font-size="15" font-weight="600" fill="{t["title"]}">{escape(title)}</text>'
        f"{inner}</g></svg>"
    )


def fmt(n: int) -> str:
    return f"{n/1000:.1f}k" if n >= 10000 else f"{n:,}"


def stats_card(u: dict, t: dict) -> str:
    cc = u["contributionsCollection"]
    rows = [
        ("graph", "Contributions (last year)", cc["contributionCalendar"]["totalContributions"]),
        ("commit", "Commits (last year)", cc["totalCommitContributions"]),
        ("pr", "Pull requests", u["pullRequests"]["totalCount"]),
        ("issue", "Issues", u["issues"]["totalCount"]),
        ("repo", "Public repositories", u["repositories"]["totalCount"]),
        ("star", "Stars earned", sum(r["stargazerCount"] for r in u["repositories"]["nodes"])),
    ]
    out = []
    for i, (icon, label, value) in enumerate(rows):
        y = 64 + i * 22
        out.append(
            f'<path transform="translate(24 {y-12})" d="{ICONS[icon]}" fill="{t["icon"]}"/>'
            f'<text x="50" y="{y}" font-size="13" fill="{t["text"]}">{label}</text>'
            f'<text x="{W-24}" y="{y}" font-size="13" font-weight="600" text-anchor="end" fill="{t["value"]}">{fmt(value)}</text>'
        )
    return frame(t, "GitHub Overview", "".join(out))


def readable(color: str, t: dict) -> str:
    """Lighten very dark language colours on the dark card so they stay visible."""
    if t["bg"] != "#0d1117":
        return color
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    if 0.2126 * r + 0.7152 * g + 0.0722 * b > 60:
        return color
    mix = lambda c: round(c + (255 - c) * 0.45)
    return f"#{mix(r):02x}{mix(g):02x}{mix(b):02x}"


def langs_card(u: dict, t: dict) -> str:
    totals: dict = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            name = e["node"]["name"]
            prev = totals.get(name, (0, e["node"]["color"] or "#8b949e"))
            totals[name] = (prev[0] + e["size"], prev[1])
    ranked = sorted(totals.items(), key=lambda kv: kv[1][0], reverse=True)
    top = ranked[:5]
    if len(ranked) > 5:
        top[-1] = ("Other", (sum(v[0] for _, v in ranked[4:]), "#8b949e"))
    total = sum(v[0] for _, v in ranked) or 1
    x0, x1 = 130, W - 78
    rows = []
    for i, (name, (size, color)) in enumerate(top):
        y = 64 + i * 26
        pct = size / total
        c = readable(color, t)
        rows.append(
            f'<text x="24" y="{y}" font-size="13" fill="{t["value"]}">{escape(name)}</text>'
            f'<rect x="{x0}" y="{y-8}" width="{x1-x0}" height="8" rx="4" fill="{t["track"]}"/>'
            f'<rect x="{x0}" y="{y-8}" width="{max(pct*(x1-x0), 8):.1f}" height="8" rx="4" fill="{c}"/>'
            f'<text x="{W-24}" y="{y}" font-size="13" text-anchor="end" fill="{t["text"]}">{pct*100:.1f}%</text>'
        )
    return frame(t, "Most Used Languages", "".join(rows))


def main() -> None:
    login, out = sys.argv[1], Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    u = fetch(login)
    for mode, t in THEMES.items():
        (out / f"stats-{mode}.svg").write_text(stats_card(u, t))
        (out / f"languages-{mode}.svg").write_text(langs_card(u, t))
    print("wrote", sorted(p.name for p in out.iterdir()))


if __name__ == "__main__":
    main()
