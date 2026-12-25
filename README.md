# AgentOne for Mac

Give your AI agent an isolated Linux computer on your Mac. Watch it work, take control when needed and keep its files in Saved Work.

AgentOne is a personal project by [Viraf Sarkari](https://github.com/viraf-pro). This repository hosts release information and the signed update feed. The application source is private.

## AgentOne 1.0.0 Beta

**[Download the DMG](https://github.com/viraf-pro/agent-one-releases/releases/download/v1.0.0/AgentOne-1.0.0-arm64.dmg)** · [Release notes, ZIP and checksums](https://github.com/viraf-pro/agent-one-releases/releases/tag/v1.0.0)

Requires Apple Silicon and macOS 26 or later. The disk image and app are signed and notarized. HakoVM is included. Use trusted clients and test data during the beta.

**Updating from 0.5.4 through 0.7.12?** Finish tasks, turn off virtual computers and disconnect active agents. Choose **AgentOne → Check for Updates…** with **Include Beta Releases** selected. After relaunch, check for 1.0.0 (85). Keep your existing MCP settings.

[Read the changelog](https://viraf-pro.github.io/agent-one-releases/#v1-0-0) for browser jobs, guest recordings, private images and remote file retrieval.

Open **Help → First Task Guide** to try the workflow. The free GitHub beta uses Sparkle and contains no StoreKit purchases.

### Run Turnstone Server

1. Open **Connections → Turnstone Server**. Allow at least 24 GiB free on APFS. Choose **Prepare Ubuntu**, then **Start Server** and review web access.
2. Choose **Verify Installer** and wait for **Ready for setup**. In Turnstone, open **Settings → Devices → Add a computer** and copy a fresh server command. Paste it only into AgentOne’s secure field.
3. Choose **Install Turnstone** and review permissions. **Install and Link** can finish in one step. **Install Only** lets you return later. Wait for **Ready to link** before turning off the server.
4. To finish later, start the same server and use **Link Server** with a fresh command. Match the server name and confirm it is online in Turnstone Devices. Check the model on that server before sending work.

The Ubuntu disk keeps the server identity and `/data` separately from Saved Work. Wait for **Off** before quitting or updating. Remove an unwanted server from Turnstone Devices before moving its disk to Trash. If you only need MCP, use **Connect Agent** as before.

### Other features

**Try a browser command** — Ask your agent to request a new local Debian Browser or Alpine Browser Mini with `shell_commands: true`. Match the code in AgentOne. Choose **Allow Desktop and Shell** to grant direct commands for this connection. Ask the agent to verify `shell_commands_approved`, run `id -u && pwd` and open a test page. Use **Allow Desktop Only** to decline direct commands while allowing desktop control, or **Deny** to reject the connection.

**Try Omarchy** — Choose **Templates → Omarchy → Prepare** and select the signed [Try Omarchy 1.5.0 app](https://github.com/omacom/try-omarchy/releases/tag/v1.5.0). Allow 30 GiB free for initial setup. Create the computer locally and select **Until I remove it**. Its private 20 GiB disk keeps files and sign-ins, so use test accounts.

### First installation

1. Open the DMG, drag AgentOne into Applications and launch the installed app.
2. Open **Library → Templates** and prepare **Alpine · Browser Mini** for a desktop, or choose **Import Image…** and enter a trusted public Linux ARM64 image such as `python:3.13-alpine` for commands.
3. Use **Connections → Connect Agent** (⌘K) to set up and verify your agent client.

If you're upgrading from 0.5.3 or earlier, finish your tasks, turn off the computers and quit AgentOne. Replace the app in its existing location to preserve your MCP command. Reopen AgentOne and reconnect your client. If you use remote hosts, update both Macs to 1.0.0.

For future releases, choose **AgentOne → Check for Updates…**. The **Software Update** submenu lets you enable daily checks and choose stable or beta updates. GitHub's source archives contain only the release site files.

[Update feed](https://viraf-pro.github.io/agent-one-releases/appcast.xml) · [Release information](https://viraf-pro.github.io/agent-one-releases/)

## Website updates

Publishing a GitHub prerelease with a tag such as `v1.0.1` refreshes the [website feed](https://github.com/viraf-pro/agent-one-releases/actions/workflows/website-feed.yml). Upload `AgentOne-1.0.1-arm64.dmg` before publishing the draft. Include the build number as `Build 86` and a bulleted `### What changed` section in the release notes. Use the actual version and build for each release.

The workflow also reconciles edits and withdrawals, runs daily, and can be rerun with **Run workflow** after a late upload. It writes only `releases.json` on the generated `website-feed` branch. Continue to publish and sign the Sparkle appcast separately.
