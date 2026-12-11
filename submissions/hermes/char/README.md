# Char skill for Hermes

[Char](https://char.com) is an AI notepad. In the Char app on Mac you write pages, record meetings and keep todos, and they sync to every device you sign in on.

This package holds the Char skill (`char:char` in Hermes) and nothing else: no plugin code, no tools and no bundled MCP server. The skill teaches the agent what Home, pages, daily pages, entity pages, todos and History are, and which of Char's MCP tools to call for each job.

## Connect Char's MCP server

The skill works through Char's hosted MCP server, which you add to Hermes yourself:

```sh
hermes mcp add char --url https://api.char.com/mcp --auth oauth
```

You need a Char account, which the Char app makes: if you're new to Char, download it at [char.com/download](https://char.com/download) and sign in there once first. Hermes opens a browser for you to sign in to Char and approve access. The server uses Streamable HTTP and OAuth with PKCE. See [setup](skills/char/references/setup.md) for details and troubleshooting.

## Install the skill

```sh
hermes plugins install char
hermes plugins enable char
```

## What it does

With the server connected, the skill has the agent search and read your pages, read a meeting's notes and transcript, search History, create and edit pages, and add, complete and suggest todos. It writes what you ask for and the steps of its own plan on the page for that work, and it files work you didn't ask for only as suggestions you accept or dismiss in Char. See [the skill](skills/char/SKILL.md) for every rule.

## Disclosures

- The package itself runs nothing and makes no network calls.
- When you connect the server, the agent sends requests to Char's server at `api.char.com`, which reads and writes your Char data with the access you approved at sign-in. Hermes stores the OAuth token; the package never sees it.
- Char's [privacy policy](https://char.com/privacy) and [terms](https://char.com/terms) cover what the server does with your data.

## License

MIT. The skill mirrors `plugins/char/skills/char` in this repository.
