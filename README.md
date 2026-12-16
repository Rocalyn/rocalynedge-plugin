# rocalynedge-plugin

The Rocalyn Edge plugin for Claude and ChatGPT: the Rocalyn Edge MCP connector (`https://mcp.rocalynedge.com/mcp`) plus six skills.

- `plugin/` is the Claude plugin, which the Claude directory reads directly: `.claude-plugin/plugin.json` and `icon.png`, `.mcp.json`, `README.md`, and the shared `skills/`.
- `openai/` holds what only OpenAI's portal reads: `plugin.json`, `mcp.json` (with OpenAI's OAuth settings) and `assets/`. It sits outside `plugin/` because Claude's directory refuses another tool's MCP config with OAuth settings in the folder it scans.
- `tools/build_chatgpt_zip.py` builds OpenAI's ZIP into `dist/` from `openai/` plus `plugin/skills/`.

The skills are written for both: they say "this chat", never one product's name. Every setup step they give comes from the Rocalyn Edge help pages, read through the connector's `search_help` and `get_help_article` tools, so a product change reaches the skills without editing them.

## Release

1. Raise `version` in both `plugin/.claude-plugin/plugin.json` and `openai/plugin.json`.
2. Claude: push to the tracked branch; the directory scans the new commit.
3. ChatGPT: `python tools/build_chatgpt_zip.py`, then upload the ZIP as a new version in OpenAI's plugin portal and submit it for review.

Validate the Claude side with `claude plugin validate ./plugin`.
