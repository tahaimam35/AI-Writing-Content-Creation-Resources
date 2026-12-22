# AI Creator Starter Kit

Free, open-source prompts, templates, and a small command-line tool for creators who make content with AI tools like Claude, ChatGPT, and Google Gemini.

Maintained by [Taha Imam](https://github.com/tahaimam35) ([@tahaimamai](https://www.instagram.com/tahaimamai/) — daily AI tools and prompt tutorials).

## What's inside

| Folder | What you get |
|---|---|
| `prompts/` | Copy-paste prompt packs for Gemini, Claude Code, and short-form content |
| `templates/` | A starter `CLAUDE.md`, a reel script template, and a weekly content calendar |
| `data/prompts.json` | Every prompt in machine-readable form |
| `tools/prompt_pack.py` | A zero-dependency Python CLI to list, search, and print prompts |
| `examples/` | Worked examples showing prompt → output |

## Quick start

No installs needed — just Python 3.9+.

```bash
git clone https://github.com/tahaimam35/AI-Writing-Content-Creation-Resources.git
cd AI-Writing-Content-Creation-Resources

# List every prompt
python3 tools/prompt_pack.py list

# Search by keyword
python3 tools/prompt_pack.py search reel

# Print one prompt, ready to copy-paste
python3 tools/prompt_pack.py show hook-writer

# Get a random prompt for today
python3 tools/prompt_pack.py random
```

## Prompt packs

- **[Gemini prompts](prompts/gemini-prompts.md)** — research, summarising, image ideas, and study help
- **[Claude Code prompts](prompts/claude-code-prompts.md)** — project setup, debugging, and refactoring workflows
- **[Content prompts](prompts/content-prompts.md)** — hooks, scripts, captions, and carousels for Reels/Shorts

## Templates

- **[CLAUDE.md starter](templates/CLAUDE.md)** — drop this into a project so Claude Code understands your stack and rules
- **[Reel script template](templates/reel-script-template.md)** — hook → demo → payoff structure for 30-second tutorials
- **[Weekly content calendar](templates/content-calendar.md)** — a simple 7-day planning table

## Contributing

New prompts, fixes, and translations are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
Every prompt added to a pack should also be added to `data/prompts.json` so the CLI can find it.

## License

[MIT](LICENSE) — use these prompts in your own content, products, and client work.
