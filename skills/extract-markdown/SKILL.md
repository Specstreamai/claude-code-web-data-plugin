---
name: extract-markdown
description: Turn any URL into clean Markdown with SpecStream read_pages. Use when the user shares links, asks to read, summarize or quote a page, or needs page text for code, docs or research.
---

# Extract Markdown from pages

Use the SpecStream `read_pages` tool to read web pages as clean Markdown, without menus, cookie banners or ads.

## How to call it

* Pass `urls` as a list. Several pages in one call are read in parallel.
* `format` is `markdown` by default. Use `text` for plain text or `html` when the markup matters.
* Add `query` to keep the parts of a long page that answer a question.
* Use `max_chars` to cap very long pages.
* Use `as_of` to read an archived copy of a page as it was on a date.

Each page read costs $0.80 per 1,000 pages.

## How to answer

1. Quote or summarize from the returned Markdown, never from memory.
2. Keep the page URL next to each fact you use.
3. If a page fails to read twice, search for its title with `search_web` and read another copy.

## Example

```json
{"urls": ["https://docs.anthropic.com/en/docs/claude-code/plugins"], "format": "markdown"}
```
