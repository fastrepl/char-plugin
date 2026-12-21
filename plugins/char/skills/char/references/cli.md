# CLI

On a Mac with Char signed in, the `char` CLI reads and edits the same pages as the hosted MCP, and also reads History. The user installs it from **Settings → Apps → Char CLI**. Run `char --help` for the full command list.

```sh
char search 'launch' --limit 10
char memory day --date yesterday
char memory preferences
char pages export --page-id '<page-id>'
char pages export --daily today
```

`search` covers pages, chats and History and prints JSON. `memory day` recalls one day: its summaries, History and daily page; `--date` takes `today`, `yesterday` or `YYYY-MM-DD`. `memory preferences` prints the user's saved standing preferences.

`pages export` and `memory read` print Markdown with `char:block` IDs, starting with a page line naming the revision it was read at, such as `<!-- char:page id="<page-id>" revision="<revision>" -->`. The daily selector accepts `today` or `YYYY-MM-DD`. Pass exactly one selector.

For a requested edit, export the page and copy a returned block ID:

```sh
char pages edit --page-id '<page-id>' --replace-block '<block-id>' --markdown 'Updated text'
char pages edit --page-id '<page-id>' --insert-after-block '<block-id>' --markdown 'New paragraph'
char pages edit --daily today --insert-after-block '<block-id>' --markdown 'New paragraph'
char pages export --page-id '<page-id>'
```

To rewrite a page with `memory write`, edit the `pages export` or `memory read` output and pass all of it back, keeping the page line and the `char:block` markers. The CLI works out which blocks changed since that read and edits only those, so text others wrote meanwhile stays. Without the page line, Markdown with block markers is refused. If the page changed since the read so that a whole rewrite would undo it, or Char no longer has that read, the write is refused too: read the page again, then write. Plain Markdown with no page line and no markers replaces the whole page. Omit `--page-id` and pass `--title` to create a new page.

Use `--markdown-file <path>` for multiline content or `--markdown-file -` for stdin. Keep edits to the same page sequential. When Char is running, edits go through the app and also work offline. An edit printed as `"status": "sent"` is on its way: don't send it again.

`char mcp` serves the hosted server's everyday tools over MCP stdio, with the same names, arguments and instructions, on this Mac's copy of the user's Char and with no sign-in beyond the Mac's Char account: `pages_search`, `pages_read`, `pages_list`, `todos_list`, `meetings_list`, `meetings_get_transcript`, `history_search`, `history_read_day`, `pages_create`, `pages_edit`, `todos_add`, `pages_set_todo_status`, `pages_rename_todo`, `pages_set_todo_due`, `pages_move_todo`, `todos_delete` and `history_remember`, plus `get_status` for this Mac's Char data and sync state. Here `pages_edit` appends, replaces, inserts after and deletes blocks. Changes apply on the Mac at once and sync when Char runs. **Settings → Apps** in Char adds it to Claude Code, Cursor, Codex and OpenCode as a server named `char`; agents in the cloud use the hosted server at `https://api.char.com/mcp`. See [setup](setup.md#on-the-users-mac).

## Saving to and correcting what Char remembers

Facts Char remembers live on Char's server, and only an agent the user gave its own Char access can save or correct them from this Mac. The user connects each agent once and approves it by name in the browser; it then appears in **Settings → Apps**, where removing it withdraws the access at once:

```sh
char agent connect --name 'Claude Code'
```

That agent's `char mcp` entry then runs `char mcp --agent 'Claude Code'`, and its `history_remember` saves and corrects as that agent, exactly as the hosted server's does: name the old fact's id or exact words in `replaces`. From a shell, `char memory correct --agent 'Claude Code' --statement 'Ada prefers coffee.' --replaces 'Ada prefers tea.'` does the same. Without a connected agent, for a different account than the one signed in on this Mac, or after its access was removed, the call is refused and nothing is saved; never work around that by editing the user's own page. `char agent list` shows the connected agents and `char agent disconnect --name '<agent>'` forgets one on this Mac. Give each change its own `requestId` (the CLI makes one when it is left out); if Char did not answer, send the same change again with the same `requestId` (`--request-id` from a shell) to get its outcome without saving it twice. Other words under a used `requestId` are refused.
