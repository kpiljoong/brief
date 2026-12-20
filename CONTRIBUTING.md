# Contributing

Thanks for looking. Weak output, rule ideas and new document types are welcome as [issues](../../issues/new/choose); pull requests too, ideally after a short issue so we can agree on the direction first.

## Layout

- `skills/<name>/SKILL.md`: one skill per folder. The folder name and the `name` field must match.
- `shared/principles.md`: the rules every skill follows. Edit it here, then run `python3 scripts/check_skills.py --sync` to copy it into each skill's `references/`. The copies exist so a skill still works when installed on its own.
- `examples/`: a source and the output of each skill applied to it. Made-up data only.
- `.claude-plugin/`: the manifests that let Claude Code install the repository as a plugin.

## Checks

```bash
python3 scripts/check_skills.py
```

It checks each skill's frontmatter (name matches folder, description present and at most 1024 characters), that every skill carries an up-to-date copy of the principles, and that the manifests are valid JSON.

## Behaviour tests

`evals/<case>/prompt.md` gives the model a task with a trap; `graders/criteria.md` says what passing means. Run them with `claude plugin eval . --runs 3` (each run is a real model call on your account). When you find a skill failing in real use, add the smallest made-up case that reproduces it.

## Ground rules

- **Rules, not adjectives.** A rule should be something a reviewer can check: "every number has a baseline", not "be clear".
- **Show it.** A new rule comes with a before/after pair, ideally added to an example.
- **Never invent.** Skills must leave gaps as open questions rather than fill them with plausible numbers. This lives in `shared/principles.md`; do not weaken it in a skill.
- **Mark the strength of a rule.** Must for what makes a document wrong, Should for what makes it weak, Default for lengths and counts.
- **Examples obey the skills.** An example that breaks a Must rule is a bug.
- **Write the skill in English; keep language-specific examples in their language.** Korean patterns stay in Korean.
- **Keep the descriptions honest.** The description decides when an agent loads a skill. Include the phrases people actually type, in Korean and English.
- **No real company data** in examples or issues.

By contributing you agree your work is released under the [MIT License](LICENSE).
