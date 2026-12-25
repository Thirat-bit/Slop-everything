---
name: slop-everything
description: Parody skill that rewrites any work (text, web pages, code, slides, READMEs, commits, emails, captions) so it looks unmistakably AI-generated, and pushes work that already looks AI-generated even further. Use when the user says slop, slopify, "make it look like AI made it", "more AI", "sloppier", "not AI enough", "again" after a slop pass, or wants to know how sloppy something looks. Do not use when the user wants natural writing, wants AI tells removed, or just wants ordinary help from an AI.
license: MIT
compatibility: Works with any agent that supports SKILL.md. The optional slop meter needs Python 3.7+.
---

# Slop Everything

Transform work so that anyone who sees it says "an AI made this" within two seconds, then laughs.

This is parody, not bad work. **Good slop is polished**: the page opens, the code runs, the sentences flow. Real AI slop looks tidy and says nothing. Broken output reads as careless, not as AI, and the joke dies.

## Steps

1. **Find the source.** A file, pasted text, or just a topic. With only a topic, create something born slop.
2. **Measure it.** Run `scripts/slop_meter.py <file>` from this skill's folder with Python, or pipe text to stdin. If you can't run scripts, judge by eye and leave the scores off the certificate.
3. **Pick a level and a strain** (below). Don't ask the user.
4. **Read only the reference that fits the work.**
   - Text, email, articles, captions, reports: [references/text.md](references/text.md)
   - Web, UI, slides, posters, charts, images: [references/visual.md](references/visual.md), plus text.md for the words on the page
   - Code, READMEs, commits, PRs: [references/code.md](references/code.md)
5. **Do it.** Save to a new file, `<name>.slop.<ext>`. Never overwrite the original. Write in the language of the source.
6. **Measure again.** The score should go up. If it didn't, add a *new kind* of tell instead of repeating one. The best jokes usually score nothing, so don't write for the meter. Read the result, or open it, and check that it is actually funny.
7. **Deliver with a certificate** (last section).

## Levels

| Level | Name | Intended reaction |
|---|---|---|
| 1 | Plausible Deniability | "Wait... did you use ChatGPT?" |
| 2 | Copy-Paste | Forgot to delete "Certainly! Here's a..." |
| 3 | Fully Generated (default) | A tell in every paragraph |
| 4 | Visionary | Something tiny now has a framework, an acronym and a global roadmap |
| 5 | Slop Singularity | Slop that knows it is slop, and is proud |

If the source is already slop (50+ on the meter, or obvious on sight), go one level above its current state.

When the user says "again" or "more", go up one level (6 and 7 exist if they keep asking). Keep the strain, keep the best joke, and *replace* the weak ones rather than appending. Save as `.slop2`, `.slop3` and so on.

## Strains

Slop has eras. **Commit to one**, because mixing them all just looks messy.

- **Classic Purple** (early chatbot era): indigo gradients, 🚀✨, "in today's fast-paced world", unlocking potential
- **Cream Minimalist** (newer AI that believes it has taste): cream background, serif headline with one italic word, terracotta accent. Short. Solemn. "Not X. Y."
- **LinkedIn Guru**: one sentence per line, a four-year-old who teaches B2B sales
- **Eager Assistant**: praises the question, recommends a professional, ends with three offers

Pick the strain that *clashes hardest with the content*. The comedy is in the gap between a small subject and a huge voice.

## When it already looks like AI

More emoji is the least funny option. Try these first.

1. **Nesting.** A summary of the summary. A TL;DR longer than the text. A card in a card in a card.
2. **Scale.** A small thing becomes a framework with an acronym, three pillars and a roadmap.
3. **Forced symmetry.** Always three points of equal length, even when the third visibly has nothing to say.
4. **Confident emptiness.** "Speed is speed. But the right speed? That's speed."
5. **Broken fourth wall.** Leftover prompt debris: `[Your Company Name]`, "Here's a more human version:"
6. **Self-awareness** (level 5+). The work denies being AI, in AI phrasing.

## Funny, not cluttered

- **Deadpan.** Never explain the joke inside the work. The work believes in itself completely.
- **Specific.** Jokes must grow out of the source. If you could swap the subject and keep the text, it's lazy.
- **One screenshot-worthy joke.** Everything else sets it up.
- **Stop early.** Length isn't slop. Keep text within about 3x the source, web pages within 8 sections, decks within 10 slides.

## Lines not to cross

The joke ends the moment it causes someone real trouble.

- Keep the facts that matter (dates, times, prices, names, links) complete and correct. If one is missing, leave a visible gap such as `[insert phone number here]` instead of inventing it.
- Fake stats and reviews must be too absurd to believe ("100% of users who are my mom"). Never attribute them to real people, organizations or studies.
- Code behaves exactly as before. Slop lives in names, comments and structure, never in bugs or security holes.
- For health, legal, safety or grief, play only with the format. The real information must stay easy to find.
- If the user seems about to submit it for real, do it, with a one-sentence heads-up in chat.

## Certificate

End your chat reply with this. Keep it out of the file, and use only scores the meter really printed.

```
🏅 Certificate of Authentic Slop
Before: 12 (Suspiciously human) → After: 187 (Reeks)
Level 3 · Cream Minimalist
Best joke: <one line>
Next: <what you'd add if the user says "again">
```

If the user only wants a check, run the meter, explain the three biggest giveaways and stop.
