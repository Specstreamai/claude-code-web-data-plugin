---
name: live-web-search
description: Search the live web with SpecStream and answer with fresh sources. Use when the user asks about anything current (news, prices, releases, docs, people, companies) or when your training data may be out of date.
---

# Live web search

Use the SpecStream `search_web` tool for any question whose answer can change over time.

## How to call it

* Send the question as `q`, in the user's words or a tighter search phrase.
* Use `speed: "fast"` for quick lookups. It returns ranked results with snippets in about a second at $1 per 1,000 searches.
* Use the default speed when you need a written answer with rows and read passages. It costs $5 per 1,000 searches.
* Narrow results with operators inside `q`: `site:docs.python.org`, `-site:pinterest.com`, `filetype:pdf`, `after:2026-01`.
* Ask for more results with `num` (up to 10 at the base price) and continue with `page`.

## How to answer

1. Read the titles, snippets and `read_at` times of the sources.
2. When a snippet is not enough, pass the best URLs to `read_pages` (see the `extract-markdown` skill).
3. Answer with the facts and cite each one with its source URL.
4. Say plainly when the sources disagree, and give the newer source more weight.

## Example

```json
{"q": "PostgreSQL 18 release date", "speed": "fast", "num": 5}
```
