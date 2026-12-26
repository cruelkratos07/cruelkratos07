from pathlib import Path
from html import escape
import json
import subprocess
import xml.etree.ElementTree as ET

user = "cruelkratos07"
query = """
query($login: String!) {
  user(login: $login) {
    repositories(privacy: PUBLIC, ownerAffiliations: OWNER) { totalCount }
    contributionsCollection {
      totalCommitContributions
      contributionCalendar { totalContributions }
    }
  }
}
"""
result = subprocess.check_output(["gh", "api", "graphql", "-f", f"login={user}", "-f", f"query={query}"])
account = json.loads(result)["data"]["user"]
activity = account["contributionsCollection"]
wings = Path("wings.txt").read_text().splitlines()


def render(compact):
    width, left, right = (528, 24, 504) if compact else (1024, 34, 530)
    body = []

    def text(x, y, value, color="#e2edf6", size=18, anchor="start", attrs=""):
        body.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                    f'text-anchor="{anchor}" {attrs}>{escape(str(value))}</text>')

    y = 42 if compact else 55

    def section(title):
        nonlocal y
        text(left, y, title, "#58baff", 19, attrs='font-weight="bold"')
        start = left + 12*len(title) + 14
        body.append(f'<path d="M{start} {y-6}H{right}" stroke="#354655"/>')
        y += 37

    def row(label, value):
        nonlocal y
        text(left, y, label, "#ffb455")
        text(right, y, value, anchor="end")
        start, end = left + 11*len(label) + 9, right - 11*len(str(value)) - 9
        if end > start:
            body.append(f'<path d="M{start} {y-3}H{end}" stroke="#506477" stroke-width="2" stroke-dasharray="2 7"/>')
        y += 29

    section(f"{user}@github")
    row("Name", "Divya Prakash")
    row("Campus", "IIT Kharagpur")
    row("Degree", "B.Tech. Chemical Engineering")
    row("Internship", "Software Engineering @ Purplle")
    row("Focus", "Backend systems, ML")
    y += 19
    section("~/toolbox")
    row("Languages", "Python, C++, C, JavaScript")
    row("Backend", "FastAPI, PostgreSQL, Redis")
    row("AI", "LangGraph, MCP")
    row("Codeforces", "Expert / 1615 peak")
    row("CodeChef", "4 stars / 1804 peak")
    y += 19
    section("~/github")
    row("Public repos", account["repositories"]["totalCount"])
    row("Commits / year", activity["totalCommitContributions"])
    row("Contributions / year", activity["contributionCalendar"]["totalContributions"])

    # Keep the figure beside the stats on desktop and below them on narrow screens.
    x, top, scale = (92, y + 12, 0.84) if compact else (581, 32, 1)
    body.append(f'<g transform="translate({x} {top}) scale({scale})" text-rendering="geometricPrecision">')
    for i, line in enumerate(wings):
        if line:
            opacity = min(1, 0.2 + (len(wings) - i) / 24)
            text(0, i * 7.2, line.replace(" ", "\u00a0"), "#e1e3e5", 7.6,
                 attrs=f'opacity="{opacity:.2f}" textLength="{len(line) * 4.55:.2f}" lengthAdjust="spacingAndGlyphs"')
    body.append("</g>")
    height = round(top + scale * len(wings) * 7.2 + 16) if compact else y + 19
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="Consolas, 'Liberation Mono', monospace" xml:space="preserve">
<title>Divya Prakash · {user}</title>
<rect width="100%" height="100%" fill="#0d1117"/>
""" + "\n".join(body) + "\n</svg>\n"
    ET.fromstring(svg)
    return svg


for name, compact in [("profile", False), ("compact", True)]:
    Path(f"assets/{name}.svg").write_text(render(compact), encoding="utf-8")
