# rocalynedge-plugin

The Rocalyn Edge plugin for Claude and ChatGPT: the Rocalyn Edge MCP connector (`https://mcp.rocalynedge.com/mcp`) plus six skills.

- `plugin/` is the plugin. The Claude directory reads it directly (`.claude-plugin/plugin.json`, `.mcp.json`, `skills/`, `README.md`). OpenAI's portal takes a ZIP built from the same folder (`plugin.json`, `mcp.json`, `assets/`, `skills/`).
- `tools/build_chatgpt_zip.py` builds that ZIP into `dist/`.

The skills are written for both: they say "this chat", never one product's name. Every setup step they give comes from the Rocalyn Edge help pages, read through the connector's `search_help` and `get_help_article` tools, so a product change reaches the skills without editing them.

## Release

1. Raise `version` in both `plugin/.claude-plugin/plugin.json` and `plugin/plugin.json`.
2. Claude: push to the tracked branch; the directory scans the new commit.
3. ChatGPT: `python tools/build_chatgpt_zip.py`, then upload the ZIP as a new version in OpenAI's plugin portal and submit it for review.

Validate the Claude side with `claude plugin validate ./plugin`.
