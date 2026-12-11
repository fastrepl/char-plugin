# Set up Char for an agent

Char's MCP server is hosted, so nothing runs on the user's computer. Add the server, have the user sign in to Char, check the connection, then install the Char skill.

The user needs a Char account, and the Char app is what makes one. A user who is new to Char downloads it from `https://char.com/download` and signs in there once before connecting.

## 1. Add the MCP server

- **URL:** `https://api.char.com/mcp`
- **Transport:** Streamable HTTP
- **Sign-in:** OAuth with PKCE. An unauthenticated request gets HTTP 401 with a `WWW-Authenticate` header naming `https://api.char.com/.well-known/oauth-protected-resource/mcp`. That document names the authorization server, `https://auth.char.com`, which supports dynamic client registration. Clients with MCP OAuth support handle this themselves: the user signs in to Char in a browser and approves access. Where the client asks for a name for the connection, name it `Char`.

That URL is the only address. An older address with `/v2` or `/api` in its path belongs to a retired server and answers 404. If the user's client already has one, remove that server and add Char again with the URL above.

| Client                        | Add the server                                                                                                                        | Sign in                                                   |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| Claude Code                   | `claude mcp add --transport http --scope user char https://api.char.com/mcp`                                                          | Run `/mcp` in Claude Code, pick `char`, then authenticate |
| Codex                         | `codex mcp add char --url https://api.char.com/mcp`                                                                                   | `codex mcp login char`                                    |
| Cursor                        | Add `"char": { "type": "http", "url": "https://api.char.com/mcp" }` to `mcpServers` in `~/.cursor/mcp.json`                           | Sign in from the `char` entry in Cursor's MCP settings    |
| OpenCode                      | Add `"char": { "type": "remote", "url": "https://api.char.com/mcp", "enabled": true }` to `mcp` in `~/.config/opencode/opencode.json` | `opencode mcp auth char`                                  |
| Claude (web and desktop apps) | Settings → Connectors → Add custom connector, named `Char`, with the URL above                                                        | Connect, then sign in to Char                             |
| ChatGPT                       | Plugins → + → Add custom MCP server, named `Char`, with the URL above and OAuth; the user's plan and workspace decide whether it can  | Connect, then sign in to Char                             |
| Grok Bot                      | Connect apps → Add a custom connector, named `Char`, type Remote HTTPS, with the URL above as its server URL                          | Authenticate, then sign in to Char                        |

Any other client that speaks Streamable HTTP with MCP OAuth:

```json
{
  "mcpServers": {
    "char": { "type": "http", "url": "https://api.char.com/mcp" }
  }
}
```

## 2. Choose access

| Scope          | Allows                                                                                                    |
| -------------- | --------------------------------------------------------------------------------------------------------- |
| `char:read`    | Required. Read pages, meetings and transcripts, todos, contacts, chats, Schedules, Skills and History     |
| `char:write`   | Create and edit pages, todos, contacts and projects, suggest work, and add to History                     |
| `char:delete`  | Delete pages, contacts and todos, and merge contacts                                                      |
| `char:charlie` | Change what Charlie does on its own (Skills, Schedules), and run Schedules, which uses the user's credits |

Clients ask for `char:read` and `char:write` when they first connect, so the user approves reading and editing in one sign-in. When a call needs more, it gets HTTP 403 with `error="insufficient_scope"` and a `scope` naming what the client holds plus what is missing. A client that supports step-up then asks the user to approve it; with any other client, remove the connection and add it again.

## 3. Check the connection

Call `pages_list {}`. A working connection lists the user's most recently edited pages.

Check the tool list too: the tools your client loaded from Char, which is the server's `tools/list`. Char lists its everyday tools by default, among them `tools_search`, `tools_read`, `tools_write` and `tools_delete`, which find and run the rest. The skill's recipes use `pages_search`, `pages_read`, `pages_create`, `pages_edit`, `todos_list`, `todos_add`, `pages_set_todo_status`, `todos_suggest`, `meetings_list`, `meetings_get`, `meetings_get_transcript`, `contacts_search`, `contacts_get`, `history_read_day` and `tools_read`. If one is missing, the server you reached doesn't offer it: tell the user which tool is missing instead of calling it.

If a call fails:

- **404 on connect**: the client has an old address. Set it to exactly `https://api.char.com/mcp`.
- **401 "Sign in to Char."**: the sign-in expired or never finished. Sign in again from the client, with the account the user signs in to the Char app with.
- **"Not allowed: this sign-in has no Char account yet."** on every call: the user signed in with an account that hasn't used the Char app. A user who is new to Char downloads it from `https://char.com/download`, signs in there once, then tries again. A user who already uses Char reconnects and signs in with the account they use in the Char app.
- **403 `insufficient_scope`**: approve, or reconnect with, the scope the error names.
- **"Char is temporarily unavailable."**: retry later.

## 4. Install the skill

The Char skill teaches an agent what pages, Home, daily pages, todos and History are, and which tool calls do what. Its files are public:

- `https://char.com/skills/char/SKILL.md`
- `https://char.com/skills/char/references/setup.md`
- `https://char.com/skills/char/references/mcp.md`
- `https://char.com/skills/char/references/cli.md`

Save them as a folder named `char`, with the references in a `references` subfolder, in the agent's skill directory:

| Client           | Skill directory                                                   |
| ---------------- | ----------------------------------------------------------------- |
| Claude Code      | `~/.claude/skills/char/` (or `.claude/skills/char/` in a project) |
| Codex            | `~/.codex/skills/char/`                                           |
| Cursor           | `~/.cursor/skills/char/`                                          |
| OpenCode         | `~/.config/opencode/skills/char/`                                 |
| Claude apps      | Zip the `char` folder and upload it as a custom skill             |
| No skill support | Add `SKILL.md` to the agent's instructions                        |

For example, for Claude Code:

```sh
mkdir -p ~/.claude/skills/char/references
curl -fsSL -o ~/.claude/skills/char/SKILL.md https://char.com/skills/char/SKILL.md
for file in setup mcp cli; do
  curl -fsSL -o ~/.claude/skills/char/references/$file.md https://char.com/skills/char/references/$file.md
done
```

Char shows the same files under **Settings → Skills → Use Char in other agents**.

## On the user's Mac

With Char signed in on a Mac, the `char` CLI reads and edits the same pages and can read History. The user installs it from **Settings → Apps → Char CLI**. See the [CLI reference](cli.md).

**Settings → Apps** in Char also connects Claude Code, Cursor, Codex (listed as ChatGPT) and OpenCode on that Mac: it adds a local server named `char` that runs `char mcp`, the CLI's MCP over stdio, with no sign-in. It serves the hosted server's everyday tools under the same names and with the same instructions, on that Mac's copy of the user's pages; the [CLI reference](cli.md) lists them. A client keeps one server per name, so use either it or the hosted server as `char`.

Never ask the user to paste session cookies, OAuth tokens or passwords into a chat.
