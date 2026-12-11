# Hermes plugin catalog submission

This is the draft for listing the Char skill in the [Hermes plugin catalog](https://hermes-agent.nousresearch.com/docs/user-guide/features/plugin-catalog), following its [submission guidelines](https://hermes-agent.nousresearch.com/docs/developer-guide/plugins/catalog-submission) as published on 2026-12-10. Nothing here has been submitted.

| Path | What it is |
| --- | --- |
| [char/](char) | The skills-only package: a portable Agent Plugins v1 `plugin.json`, a README for the Hermes Marketplace page, and the Char skill copied from `plugins/char/skills` by `python3 -I submissions/build.py` |
| [char.yaml](char.yaml) | Draft of `plugin-catalog/char.yaml` for NousResearch/hermes-agent, with `subdir: submissions/hermes/char` |

The package has no plugin code, tools or bundled MCP server. Users add Char's hosted server themselves with `hermes mcp add char --url https://api.char.com/mcp --auth oauth`, as the package README says.

## Pin

`char.yaml` pins fastrepl/char-plugin `98d2b4db0cf902ce6b249970c0582dea50f0de08`, the `main` commit that rebuilt this directory from the setup guide mirrored from fastrepl/char#6444, which tells someone new to Char to sign in to the Char app first. Catalog rules pin an exact 40-character commit, and a SHA bump is a new reviewed PR to hermes-agent. To move the pin, run `python3 -I submissions/build.py --check` at the new `main` commit, then update `sha` and `version` together.

## Validate

Catalog CI runs the same check against the pinned tree:

```sh
hermes plugins validate submissions/hermes/char --install-deps
```

`char.yaml` passes hermes-agent's `scripts/validate_plugin_catalog.py` and its pinned-entry check (`scripts/ci/catalog_validate_pinned_entries.py`), which clones this repository at the pin and runs the same validation.

## Open points

- `requires_hermes` is left out. A skills-only package declares no server keys, which is when the catalog rules ask for a floor; a reviewer may still ask for the first release that loads portable packages.
- `plugins/char/mcp.json` uses `"type": "http"` and no `$schema`, so Hermes warns that it "has an invalid top-level shape" and skips the server when `plugins/char` is loaded directly. The Agent Plugins schema wants `"streamable-http"`. That doesn't affect this skills-only package.
