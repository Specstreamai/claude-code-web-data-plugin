---
name: backlinks-and-authority
description: Check domain authority, backlinks and anchor texts from SpecStream's own link graph of 223.9M scored domains. Use for SEO audits, link building, competitor research, vetting a site before outreach or judging a source's weight.
---

# Backlinks and domain authority

SpecStream scores 223.9 million domains from its own web index. No live crawl is needed, and an index that does not answer charges nothing.

## Tools

| Tool | What it returns | Price |
|---|---|---|
| `check_domain_authority` | Authority 0 to 100, global rank, referring domains, outbound hosts | $0.50 per 1,000 calls of 1 to 10 domains, $2 per 1,000 calls of 11 to 100 |
| `get_backlinks` | Referring domains or linking pages, inbound or outbound | $4 per 1,000 calls |
| `get_anchor_texts` | Anchor texts and most linked pages | $3 per 1,000 calls |

## How to call them

* `check_domain_authority` takes `domains` as a list. Send 10 or fewer per call to stay at the lowest price.
* `get_backlinks` takes `target`, `mode` (`domains` or `pages`), `direction` (`inbound` or `outbound`), `limit` up to 100 and `offset` up to 10,000.
* `get_anchor_texts` takes `target` and `limit`.

## How to answer

1. Lead with the authority score and global rank.
2. Compare against the competitors the user named, in one table.
3. For link building, list the strongest referring domains that link to competitors and not to the user's site.

## Live badge

Any site can embed a free live authority badge, no key needed:

```markdown
![SpecStream DA](https://api.specstream.ai/v1/badge/authority?domain=example.com)
```
