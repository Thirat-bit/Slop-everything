<div align="center">

# ✨ Slop Everything ✨

**An agent skill that makes anything look unmistakably AI-generated.**<br>Already looks like AI? It makes it worse.

<img src="assets/with-vs-without.png" alt="Two web pages made from the same prompt about a lost cat. Without the skill: a plain LOST CAT poster. With the skill: a purple gradient startup landing page for BiscuitFlow AI, with the headline &quot;Biscuit isn't just lost. Biscuit is fully remote.&quot;, floating emoji, a Watch Demo button and a chatbot called BiscuitGPT.">

<sub>Real output, unedited. <a href="#how-the-comparison-was-made">How it was made</a></sub>

</div>

## Install

```bash
npx skills add Thirat-bit/Slop-everything
```

Works with **Claude Code, Antigravity, Codex, Cursor, Gemini CLI, GitHub Copilot** and other agents that support [`SKILL.md`](https://agentskills.io/specification).

## Use

| Say this | Get this |
|---|---|
| "Slopify this resignation letter" | A sloppier copy. Your original stays as it was. |
| "Make it even sloppier" | The same thing, one level worse |
| "How sloppy is this page?" | A score, with no changes made |

## It ruins text too

**Same prompt:** "Write a short Slack message telling my team the office coffee machine is broken until Thursday."

<table>
<tr><th width="36%">Without the skill</th><th width="64%">With the skill</th></tr>
<tr valign="top"><td>

☕ Heads up, team: the office coffee machine is broken and will be out of action until Thursday. [...]

</td><td>

☕ **The Coffee Situation: A Comprehensive Overview**

In today's fast-paced world, the office coffee machine isn't just an appliance — it's a **robust ecosystem** of beans, water, and one button nobody has ever pressed. [...]

🔑 **Key Details**
- **Status:** The status is broken.
- **Timeline:** The timeline is until Thursday.
- **Coffee:** There is no coffee.

💡 **Pro Tip:** Leverage tea.

</td></tr>
</table>

## Pick your slop

Optional. Just add it to your request: "Slopify this, **level 4, LinkedIn Guru**".

| Style | What you get |
|---|---|
| 💜 **Classic Purple** | Gradients, glass cards, 🚀 on everything, a chatbot nobody asked for. Default for anything visual. |
| 🤖 **Eager Assistant** | "Great question!", emoji headings, three offers at the end. Default for text. |
| 👔 **LinkedIn Guru** | One sentence per line. Three lessons from a spilled coffee. |
| 🏺&nbsp;**Cream&nbsp;Minimalist** | A serif headline with one *italic* word. Not a page. A feeling. |

| Level | Name | How bad it gets |
|:-:|---|---|
| 1 | Plausible Deniability | "Wait... did you use ChatGPT?" |
| 2 | Copy-Paste | Forgot to delete "Certainly! Here's a..." |
| **3** | **Fully Generated** (default) | Nobody needs to ask |
| 4 | Visionary | Your lunch has a framework and a global roadmap |
| 5 | Slop Singularity | It knows it is slop, and it is proud |

## What it won't do

Overwrite your original, break your code, change real facts, or put fake quotes in real people's mouths.

## More

<details>
<summary><b>Other ways to install</b></summary>

<br>

For one agent only, name it. Add `-g` to install for every project.

```bash
npx skills add Thirat-bit/Slop-everything -a antigravity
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
| Codex, Cursor, Gemini CLI, GitHub Copilot | `.agents/skills/` | use the command above with `-g` |

</details>

<details>
<summary><b>The slop meter</b></summary>

<br>

A small Python script that counts AI tells, so the result has to score higher than the original. The plain cat poster scores 2. BiscuitFlow AI scores 265.

```bash
python skills/slop-everything/scripts/slop_meter.py README.md
```

It reads English only, and it's a joke. Don't use it to accuse anyone of using AI.

</details>

<a id="how-the-comparison-was-made"></a>

<details>
<summary><b>How the comparison was made</b></summary>

<br>

Both sides got the same [prompt](examples/lost-cat/prompt.txt) in a fresh Claude Code session, in an empty folder, with the same model (Claude Opus 5.6) and tools. The only differences: one folder had this skill in it, and that prompt started with `/slop-everything`.

No plugins, MCP servers or personal skills were loaded, and the tool that opens other skills was turned off. The "with" side is the first result from the current version of the skill.

The full pages: [without](examples/lost-cat/without-skill.html), [with](examples/lost-cat/with-skill.html). GitHub shows HTML as code, so download them to see them working.

</details>

[MIT License](LICENSE)
