# MCP tools

Char's MCP server is hosted, so the agent launches nothing.

Endpoint: `https://api.char.com/mcp`. Transport: Streamable HTTP. Authentication: Char OAuth; see [setup](setup.md). There is no `/v2/mcp`. The agent asks the user to sign in the first time it connects. **Settings → Apps** in Char sets up the local `char mcp` server instead; see [setup](setup.md#on-the-users-mac).

Each tool's description, `inputSchema` and `outputSchema` come from the server's `tools/list` and are the source of truth; this page is a map. Answers carry `structuredContent`, and times are ISO 8601.

## Access

| Scope          | Allows                                                                                                    |
| -------------- | --------------------------------------------------------------------------------------------------------- |
| `char:read`    | Required. Every read: Pages, meetings and transcripts, todos, contacts, chats, Schedules, Skills, History |
| `char:write`   | Create and edit pages, todos, contacts and projects, suggest work, add to History                         |
| `char:delete`  | Delete pages, contacts and todos, and merge contacts                                                      |
| `char:charlie` | Change what Charlie does on its own (Skills, Schedules), and run Schedules, which uses the user's credits |

A client asks for `char:read` and `char:write` when it first connects. A call that needs a scope the token lacks gets HTTP 403 with an `insufficient_scope` challenge naming the scopes the token holds, `char:read`, `char:write` and the scope it needs. A client that supports step-up asks the user to approve it.

Skills are pages too. A write that names a Skill's page, through any tool, needs `char:charlie`.

## Listed by default

| Tool                       | Scope         | What it does                                                                                                                |
| -------------------------- | ------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `pages_search`             | `char:read`   | Pages with any of the words in their title or text, best match first, with a snippet                                        |
| `pages_list`               | `char:read`   | Pages, most recently edited first, with when each changed                                                                   |
| `pages_read`               | `char:read`   | A page's Markdown with a block ID marker before each top-level block, its todos and `revision`; `nextOffset` for long pages |
| `pages_create`             | `char:write`  | A new page from a title and Markdown                                                                                        |
| `pages_edit`               | `char:write`  | Append, replace, insert after, delete, move or collapse top-level blocks, 1–64 per call                                     |
| `pages_attach_spreadsheet` | `char:write`  | Writes an .xlsx with live formulas, or a one-sheet .csv, from your rows and attaches it at the end of a page                |
| `todos_list`               | `char:read`   | A page's todos with their task IDs, and the page's `revision`                                                               |
| `todos_add`                | `char:write`  | An open todo at the end of a page                                                                                           |
| `pages_set_todo_status`    | `char:write`  | Marks a todo done or open again                                                                                             |
| `todos_suggest`            | `char:write`  | Suggests a todo on a page, which the user accepts or dismisses in Char                                                      |
| `meetings_list`            | `char:read`   | Meetings by title words or date, latest first                                                                               |
| `meetings_get`             | `char:read`   | What was written in a meeting, its summary, participants and calendar event                                                 |
| `meetings_get_transcript`  | `char:read`   | A meeting's transcript, one `[m:ss] Speaker: text` line per segment                                                         |
| `contacts_search`          | `char:read`   | People, organizations, projects or meetings by name                                                                         |
| `contacts_get`             | `char:read`   | One person or organization contact                                                                                          |
| `history_read_day`         | `char:read`   | History day by day, at most 14 days, with each day's summaries and entries at the user's local times                        |
| `history_search`           | `char:read`   | History, contacts, projects, meetings and preferences by keyword: what the user decided, said or prefers                    |
| `history_remember`         | `char:write`  | Saves what the user told you that lasts, in History and as a current fact on their own page or a contact's page             |
| `tools_search`             | `char:read`   | Finds the other tools by words; each result has its kind, scope and `inputSchema`                                           |
| `tools_read`               | `char:read`   | Runs a read tool found with `tools_search`                                                                                  |
| `tools_write`              | `char:write`  | Runs a write tool found with `tools_search`                                                                                 |
| `tools_delete`             | `char:delete` | Runs a delete tool found with `tools_search`                                                                                |

`tools_read`, `tools_write` and `tools_delete` take `{"name": "<tool>", "arguments": {...}}`. A read tool runs through any of them; a write tool runs only through `tools_write` and a delete tool only through `tools_delete`, so a client's approval prompt never understates what the call does. A client with its own tool search can list every tool at once from `https://api.char.com/mcp?tools=all`.

## Found with tools_search

- **Pages**: `pages_check_revision`, `pages_links`, `pages_list_versions`, `pages_read_version`, `pages_ensure_daily`, `pages_rename_note`, `pages_set_appearance`, `pages_move_blocks`, `pages_delete`.
- **Todos**: `pages_complete_todo_with_result`, `pages_rename_todo`, `pages_set_todo_due`, `pages_move_todo`, `pages_move_todo_to_page`, `todos_delete`.
- **Meetings**: `meetings_file_follow_ups`.
- **Contacts and entity pages**: `entities_read`, `contacts_create`, `contacts_update`, `entities_set_property`, `entities_add_identifier`, `entities_remove_identifier`, `contacts_merge`, `contacts_delete`.
- **History**: `history_read_atom`, `memory_inspect_source`.
- **Schedules**: `schedules_list`, `schedules_get`, `schedules_history`, `reminders_list_upcoming`, `schedules_create`, `schedules_update`, `schedules_pause`, `schedules_resume`, `schedules_run_now`, `schedules_cancel`.
- **Skills**: `skills_list`, `skills_read`, `skills_save`, `skills_set_enabled`.

## Pages

The read tools cover every live page in the signed-in account: Home, daily pages, the user's pages, and entity pages for people, organizations, projects and meetings. Reading attachments and recordings isn't exposed; `pages_attach_spreadsheet` attaches a spreadsheet you build. Every tool that takes a page ID also takes a page link (`https://char.com/p/<pageId>`). Home is `pageId` `home`, the user's own page is `me`, and a daily page is `daily-YYYY-MM-DD` in the user's time zone.

`pages_search` finds pages with any of the words, or the start of a word, in titles and text, best matches first, and returns up to 25 pages. `history_search` searches History, contacts, projects, meetings and chats the same way. Neither finds anything by meaning, so search a name or a distinctive word, then the other words the user may have used. A meeting's transcript isn't in its page; read it with `meetings_get_transcript`, which returns 300 segments by default and at most 1,000; pass `nextOffset` as `offset` to continue.

## Todos

`todos_list` returns one page's todos with their task IDs and the page's `revision`. `todos_add` takes a `pageId`, one line of `titleMarkdown`, an optional `parentTaskId` and an optional `due` of `YYYY-MM-DD`, `today` or `tomorrow`; it adds todos the user asked for, and the steps of your own plan on the page for that work. Use the todo tools for todos rather than writing checkboxes with `pages_edit`.

`todos_suggest` takes the same and adds the todo as a suggestion the user accepts or dismisses in Char. It is the only way to suggest a todo: use it for work the user didn't ask for, and suggest only what is both urgent and important. `meetings_file_follow_ups` files a finished meeting's follow-ups on Home: the user's own as todos, the ones you inferred as suggestions.

## Contacts

`contacts_create` adds a person or organization contact. `contacts_update` and `contacts_delete` name the contact's `expectedRevision` from `contacts_get` and are refused if it changed since. An email, domain, phone or handle that another entity page already has is refused rather than merging the two: when they are the same person or organization, merge them with `contacts_merge`, which needs `char:delete`. Deleting a contact stops Char matching its email and name to it; what History remembers stays.

## Writing

`pages_read` returns the block IDs and the page `revision` that `pages_edit` needs. `pages_edit` takes 1–64 `operations` applied in one step:

- `append` with `markdown` and a `placement` of `start` or `end`.
- `replace` or `insert-after` with a `blockId` and `markdown`.
- `delete` with a `blockId`.
- `move` with a `blockId` and the `afterBlockId` it goes after (`null` for the top), and `set-collapsed` with a `blockId` and `collapsed`.

Every change to an existing page names the page's revision as `expectedSeq`, a number, and is refused if the page changed since, from any device: read it again and retry. A completed write carries the page's new `seq` for the next change, so a retry of a change that already landed is refused rather than made twice. `pages_create` names no revision: before retrying it, check with `pages_search` that the page isn't there. Writes sync to every device and are recorded in page version history as the app's.

`pages_delete` requests deletion of an ordinary or daily page, including when called through `tools_delete`. `awaiting_approval` means the page has **not** been deleted. Tell the user to review the request on Home in Char within 24 hours. Don't retry or report success. Char checks the app's access and the page revision again on approval. Home, contact and meeting pages and pages with pinned blocks can't be deleted this way.

`pages_attach_spreadsheet` takes a `pageId`, its `expectedSeq`, a `fileName` ending in `.xlsx` (or `.csv` for one sheet of plain values) and 1–16 `sheets`, each a `name` and up to 5,000 `rows`. A cell is a number, text, `true`, `false` or `null`; text starting with `=` is a live formula, and `{"value": …, "format": "$#,##0", "bold": true}` adds an Excel number format or bold. A spreadsheet holds at most 10,000 cells, and a call carries at most 64 KiB. Char writes the file with each formula's value, keeps it with the page's files and adds it at the end of the page; the user previews it in Char and opens it in Excel or Numbers. The result's `formulaWarning` names any formula Char couldn't compute, which apps that don't recalculate, such as Quick Look, show blank.

A Schedule an agent creates is a proposal the user turns on in Char.

## Errors

A refused call returns `isError` with what to do next in its text, for example to read the page again or to find an ID with a list or search tool. "Char is temporarily unavailable." means a server-side failure: retry later.
