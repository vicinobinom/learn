# learn

My learning environment, focused on mathematics and physics. The rules the AI
follows are in `CLAUDE.md`.

## Structure

| Folder | Purpose |
| --- | --- |
| `notes/` | Summaries and explanations of what I studied, one file per topic |
| `exercises/` | Short practice, one subfolder per topic |
| `projects/` | Larger pieces of work that combine several topics |
| `references/` | Book lists and other sources |
| `.claude/skills/` | Claude Code skills used in this repository |
| `vendor/` | Third-party code, see `vendor/README.md` |
| `scripts/` | Setup scripts |

## How to use

1. Open a Claude Code session in this repository.
2. Say what you want to learn and what you already know about it.
3. Ask your question. Proof steps are shown only if you request them.

## Installing a skill

Each skill lives in its own folder, with a `SKILL.md` file:

```
.claude/skills/skill-name/SKILL.md
```

## Understand-Anything

Before using the `/understand` skills in a new cloud session, run:

```
scripts/setup-understand-anything.sh
```

## Naming

File and folder names use kebab-case: `http-basics.md`, `todo-list-app/`.
Names that tools require stay as they are (`README.md`, `CLAUDE.md`, `SKILL.md`).
