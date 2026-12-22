# Contributing

Thanks for helping improve the AI Creator Starter Kit.

## Adding a prompt

1. Add the prompt to the right pack in `prompts/` with a short heading and a one-line note on when to use it.
2. Add the same prompt to `data/prompts.json` with a unique kebab-case `id`, a `title`, a `category`, `tags`, and the full `prompt` text.
3. Run the tests: `python3 -m unittest discover -s tests`
4. Open a pull request describing the prompt and an example of what it produces.

## Guidelines

- Prompts must be your own writing, or clearly licensed for reuse.
- No prompts designed to deceive, spam, or bypass a platform's rules.
- Keep placeholders in `[BRACKETS]` so users know what to fill in.
- Test your prompt at least once before submitting, and say which tool you tested it in.

## Reporting issues

Use the issue templates: one for requesting a new prompt, one for reporting a prompt that no longer works.
