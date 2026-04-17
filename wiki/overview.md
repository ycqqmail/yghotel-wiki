---
title: LLM Wiki Overview
type: overview
created: 2026-04-16
updated: 2026-04-16
tags: [overview, meta]
related: [[index]], [[log]]
---

# LLM Wiki Overview

This is a personal knowledge base built and maintained by LLMs (specifically Claudian, an AI assistant specialized in Obsidian vault management). The wiki follows the **LLM Wiki pattern** described in the original concept document.

## Purpose

To accumulate and synthesize knowledge over time, with the LLM handling the bookkeeping (summarizing, cross-referencing, updating pages) so you can focus on curating sources, asking questions, and thinking about what it all means.

## Architecture

Three layers:
1. **Raw sources** (`raw/`) - Your curated collection of source documents (immutable)
2. **The wiki** (`wiki/`) - LLM-generated markdown pages (this layer)
3. **The schema** (`CLAUDE.md`) - Instructions for the LLM on how to maintain the wiki

## Current Status

- **Initialized**: 2026-04-16
- **Sources**: 6（详见[[index]]）
- **Entities**: 5（详见[[index]]）
- **Concepts**: 0（根据wiki创建规则，概念需在≥2篇不同来源中出现时才创建）
- **Analyses**: 0

This wiki is just starting. To begin building knowledge:

1. Add a source document to `raw/articles/` or `raw/notes/`
2. Ask the LLM to ingest it: `ingest path/to/source.md`
3. Browse the updated wiki pages in Obsidian
4. Ask questions about the content

## Key Features

- **Persistent knowledge**: The wiki accumulates and compounds over time
- **Automatic cross-referencing**: LLM maintains links between related pages
- **Health checks**: Periodic linting to find contradictions, stale claims, orphans
- **Query answering**: Ask questions against the synthesized knowledge base
- **Answer filing**: Valuable answers can be filed back into the wiki as new pages

## Workflows

### Ingesting Sources
1. Add source to `raw/`
2. LLM reads, summarizes, extracts entities/concepts
3. Creates/updates relevant wiki pages
4. Updates index and log

### Asking Questions
1. Ask a question about the knowledge
2. LLM searches index, reads relevant pages
3. Answers with citations to wiki pages
4. Optionally files answer as new analysis page

### Maintenance
1. Run `lint` to check wiki health
2. Review orphan pages, stale claims
3. Update overview and index as needed

## Getting Started

1. **Add your first source**: Save an article, paper, or note to `raw/`
2. **Ingest it**: `ingest raw/articles/your-article.md`
3. **Explore**: Check the created pages in `wiki/`
4. **Ask questions**: "What are the main points of [[article-name]]?"
5. **Build gradually**: Add sources one at a time, staying involved

## Tools & Configuration

- **Obsidian**: Primary interface for browsing the wiki
- **Graph view**: Visualize connections between pages
- **Dataview**: Query pages by frontmatter (if enabled)
- **Web Clipper**: Browser extension to save web articles as markdown
- **Image handling**: Download images to `raw/assets/` for local reference

## Related Pages

- [[index]] - Catalog of all wiki pages
- [[log]] - Chronological activity log
- [[CLAUDE.md]] - Schema and instructions for the LLM

---
*This wiki is maintained by Claudian. Last updated: 2026-04-16*