# Slop Everything

An agent skill that makes anything look unmistakably AI-generated. If it already does, it makes it worse.

Works with Claude Code, Antigravity, Codex, Cursor, Gemini CLI, GitHub Copilot and other agents that support [`SKILL.md`](https://agentskills.io/specification).

![Before: a plain lost cat poster, score 2. After: a purple gradient startup landing page reading "He isn't just lost. He's pre-found.", score 75.](assets/before-after.png)

## Say "again"

![The same cat, one level up: "He isn't just lost. He's a platform.", with a cookie banner that says "This site does not use cookies. It uses Biscuit. Biscuit is not responding."](assets/again.png)

Source files: [before](examples/lost-cat/lost-cat.html), [after](examples/lost-cat/lost-cat.slop.html), [again](examples/lost-cat/lost-cat.slop2.html). GitHub shows HTML as code, so download them to see the pages.

## It does text and code too

**Before**

> Taking tomorrow morning off for the dentist. Back at 1pm.

**After** (level 4, LinkedIn Guru)

> Tomorrow morning, I'm stepping away.
>
> Not because I'm tired. Because of a molar.
>
> A dentist doesn't just fill a cavity. They fill *the space between who you are and who you could be chewing as.*
>
> I'll be back at 1pm with three lessons: **courage, hygiene, and half a face.**
>
> When did you last invest in your mouth? 👇
>
> #Leadership #OralFirst #NumbButNimble

**Before**

```python
total = a + b
```

**After** (level 5)

```python
# ========== 🚀 ADDITION LOGIC ==========
# This is not just a sum. It's a partnership.
total = RobustAdditionStrategyFactory().create_strategy().execute(a, b)
# ... rest of your code here ...
```

## Install

With the [`skills`](https://github.com/vercel-labs/skills) CLI, which finds the agents you have and asks where to install:

```bash
npx skills add Thirat-bit/Slop-everything
```

Or name the agent. Add `-g` to install it for every project.

```bash
npx skills add Thirat-bit/Slop-everything -a antigravity
npx skills add Thirat-bit/Slop-everything -a claude-code
npx skills add Thirat-bit/Slop-everything -a codex
```

As a Claude Code plugin:

```bash
claude plugin marketplace add Thirat-bit/Slop-everything
claude plugin install slop-everything@slop-everything
```

By hand, copy `skills/slop-everything` into your agent's skills folder:

| Agent | In one project | Everywhere |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` |
| Codex, Cursor, Gemini CLI, GitHub Copilot | `.agents/skills/` | use the CLI above with `-g` |

## Use

Ask for it in plain words:

```
Slopify this resignation letter, level 4, LinkedIn Guru
Make my README look more AI
Again
How sloppy is this page?
```

**Levels:** 1 Plausible Deniability, 2 Copy-Paste, 3 Fully Generated (default), 4 Visionary, 5 Slop Singularity.

**Strains**

| Strain | Looks like |
|---|---|
| Classic Purple | Gradients, 🚀, "in today's fast-paced world" |
| Cream Minimalist | Serif headline, one *italic* word, terracotta. Not a page. A feeling. |
| LinkedIn Guru | One sentence per line, and three lessons from a spilled coffee |
| Eager Assistant | "Great question!" and three offers at the end |

If you don't choose, the skill picks the strain that clashes hardest with your content.

## Slop meter

A small Python script, no packages needed. It counts the tells so the "after" has to beat the "before".

```bash
python skills/slop-everything/scripts/slop_meter.py README.md
```

It reads English only, and it's a joke: don't use it to accuse anyone of using AI.

## What it won't do

Overwrite your original, break your code, change real facts, or put fake quotes in real people's mouths.

## License

[MIT](LICENSE)
