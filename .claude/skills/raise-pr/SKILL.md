---
name: raise-pr
description: Use whenever opening, titling or describing a pull request in any repo or project, including renaming or rewriting an existing PR.
---

# Raise a PR

## Title

Format: `<type>: <title>`, all in lower case, with no full stop at the end.

| Type | Use for |
|---|---|
| `feat` | new or changed behaviour that a user would notice |
| `fix` | a bug fix |
| `tech` | refactors, and other internal work such as dependencies, config, CI and tests |
| `doc` | documentation only |

- Pick the type from the main purpose of the change. If two types fit equally well, the PR probably needs splitting.
- Say what changes, in plain words. Lower case applies to names and acronyms too: `api`, `uuidv7`.

Examples:

- `feat: add login page`
- `fix: stop duplicate tags on import`
- `tech: switch ids to uuidv7`
- `doc: add turso setup steps`

## Description

Bullet points of what was done, and nothing else: no headings, no introduction, no closing summary.

- One change per bullet, starting with a verb: "add", "remove", "rename".
- Add the reason in the same bullet when it isn't obvious.
- Keep it to about 2 to 6 bullets.
- Use one bullet for what was tested, and name any check that failed or wasn't run.
- Use one bullet for anything the reviewer must do or know, such as a new environment variable, a migration or a breaking change.

Example:

```
- generate ids with uuid v7 instead of v4, so they sort by creation time
- add the uuid package to @sq/core
- remove the finished to-do from CLAUDE.md
- tested: typecheck, lint and 500 inserts into an in-memory database
```

## Before opening

1. Branch from the latest default branch.
2. Keep the PR to one purpose. Tell the user about unrelated problems instead of fixing them in the same PR.
3. Run the checks the repo defines (see its CLAUDE.md, README or package scripts).
4. Read the full diff and remove anything that doesn't belong.

## After opening

1. Wait for the automatic checks and preview build. Fix failures caused by the change.
2. Give the user the PR link and say whether the checks passed.
3. Never merge unless the user asks.

## When rules conflict

If the repo has a PR template or its own written title rules, follow those and mention the difference to the user.
