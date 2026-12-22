# AgentOne for Mac

Give your AI agent an isolated Linux computer on your Mac. Watch it work, take control when needed and keep its files in Saved Work.

AgentOne is a personal project by [Viraf Sarkari](https://github.com/viraf-pro). This repository hosts release information and the signed update feed. The application source is private.

## AgentOne 0.7.11 Beta

**[Download the DMG](https://github.com/viraf-pro/agent-one-releases/releases/download/v0.7.11/AgentOne-0.7.11-arm64.dmg)** · [Release notes, ZIP and checksums](https://github.com/viraf-pro/agent-one-releases/releases/tag/v0.7.11)

Requires Apple Silicon and macOS 26 or later. The disk image and app are signed and notarized. HakoVM is included. Use trusted clients and test data during the beta.

**Updating from 0.5.4 through 0.7.10?** Finish tasks, turn off virtual computers and disconnect active agents. Choose **AgentOne → Check for Updates…** with **Include Beta Releases** selected. After relaunch, check for 0.7.11 (61). Keep your existing MCP settings.

[Read the changelog](https://viraf-pro.github.io/agent-one-releases/#v0-7-11) for the new permission choices, tool refresh and pause diagnostics.

**Try a browser command** — Ask your agent to request a new local Debian Browser or Alpine Browser Mini with `shell_commands: true`. Match the code in AgentOne. Choose **Allow Desktop and Shell** to grant direct commands for this connection. Ask the agent to verify `shell_commands_approved`, run `id -u && pwd` and open a test page. Use **Allow Desktop Only** to decline direct commands while allowing desktop control, or **Deny** to reject the connection.

**Try Omarchy** — Choose **Templates → Omarchy → Prepare** and select the signed [Try Omarchy 1.5.0 app](https://github.com/omacom/try-omarchy/releases/tag/v1.5.0). Allow 30 GiB free for initial setup. Create the computer locally and select **Until I remove it**. Its private 20 GiB disk keeps files and sign-ins, so use test accounts.

### First installation

1. Open the DMG, drag AgentOne into Applications and launch the installed app.
2. Open **Library → Templates** and prepare **Alpine · Browser Mini** for a desktop, or choose **Import Image…** and enter a trusted public Linux ARM64 image such as `python:3.13-alpine` for commands.
3. Use **Connections → Connect Agent** (⌘K) to set up and verify your agent client.

If you're upgrading from 0.5.3 or earlier, finish your tasks, turn off the computers and quit AgentOne. Replace the app in its existing location to preserve your MCP command. Reopen AgentOne and reconnect your client. If you use remote hosts, update both Macs to 0.7.11.

For future releases, choose **AgentOne → Check for Updates…**. The **Software Update** submenu lets you enable daily checks and choose stable or beta updates. GitHub's source archives contain only the release site files.

[Update feed](https://viraf-pro.github.io/agent-one-releases/appcast.xml) · [Release information](https://viraf-pro.github.io/agent-one-releases/)
