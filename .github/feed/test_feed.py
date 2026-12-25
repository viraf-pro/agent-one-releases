import unittest
from generate import generate, REPO


def beta(version, **kwargs):
    file = f"AgentOne-{version}-arm64.dmg"
    release = dict(tag_name="v" + version, draft=False, prerelease=True,
                   published_at="2026-12-25T01:11:27Z", assets=[dict(
                       name=file, state="uploaded", size=42,
                       browser_download_url=f"{REPO}/releases/download/v{version}/{file}")])
    return {**release, **kwargs}


class WebsiteFeed(unittest.TestCase):
    def test_release_notes(self):
        body = """## AgentOne 1.1.0 Beta · Build 86

**[Download](https://example.org)**

### What changed since 1.0.0

- **Try this.** [Read](https://example.org) more.
- Next
  line.

### Install or update
- Ignore me
"""
        self.assertEqual(generate([beta("1.1.0", body=body)])[0], dict(
            version="1.1.0", build=86, date="2026-12-25", title="AgentOne 1.1.0 Beta",
            changes=["Try this. Read more.", "Next line."]))

    def test_visibility_and_assets(self):
        wrong_host = beta("9.0.0")
        wrong_host["assets"][0]["browser_download_url"] = "https://example.org/file.dmg"
        pending = beta("8.0.0")
        pending["assets"][0]["state"] = "new"
        empty = beta("7.0.0")
        empty["assets"][0]["size"] = 0
        records = [beta("1.0.0"), beta("1.0.1", draft=True), beta("1.0.2", prerelease=False),
                   beta("1.0.3", published_at=None), beta("1.0.4", assets=[]), beta("2.0.0-rc"),
                   pending, empty, wrong_host]
        self.assertEqual(generate(records), generate([beta("1.0.0")]))
        with self.assertRaises(ValueError):
            generate([])

    def test_numeric_order_edits_and_removal(self):
        releases = [beta("1.0.9"), beta("1.0.10", body="## New tools\n\nOpen the menu.")]
        feed = generate(releases)
        self.assertEqual([r["version"] for r in feed], ["1.0.10", "1.0.9"])
        self.assertEqual(feed[0]["title"], "New tools")
        self.assertIsNone(feed[0]["build"])
        releases[1]["body"] = "Use the shortcut."
        self.assertEqual(generate(releases)[0]["changes"], ["Use the shortcut."])
        self.assertEqual(generate(releases[:1])[0]["version"], "1.0.9")
