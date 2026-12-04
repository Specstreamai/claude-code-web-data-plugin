# SpecStream Web Data Plugin for Claude Code

[![SpecStream DA: github.com](https://api.specstream.ai/v1/badge/authority?domain=github.com)](https://specstream.ai/backlinks-api)
[![License: MIT](https://img.shields.io/badge/License-MIT-black.svg)](LICENSE)
[![MCP Registry](https://img.shields.io/badge/MCP%20Registry-ai.specstream%2Fspecstream%201.4.0-black.svg)](https://specstream.ai/docs/mcp)

Live web search, clean Markdown from any URL, backlinks, domain authority and EU DORA vendor data, inside Claude Code, Cursor, Codex and Cline. One install gives your agent the SpecStream MCP server and five ready skills that tell it when and how to use each tool.

## Install in Claude Code

```text
/plugin marketplace add Specstreamai/claude-code-web-data-plugin
/plugin install specstream-web-data@specstream
```

Then set your key where Claude Code starts:

```bash
export SPECSTREAM_API_KEY=your_key
```

New accounts get $2 of credit with no card, which is 2,000 fast searches or 2,500 pages read. Create a key under Agents & API at https://specstream.ai/workspace.

## What you get

| Skill | Tool it drives | Price |
|---|---|---|
| `live-web-search` | `search_web` | $1 per 1,000 fast searches, $5 per 1,000 full searches |
| `extract-markdown` | `read_pages` | $0.80 per 1,000 pages |
| `backlinks-and-authority` | `check_domain_authority`, `get_backlinks`, `get_anchor_texts` | $0.50 per 1,000 authority calls of 1 to 10 domains, $4 per 1,000 backlink calls, $3 per 1,000 anchor calls |
| `eu-dora-vendor-audit` | `get_dora_subprocessors` | $0.05 a lookup, free when the vendor is not tracked |
| `domain-intelligence` | `get_site_intelligence` | $10 per 1,000 calls |

The link graph scores 223.9 million domains from SpecStream's own web index, and a call the index does not answer is free.

## The MCP server

The plugin connects to the hosted server at `https://api.specstream.ai/mcp` (Streamable HTTP) with the `search,extract,links,dora` presets, so your agent sees nine focused tools instead of the full catalog. The server is listed in the official MCP Registry as `ai.specstream/specstream` (version 1.4.0).

| Preset | Tools |
|---|---|
| `search` | `search_web`, `read_pages`, `list_web_searches`, `get_web_search` |
| `extract` | `read_pages` |
| `links` | `check_domain_authority`, `get_backlinks`, `get_anchor_texts`, `get_site_intelligence` |
| `dora` | `get_dora_subprocessors` |

The server also has `research`, `browser` and `lists` presets. Change `?tools=` in `.mcp.json` to add them.

### Local stdio fallback

For a client that runs only local servers, replace `.mcp.json` with [`configs/stdio/.mcp.json`](configs/stdio/.mcp.json). It starts the bridge from PyPI with uv:

```bash
uvx --from "specstream-mcp-stdio>=1.2.11" specstream-mcp-stdio
```

`SPECSTREAM_MCP_TOOLS=search,extract,links,dora` picks the same presets as the hosted address.

## Other clients

| Client | Config | Where it goes |
|---|---|---|
| Cursor | [`configs/cursor/mcp.json`](configs/cursor/mcp.json) | `~/.cursor/mcp.json` or `.cursor/mcp.json` |
| Codex | [`configs/codex/config.toml`](configs/codex/config.toml) | `~/.codex/config.toml` |
| Cline | [`configs/cline/cline_mcp_settings.json`](configs/cline/cline_mcp_settings.json) | Cline MCP settings |

The skills follow the open Agent Skills format (a folder with a `SKILL.md`), so the same folders work outside Claude Code:

```bash
git clone https://github.com/Specstreamai/claude-code-web-data-plugin
cp -r claude-code-web-data-plugin/skills/* ~/.codex/skills/     # Codex
cp -r claude-code-web-data-plugin/skills/* .cursor/skills/      # Cursor
cp -r claude-code-web-data-plugin/skills/* ~/.claude/skills/    # Claude Code without the plugin
```

## Validate

Zero dependencies, Python 3.8 or newer:

```bash
python3 test_plugin.py
```

The suite checks both manifests, every MCP config and preset, each skill's frontmatter and tools, the prices against the SpecStream price list, and that no key is in the repo.

## SDKs and more

* Python: `pip install specstream-client` (1.6.0)
* TypeScript: `npm install @specstream/sdk` (1.4.0)
* Docs: https://specstream.ai/docs/mcp
* MCP starter configs for more clients: https://github.com/Specstreamai/mcp-web-data-starter

## Related data and plans

* Side by side: [SerpApi alternative](https://specstream.ai/alternatives/serpapi), [Exa alternative](https://specstream.ai/alternatives/exa), [Tavily alternative](https://specstream.ai/alternatives/tavily), [Firecrawl alternative](https://specstream.ai/alternatives/firecrawl)
* Open samples with DOIs: [SpecStream tools](https://zenodo.org/records/23904369) and [Open Web Authority 100K](https://zenodo.org/records/24798026)
* API reference, quickstarts and the MCP server: [specstream.ai/docs](https://specstream.ai/docs)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT, see [LICENSE](LICENSE).
