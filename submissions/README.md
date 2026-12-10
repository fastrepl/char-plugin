# Agent directory submissions

Packages for listing Char in agent directories, built from `plugins/char` (which mirrors fastrepl/char's `shared/agent-plugins/char`). Nothing here has been submitted.

- [openai](openai): the ChatGPT and Codex plugin directory ZIP, listing metadata and review test cases.
- [hermes](hermes): the skills-only Hermes package and a draft `plugin-catalog/char.yaml`.

`python3 -I submissions/build.py` rebuilds both from `plugins/char`; `--check` fails if either is stale.
