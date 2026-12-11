# ChatGPT and Codex plugin directory submission

This is the package for listing Char in OpenAI's plugin directory, which ChatGPT and Codex share. It follows OpenAI's [plugin submission guide](https://developers.openai.com/plugins/deploy/submission), [remote MCP review requirements](https://developers.openai.com/plugins/deploy/app-review) and [plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines), as published on 2026-12-10. OpenAI now takes a plugin ZIP in the Agent Plugins format, with listing and review details in `plugin.json` under `extensions["com.openai"]`, uploaded at [platform.openai.com/plugins](https://platform.openai.com/plugins).

Nothing here has been submitted.

## Files

| File | What it is |
| --- | --- |
| [char-openai-0.4.1.zip](char-openai-0.4.1.zip) | The upload: `plugin.json`, `mcp.json`, `assets/icon.png` and the Char skill from `plugins/char/skills` |
| [plugin.json](plugin.json) | Package identity, listing metadata and the review test cases |
| [mcp.json](mcp.json) | The one remote server and its OAuth settings |
| [test-cases.md](test-cases.md) | The demo account's data and the review cases, rendered from `plugin.json` |

Rebuild the ZIP after any change here or to the skill in `plugins/char`, and check it before uploading:

```sh
python3 -I submissions/build.py
python3 -I submissions/build.py --check
```

## Listing

| Field | Value |
| --- | --- |
| Name (`displayName`) | Char |
| Subtitle (`shortDescription`, 30 max) | Use your Char pages and todos |
| Description (`longDescription`) | In `plugin.json`: what Char is, what ChatGPT can do with it, how sign-in scopes it to one account, that someone new to Char signs in to the Char app first, and what it can't do |
| Developer | Fastrepl, Inc. (the directory shows the verified developer identity) |
| Category | Productivity |
| Icon (`logo`, `composerIcon`) | `assets/icon.png`, 512 × 512 PNG, from `plugins/char/assets` |
| Starter prompts | "Find my Char pages about the launch.", "What did I decide in yesterday's meetings?", "Add a todo in Char to send the deck tomorrow." |
| Website | https://char.com |
| Support | https://char.com/support |
| Privacy policy | https://char.com/privacy |
| Terms of service | https://char.com/terms |
| Commerce | None |

## MCP server

| Field | Value |
| --- | --- |
| URL | `https://api.char.com/mcp` (Streamable HTTP) |
| Auth | OAuth, `client.mode: "dcr"` |
| Authorization URL | `https://char.com/auth/oauth/authorize` |
| Token URL | `https://auth.char.com/v1/oauth2/token` |
| Registration URL | `https://auth.char.com/v1/oauth2/register` |

The OAuth URLs come from `https://auth.char.com/.well-known/oauth-authorization-server`, which `https://api.char.com/.well-known/oauth-protected-resource/mcp` names. Char's authorization server also advertises Client ID Metadata Documents, so `client.mode: "cimd"` (with `registrationUrl` removed) is the alternative if dynamic registration fails from ChatGPT. The server entry carries `extensions["com.openai"]` as OpenAI's guide shows, although the Agent Plugins `mcp.json` schema doesn't list that key.

## Entered in the dashboard, not in the ZIP

- **Developer identity:** business verification for Fastrepl, Inc. in the OpenAI organization's settings.
- **Domain verification:** the portal shows a token to serve as plain text at `https://api.char.com/.well-known/openai-apps-challenge`. FAS-508 adds that route.
- **Reviewer credentials:** the demo account described in [test-cases.md](test-cases.md), with sign-in instructions. Never commit them.
- **Demo recording URL:** a video of the test cases, required for MCP review (`review.demo_recording_url`). Add it to `plugin.json` or enter it in the dashboard.
- **Countries:** `publication.countries` is left out, so nothing is restricted until someone picks the countries.
- **Tool annotation justifications:** the dashboard imports each tool's annotations from the server scan and asks why they match the tool's behavior. FAS-508 audits them.

## Before submitting

- `https://char.com/support` returns 404 today. FAS-509 adds the page.
- Char's privacy policy says external agents read "your shared Pages" through Char's MCP connection. The plugin reads and writes all of the signed-in account's pages, meetings, todos and History, and OpenAI rejects plugins that return data the policy doesn't disclose. FAS-509 owns the privacy coverage.
- The package declares `"license": "MIT"`, so the relicense and `/mcp` URL PRs should land first. Then rebuild and check the ZIP.
- Run all eight cases in ChatGPT against the demo account. The Char skill and the server's instructions read Home, recent pages and History at the start of a session, so a run may also show `todos_list`, `pages_list` and `history_read_day` before the tools a case names.
- The skill's "Do a piece of work" recipe creates a page for any multi-step task. The cases above are lookups and explicit writes, so they don't trigger it, but a reviewer's own prompts may.
