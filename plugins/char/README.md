# Char plugin

<img src="assets/icon.png" width="96" height="96" alt="Char">

Connects an agent to Char's hosted MCP at `https://api.char.com/mcp` and installs the Char skill, which teaches the agent what Home, pages, daily pages, entity pages and todos are and which tool calls do what. Claude Code, Codex and Cursor manifests point to the same server and skill.

## Setup

Installing the plugin adds the server. The agent asks the user to sign in to Char the first time it connects. The user needs a Char account: if they're new to Char, they download it from [char.com/download](https://char.com/download) and sign in there once first. The full guide, with commands for each client, is [setup](skills/char/references/setup.md).

Char also serves the skill files publicly, from this folder, at `https://char.com/skills/char/SKILL.md` and `https://char.com/skills/char/references/{setup,mcp,cli}.md`. Char shows the same files under **Settings → Skills → Use Char in other agents**. Edit them here only; both copies read this folder.

## Data and tools

With `char:read`, the agent can search and read every live page in the account, meetings and their transcripts, todos, contacts, chats, Schedules and History. With `char:write` it can create pages and edit their blocks, add, complete and suggest todos, and add to History. `char:delete` lets it delete pages, contacts and todos, and `char:charlie` lets it change Skills and Schedules. Writes sync to every device. See the [MCP reference](skills/char/references/mcp.md) and the [CLI reference](skills/char/references/cli.md).

## Branding

The bundled square Char icon is used by Codex. Cursor uses the same published icon by URL.

## Privacy Policy

See the [Char Privacy Policy](https://char.com/privacy) and [Terms of Service](https://char.com/terms).
