# Char MCP Plugin & Skill

<img src="plugins/char/assets/icon.png" width="96" height="96" alt="Char">

Official hosted MCP server plugin and agent skill for **[Char](https://char.com)** — the AI notepad for Mac that turns Pages, meetings, voice notes, and Awareness into persistent shared memory for your AI agents.

Connect **Claude Code, Codex, Cursor, OpenCode, Claude, and ChatGPT** to your Char workspace over Streamable HTTP with OAuth PKCE — no local server, API keys, or manual markdown sync required.

- **Hosted MCP URL:** `https://api.char.com/mcp` (Streamable HTTP, OAuth with PKCE)
- **Setup guide:** [char.com/skills/char/references/setup.md](https://char.com/skills/char/references/setup.md)
- **Handbook:** [docs.char.com/connect-agents](https://docs.char.com/connect-agents)
- **Website:** [char.com](https://char.com)

## Quick setup

In Char on Mac, open **Settings → Apps** and choose Claude Code, Cursor, ChatGPT (Codex), or OpenCode to configure automatically, or add the server directly:

### Claude Code

```sh
claude mcp add --transport http --scope user char https://api.char.com/mcp
```

Or via marketplace plugin:

```text
/plugin marketplace add fastrepl/char-plugin
/plugin install char@fastrepl-char
```

Run `/mcp` in Claude Code, pick `char`, and sign in with OAuth.

### Codex

```sh
codex mcp add char --url https://api.char.com/mcp
codex mcp login char
```

Or via marketplace plugin:

```sh
codex plugin marketplace add fastrepl/char-plugin
codex plugin add char@fastrepl-char
```

### Cursor, OpenCode, Claude & ChatGPT

Add to `~/.cursor/mcp.json` or any Streamable HTTP MCP client:

```json
{
  "mcpServers": {
    "char": {
      "type": "http",
      "url": "https://api.char.com/mcp"
    }
  }
}
```

- **OpenCode:** add `"char": { "type": "remote", "url": "https://api.char.com/mcp", "enabled": true }` to `~/.config/opencode/opencode.json` and run `opencode mcp auth char`.
- **Claude (web & desktop):** Settings → Connectors → Add custom connector → `https://api.char.com/mcp`.
- **ChatGPT:** Add a custom MCP connector with `https://api.char.com/mcp` and OAuth.

## Tools and scopes

Char's hosted MCP server exposes 20 default tools plus dynamic tool search (`tools_search`, `tools_read`, `tools_write`, `tools_delete`) covering Pages, daily pages, meetings and transcripts, todos, contacts, chats, Schedules, Skills, and History:

| Scope          | Access                                                                                           |
| -------------- | ------------------------------------------------------------------------------------------------ |
| `char:read`    | Search and read Pages, daily pages, meetings and transcripts, todos, contacts, chats, and History |
| `char:write`   | Create and edit Pages, add/complete/suggest todos, update contacts and projects, add to History  |
| `char:delete`  | Delete Pages, contacts, and todos, and merge contacts                                            |
| `char:charlie` | Manage and run Schedules and Skills                                                              |

See the full [setup guide](plugins/char/skills/char/references/setup.md), [MCP reference](plugins/char/skills/char/references/mcp.md), and [Char CLI reference](plugins/char/skills/char/references/cli.md).

## Version 0.4.1

Points every manifest, the MCP Registry entry and this guide at the hosted MCP's current address, `https://api.char.com/mcp`. Version 0.4.0 listed `https://api.char.com/v2/mcp`, which returns 404; if a client was set up with that address, change it to `https://api.char.com/mcp` and sign in again.
