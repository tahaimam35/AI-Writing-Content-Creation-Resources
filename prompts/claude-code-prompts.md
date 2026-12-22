# Claude Code Prompts

Workflows for building software with Claude Code: setup, debugging, review, and tests.

Replace anything in `[BRACKETS]` before sending.

## Set up a new project with Claude Code

`claude-project-setup` · tags: setup, project

```text
I want to build [PROJECT IDEA] with [STACK]. Before writing code: propose the folder structure, list the files you will create, and ask me about anything ambiguous. Then create the project step by step, running the app after each major step to verify it works.
```

## Debug with evidence, not guesses

`claude-debug-loop` · tags: debugging

```text
Here is a bug: [SYMPTOM]. Error output: [PASTE ERROR]. Do not guess. First reproduce it, then list the three most likely causes ranked by probability, test the top one, and show me the evidence before changing code. After the fix, explain the root cause in two lines.
```

## Review my code like a senior dev

`claude-code-review` · tags: review, quality

```text
Review the code in [FILE/FOLDER] like a senior developer. Report only real issues: bugs, security risks, and things that will break at scale. For each issue give the file and line, why it matters, and the smallest fix. Skip style nitpicks.
```

## Refactor without breaking anything

`claude-refactor-safe` · tags: refactor

```text
Refactor [FILE] to [GOAL]. Rules: behaviour must not change, run the existing tests before and after, make small commits of logic one at a time, and stop and tell me if a test fails instead of pushing through.
```

## Write tests for existing code

`claude-write-tests` · tags: tests

```text
Write tests for [FILE]. Cover the happy path, edge cases (empty, null, very large input), and error handling. Use the test framework already in this project. Run the tests and fix any that fail because of test bugs, but report real bugs in the source instead of hiding them.
```

## Explain an unfamiliar codebase

`claude-explain-codebase` · tags: learning, onboarding

```text
Explain this codebase to a new developer: what it does, how a request flows through it, where the important logic lives, and the five files I should read first, in order. Keep it under 400 words and use a simple diagram in text.
```
