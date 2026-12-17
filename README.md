# Brief

Agent skills for writing to leadership: **answer first, numbers with a baseline, problems in plain sight**, in Korean or English that doesn't read like an AI wrote it.

```diff
- This initiative aims to leverage a robust, intelligent caching layer to unlock significant cost efficiencies.
+ Cache availability searches to cut partner API fees by $35-59K a month. In a two-week pilot
+ on 300 restaurants, the cache answered 71% of searches and failed bookings fell (1.9% vs 2.1%).
```

Nine skills in the open [Agent Skills](https://agentskills.io) format (`SKILL.md`), so they work in Claude Code, Codex and other agents that read skills:

- **`exec-style`** edits prose so each sentence says what changes, by how much, and why. Removes abstract nouns and AI phrasing, tags facts, estimates and targets, and never invents a missing number: it leaves an open question instead. The other four skills end with it.
- **`pyramid-structure`** turns notes into one argument: a governing thought, 3-5 key lines that are claims rather than topics, and a headline test (the titles alone must carry the argument).
- **`decision-memo`** gets a decision, not a nod: the ask and its deadline first, a fair comparison that includes the status quo, what we give up, and measurable criteria for reopening the decision.
- **`leadership-update`** reports outcomes rather than activities: status with its reason, incidents by customer impact, misses in the table, concrete asks.
- **`resource-request`** justifies headcount or budget with a capacity table, internal alternatives already checked, payback from realized (not run-rate) savings, and what happens if it is declined.
- **`strategy-memo`** sets direction for the next few quarters: a diagnosis of the main obstacle, a few choices that answer it, guiding principles, and what the team will not do.

Two lay the result out as a file you can share, one self-contained HTML file each, with no build step:

- **`exec-deck`** makes slides whose titles alone carry the argument: the ask on slide 1, one message and one piece of evidence per slide, caveats beside their numbers. Arrow keys to present, prints one slide per page.
- **`exec-page`** makes a one-page brief: conclusion, ask and key figures on the first screen, then sections whose headings state their point. Reads on a phone, prints on a page or two.

And one checks it before it goes out:

- **`executive-review`** reads a finished document as the decision maker would: recomputes the numbers, compares it with its source and with sibling documents, runs the strongest objection, and returns a verdict (ready, ready with revisions, not ready) with prioritized findings.

All nine share one set of principles that override everything else in them: **evidence integrity** (no invented targets or owners, no causality from timing alone, no silent change of denominator, estimates stay estimates, run-rate kept apart from realized impact), **challenge the recommendation** (find the strongest objection, the cheapest alternative and the sensitivity case that changes the ranking before writing, and say so when the case does not hold), and **one deliverable** (supporting skills lend their rules, not their output). Each skill's rules are marked Must, Should or Default.

The skills are written in English. Rules that only apply to Korean, such as consistent sentence endings and untangling long noun chains, keep their Korean examples, and each skill writes in the language of your source.

## Install

**Claude Code and Codex, one install**

```bash
curl -fsSL https://raw.githubusercontent.com/kpiljoong/brief/main/scripts/install.sh | bash
```

This clones the repository into `~/.local/share/brief` and links each skill into `~/.claude/skills/` (Claude Code) and `~/.agents/skills/` (Codex). Both agents read the same files. To update both, run the same command again: it pulls the latest version and links any new skills. It stops instead if you have edited the files in `~/.local/share/brief`.

A folder that already exists under a skill's name is left alone and reported. To remove the links, run `~/.local/share/brief/scripts/install.sh --uninstall`. Set `BRIEF_DIR` or `BRIEF_TARGETS` to use other folders (older Codex versions read `~/.codex/skills`).

**Claude Code only, as a plugin**

```
/plugin marketplace add kpiljoong/brief
/plugin install brief@brief
```

The skills show up as `brief:exec-style`, `brief:decision-memo` and so on. Use either the plugin or the script, not both, or each skill loads twice.

## Usage

Ask as you normally would; the description of each skill decides when it loads.

- "Write a memo to get a decision on this from my VP" -> `decision-memo`
- "Turn these meeting notes into a deck outline" -> `pyramid-structure`
- "Summarize this quarter on one page" -> `leadership-update`
- "We need two more engineers; write the justification" -> `resource-request`
- "Make this exec-ready and drop the AI tone" -> `exec-style`
- "Turn the decision memo into slides for Thursday" -> `exec-deck`
- "Make the Q3 update a page I can share" -> `exec-page`
- "Write our platform direction for next year" -> `strategy-memo`
- "Review this before I send it to my VP" -> `executive-review`

Requests in Korean work the same way.

In Claude Code you can also call one directly, such as `/decision-memo` (or `/brief:decision-memo` when installed as a plugin).

## Testing

`check_skills.py` checks the files. The cases in `evals/` check behaviour: each gives a model made-up notes with a trap (a metric without a target, an improvement that only coincides with a change, a staged rollout, a weak headcount request) and a grader says whether the output fell into it.

```bash
claude plugin eval . --runs 3
```

The run compares answers with and without the skills.

## Examples

[`examples/booking-q3/`](examples/booking-q3/) holds one messy source, a quarter's notes from a restaurant booking team plus an AI-written draft, and the output of each skill applied to it, including [the deck](examples/booking-q3/06-exec-deck.html), [the one-page brief](examples/booking-q3/07-exec-page.html), a [review](examples/booking-q3/08-executive-review.md) that catches the errors in an earlier draft of the decision memo, and the same memo [written in Korean](examples/booking-q3/ko/03-decision-memo.md). Every name and number in it is made up.

## Layout

| Path | Contents |
|---|---|
| `skills/<name>/SKILL.md` | The nine skills |
| `shared/principles.md` | The shared principles, copied into each skill's `references/` |
| `examples/` | A source and each skill's output on it |
| `.claude-plugin/` | Plugin and marketplace manifests for Claude Code |
| `evals/` | Behaviour tests: does a skill invent a target, infer cause from timing, ignore a sensitivity case? |
| `scripts/install.sh` | One install for Claude Code and Codex |
| `scripts/check_skills.py` | Frontmatter, manifest and principles-copy checks; `--sync` copies the principles |

More: [contributing](CONTRIBUTING.md)

## License

[MIT](LICENSE)
