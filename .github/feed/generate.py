"""Convert GitHub beta releases to plain text for the AgentOne website."""
import json
import re
import sys

TAG = re.compile(r"v(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", re.ASCII)
REPO = "https://github.com/viraf-pro/agent-one-releases"


def plain(text):
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return " ".join(text.replace("**", "").replace("`", "").split())


def notes(body, version):
    text = body.replace("\r", "").strip()
    build = re.search(r"\bbuild\s*#?(\d{1,9})\b", text, re.I)
    heading = re.search(r"^#{1,2} +(.+)$", text, re.M)
    title = plain(heading[1]) if heading else ""
    if not title or title.lower().startswith("agentone " + version):
        title = f"AgentOne {version} Beta"

    # Prefer the user-facing changes over setup instructions and checksums.
    section = re.search(r"^#{1,4} +(?:what changed|what.s new|changes|highlights)\b.*$", text, re.I | re.M)
    if section:
        text = text[section.end():]
    text = re.split(r"^#{1,4} +(?:install|update|checksums|sha-?256|what to test|known issues)\b|^\x60{3}", text, maxsplit=1, flags=re.I | re.M)[0]
    bullets = re.findall(r"^[-*+] +(.+(?:\n[ \t]+.+)*)", text, re.M)
    paragraphs = [p for p in text.split("\n\n") if not p.startswith(("#", "**[Download", "[Download"))]
    changes = [plain(p) for p in (bullets or paragraphs) if plain(p)]
    return int(build[1]) if build else None, title, changes or ["See the release notes on GitHub."]


def generate(releases):
    feed = {}
    for release in releases:
        tag = release["tag_name"]
        match = TAG.fullmatch(tag)
        if not match or release["draft"] or not release["prerelease"] or not release["published_at"]:
            continue
        version = tag[1:]
        filename = f"AgentOne-{version}-arm64.dmg"
        if not any(a["name"] == filename and a["state"] == "uploaded" and a["size"] > 0
                   and a["browser_download_url"] == f"{REPO}/releases/download/{tag}/{filename}"
                   for a in release["assets"]):
            print(f"Skipping {tag} until {filename} is uploaded", file=sys.stderr)
            continue
        build, title, changes = notes(release.get("body") or "", version)
        feed[tuple(map(int, match.groups()))] = dict(version=version, build=build,
            date=release["published_at"][:10], title=title, changes=changes)
    if not feed:
        raise ValueError("No downloadable public betas, refusing to replace the website feed")
    return [feed[k] for k in sorted(feed, reverse=True)]


if __name__ == "__main__":
    print(json.dumps(generate(json.load(sys.stdin)), ensure_ascii=False, indent=2))
