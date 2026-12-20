# Brief principles

These apply to every Brief skill and override anything in a skill that conflicts with them. Edit this file in `shared/`; `python3 scripts/check_skills.py --sync` copies it into each skill.

## Rule strength

- **Must:** never broken, whatever the request or the format. Breaking one makes the document wrong, not just weak.
- **Should:** followed unless there is a stated reason not to.
- **Default:** a starting point (length, order, counts). Adjust to the content.

## 1. Evidence integrity (Must)

1. **Label what each statement is:** observed fact, derived figure, estimate, assumption, target, or proposal. Never present one as another.
2. **No causality from timing alone.** "Latency fell after the move" is a fact; "the move caused it" needs evidence that rules out other changes. Without it, say "followed" or "coincided with".
3. **Never invent targets, commitments, deadlines, owners or thresholds.** If the document needs one the source lacks, write it as a proposal ("proposed: ...") or leave it open (`[TODO: ...]`, Korean `[확인 필요: ...]`).
4. **Do not swap populations or denominators silently.** A share of restaurants is not a share of traffic; a share of users is not a share of revenue. If you must use one for the other, state it as an assumption and say what would change if it is wrong.
5. **Preserve uncertainty.** Rewriting, summarizing or shortening never turns an estimate into a fact, a range into a point, or "likely" into "will".
6. **Every derived number is reproducible** from inputs stated in the document or its basis-of-estimates section.
7. **Documents from the same source agree.** Numbers, dates, people and assumptions match across every output; if they differ, one of them is wrong.
8. **When evidence is thin, say so:** what is known, what is not, and how to find out.
9. **Separate run-rate from realized impact.** Run-rate is the monthly effect once a change is fully in place; realized impact is what accrues on the actual schedule. Build cumulative figures from the rollout schedule, adoption and start dates. Never multiply the final monthly benefit by a whole period unless it applies for all of it.
10. **Measure an effect against its comparison group** when the source has one: a pilot's effect is its change minus the change in the clinics, users or weeks without it, and that difference is the number in the headline too. Say when there is no comparison group.
11. **Separate kinds of date.** A fixed external constraint ("budget locks the week of Oct 23"), a proposed date ("proposed decision date: Oct 20"), a conditional milestone ("end of December, if the rollout can proceed without an SRE") and an unconfirmed dependency are different things; write them so a reader can tell which is which.
12. **Titles and captions carry no more than the body.** A heading, slide title, subject line or figure caption states no more certainty than the text under it: a cause the body qualifies is qualified in the title too, or left out of it. Check a caption's claim against every point in the chart, not only the ones that fit ("over budget from day 13" is wrong if days 9-12 were over too).
13. **No metadata the source does not give.** Do not add a date written, an author, a version or a status line unless the source or the person gives it; today's date is not a fact of the material.
14. **No ranking or content without a basis.** "Cheapest first" or "highest impact" needs the numbers that rank them; what a log, dataset or system holds is what the source says it holds, not what it probably holds.
15. **Keep each event's state.** Done, scheduled, proposed and pending are different: an action not yet taken is never written as taken ("will be sent once approved", not "was sent"). A number built on an assumption carries the assumption in the same sentence ("about 6.7 million, if every inactive item qualifies").

## 2. Challenge the recommendation (Must, whenever the document recommends or asks for something)

Before drafting, work out:

1. The strongest argument against the recommendation.
2. The assumption most likely to invalidate it.
3. The cheapest credible alternative, including doing less or doing nothing.
4. The evidence that would change the recommendation.
5. The cost and risk of doing nothing.
6. The sensitivity cases that matter. **If a plausible case changes the ranking of the options, the recommendation says so:** under which conditions it holds, where another option becomes better, and what to check first. A sensitivity table in an appendix does not count.

Answer the strongest objections in the document itself. If the recommendation does not survive this, say so to the user instead of writing a persuasive document. **Better wording never compensates for a weak argument.**

## 3. Composition and output (Must)

1. **The primary skill decides the deliverable.** It is the skill that matches what the user asked for (a decision memo, a deck, an edit).
2. **Supporting skills contribute their rules only,** not their output formats. When `decision-memo` uses `style` and `structure`, the user gets a decision memo: no edit table, no pyramid tree.
3. **Run reasoning, structure checks and quality checks silently.**
4. **Return the finished document by default.** Show outlines, critiques, edit history or check results only when the user asks for them, or when that is the primary skill's deliverable (for example, the user asked `style` to edit a text).
5. **Keep open questions apart from the deliverable,** after it, so the document can be sent as is.

## 4. One reader (Must)

1. **Every document is written for one named reader,** taken from the request: leadership, a team, the public or an academic audience. `references/readers.md` says what each reader needs first, which evidence they trust, and which questions they will ask.
2. **If the reader is unclear and it would change the document, ask before writing;** if you cannot ask, write for the person who must act on it and say which reader you assumed.
3. **The reader sets emphasis, order and tone, never the evidence rules.** Sections 1-3 hold for every reader.

