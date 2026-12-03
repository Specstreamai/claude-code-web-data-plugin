---
name: eu-dora-vendor-audit
description: Build EU DORA Register of Information rows for an ICT vendor's subprocessors, with GLEIF LEIs. Use for DORA (Regulation (EU) 2024/2956) templates B_05.01 and B_05.02, third party risk reviews, vendor due diligence and fourth party mapping.
---

# EU DORA vendor audit

Use the SpecStream `get_dora_subprocessors` tool to turn a vendor's published subprocessor list into DORA Register of Information rows.

## How to call it

* Pass the vendor's `domain`, for example `stripe.com`.
* A found vendor costs $0.05 a lookup. A vendor with no tracked list returns not found and costs nothing.

## What comes back

Rows for templates `B_05.01` and `B_05.02`: each subprocessor's legal name, LEI from GLEIF (Level 1) and ultimate parent LEI (Level 2), country, service and processing countries, plus the source list URL and the date it was checked.

## How to answer

1. Show the rows as a table the user can paste into their register.
2. Name the source list and its check date under the table.
3. Flag subprocessors with no LEI and processing outside the EU, as reviewers ask about both.
4. For a portfolio, run one lookup per vendor domain and merge the rows.

For a CSV in the official template shape, the REST API answers `GET https://api.specstream.ai/v1/data/dora/subprocessors?domain=stripe.com&format=roi_csv` with an API key.
