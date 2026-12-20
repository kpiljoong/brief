# Brief

Agent skills for writing to one reader at a time (leadership, a team, the public, or a class or committee): **the point first, numbers with a baseline, problems in plain sight**, in Korean or English that doesn't read like an AI wrote it.

```diff
- This initiative aims to leverage a robust, intelligent caching layer to unlock significant cost efficiencies.
+ Cache availability searches to cut partner API fees by $35-59K a month. In a two-week pilot
+ on 300 restaurants, the cache answered 71% of searches and failed bookings fell (1.9% vs 2.1%).
```

Nine skills in the open [Agent Skills](https://agentskills.io) format (`SKILL.md`), so they work in Claude Code, Codex and other agents that read skills.

Every document is written for one reader, named in the request or asked for. `shared/readers.md` describes four: **leadership** (the conclusion and the ask first), **a team** (what it means for their work, how it works, what to do next), **the public** (why it matters, an example, how to start, honest limits) and **an academic audience** (the question and the contribution, a reproducible method, limits stated). The reader sets order, emphasis and tone; it never relaxes the evidence rules.

Five skills work for any reader:

- **`style`** edits prose so each sentence says what happens, by how much, and why, in the register the reader expects. Removes abstract nouns and AI phrasing, tags facts, estimates and targets, and never invents a missing number: it leaves an open question instead. Every other skill uses its wording rules.
- **`structure`** turns notes into one argument or explanation: a governing thought, 3-5 key lines that are claims rather than topics, and a headline test (the titles alone must carry the point). Arguments are grouped or a chain; explanations follow the reader's questions.
- **`page`** lays a document out as one page: the point, what the reader should do and the evidence on the first screen, then sections whose headings state their point. Reads on a phone, prints on a page or two.
- **`deck`** makes slides whose titles alone carry the argument: the point and what the reader should do on slide 1, one message and one piece of evidence per slide, caveats beside their numbers, speaker notes for a talk. Arrow keys to present, prints one slide per page.
- **`doc-review`** reads a finished document as its reader would: recomputes the numbers, compares it with its source and with sibling documents, runs the strongest objection, checks fit to the reader, and returns a verdict (ready, ready with revisions, not ready) with prioritized findings.

Four are genres written for leadership:

- **`decision-memo`** gets a decision, not a nod: the ask and its deadline first, a fair comparison that includes the status quo, what we give up, and measurable criteria for reopening the decision.
- **`leadership-update`** reports outcomes rather than activities: status with its reason, incidents by customer impact, misses in the table, concrete asks.
- **`resource-request`** justifies headcount or budget with a capacity table, internal alternatives already checked, payback from realized (not run-rate) savings, and what happens if it is declined.
- **`strategy-memo`** sets direction for the next few quarters: a diagnosis of the main obstacle, a few choices that answer it, guiding principles, and what the team will not do.

All nine share one set of principles that override everything else in them: **evidence integrity** (no invented targets or owners, no causality from timing alone, effects measured against the comparison group, no silent change of denominator, estimates stay estimates, run-rate kept apart from realized impact), **challenge the recommendation** whenever the document asks for something, **one deliverable** (supporting skills lend their rules, not their output) and **one reader**. Each skill's rules are marked Must, Should or Default.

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

The skills show up as `brief:style`, `brief:decision-memo` and so on. Use either the plugin or the script, not both, or each skill loads twice.

**Upgrading from the leadership-only version.** Five skills were renamed when Brief began writing for any reader: `exec-style` is now `style`, `pyramid-structure` is `structure`, `exec-page` is `page`, `exec-deck` is `deck` and `executive-review` is `doc-review` (so it does not clash with Claude Code's built-in `/review`). Running the install script again removes the old links and adds the new ones.

## Usage

Ask as you normally would; the description of each skill decides when it loads.

- "Write a memo to get a decision on this from my VP" -> `decision-memo`
- "Turn these meeting notes into a deck outline" -> `structure`
- "Summarize this quarter on one page" -> `leadership-update`
- "We need two more engineers; write the justification" -> `resource-request`
- "Make this exec-ready and drop the AI tone" -> `style`
- "Turn the decision memo into slides for Thursday" -> `deck`
- "Make the Q3 update a page I can share" -> `page`
- "A page our two new engineers read on day one" -> `page`, for a team
- "Slides for my 10-minute seminar talk" -> `deck`, for an academic audience
- "Write the release post for our users" -> `structure` and `style`, for the public
- "Write our platform direction for next year" -> `strategy-memo`
- "Review this before I send it to my VP" -> `doc-review`

Requests in Korean work the same way.

In Claude Code you can also call one directly, such as `/decision-memo` (or `/brief:decision-memo` when installed as a plugin).

## Testing

`check_skills.py` checks the files. The cases in `evals/` check behaviour: each gives a model made-up notes with a trap (a metric without a target, an improvement that only coincides with a change, a staged rollout, a weak headcount request) and a grader says whether the output fell into it.

```bash
claude plugin eval . --runs 3
```

The run compares answers with and without the skills.

Changes to the skills were also checked by blind comparison: the same request from the same made-up notes, one agent with the skills and one without (or with the previous version), the two outputs shuffled and judged by two Claude and two GPT graders, each in both orders. After the change from leadership-only to any reader, the new skills beat the previous version on a leadership one-pager (4-0) and on a memo review (3 wins, 1 tie), and beat no skills on a first-day page for new engineers (4-0), a graduate seminar deck (4-0), a public README (4-0) and a project blog post (3-1). On a release post they had not been tuned for, the result was even (2-2). The graders are models, and each output was written once, so treat a close result as a tie.

## Examples

[`examples/booking-q3/`](examples/booking-q3/) holds one messy source, a quarter's notes from a restaurant booking team plus an AI-written draft, and the output of each skill applied to it, including [the deck](examples/booking-q3/06-deck.html), [the one-page brief](examples/booking-q3/07-page.html), a [review](examples/booking-q3/08-doc-review.md) that catches the errors in an earlier draft of the decision memo, and the same memo [written in Korean](examples/booking-q3/ko/03-decision-memo.md). Every name and number in it is made up.

[`examples/helpline-triage/`](examples/helpline-triage/) writes for two other readers from one source, a team's notes on a support-ticket triage agent: [a first-day page for new engineers](examples/helpline-triage/01-team-page.html) and [slides for a graduate seminar talk](examples/helpline-triage/02-seminar-deck.html).

## Layout

| Path | Contents |
|---|---|
| `skills/<name>/SKILL.md` | The nine skills |
| `shared/principles.md` | The shared principles, copied into each skill's `references/` |
| `shared/readers.md` | The four readers, copied into each skill's `references/` |
| `examples/` | A source and each skill's output on it |
| `.claude-plugin/` | Plugin and marketplace manifests for Claude Code |
| `evals/` | Behaviour tests: does a skill invent a target, infer cause from timing, ignore a sensitivity case? |
| `scripts/install.sh` | One install for Claude Code and Codex |
| `scripts/check_skills.py` | Frontmatter, manifest and principles-copy checks; `--sync` copies the principles and readers |

More: [contributing](CONTRIBUTING.md)

## Related

- [folio](https://github.com/kpiljoong/folio) turns material and a purpose into the whole set for one reader and venue (the main document, slides, figures, a chat summary, likely questions), using Brief for the words.
- [figure](https://github.com/kpiljoong/figure) draws the diagrams: true to the source, rendered and checked before they ship.

## License

[MIT](LICENSE)
