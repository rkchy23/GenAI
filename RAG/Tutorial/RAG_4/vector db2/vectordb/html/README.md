# Sample RAG HTML Corpus

This folder contains lightweight, semantically-structured HTML pages to test RAG pipelines.

## Highlights

- Semantic HTML with `<article>`, `<section>`, anchors, and a small CSS.
- Machine-readable metadata (JSON-LD `TechArticle`) for each page.
- Stable section IDs and small `data-chunk="..."` spans to guide chunking.
- Topics: company overview, product guide, API quickstart, pricing FAQ, security, troubleshooting, release notes, glossary.
- Also includes `sitemap.xml` and `robots.txt`.

## Suggested Chunking

- Prefer 150–300 tokens per chunk.
- Use headings (`h2`) and `data-chunk` markers to split.
- Store `canonical` as source URL metadata.

## Example Retrieval Hints

- Questions about pricing → prioritize `04_pricing_faq.html`.
- “reset password policy” → Product Guide (querying) or Security (policies).
- “rate limits” → API Quickstart.

Last updated: 2025-10-24