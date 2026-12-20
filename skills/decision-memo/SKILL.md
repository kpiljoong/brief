---
name: decision-memo
description: Write a decision memo that gets a clear decision from leadership. Use when choosing between options with real trade-offs, such as an architecture change, an investment approval, a priority shift, ownership between teams or a vendor choice. Use for requests like "I need a decision on", "compare the options", "approval request", "decision memo", "결정 받아야 해", "옵션 비교 문서", "승인 요청 문서", "의사결정 메모".
---

# Decision Memo

Goal: the decision maker can judge in five minutes **what to decide, by when, and why this option**, and trust that the comparison is fair. This is not a status update.

**Read `references/principles.md` first.** Its Must rules (evidence integrity, challenging the recommendation, composition and output) override this file. The reader is leadership: follow its profile in `references/readers.md`. Run the challenge in principles section 2 before drafting.

Write in the language of the source or of the request.

## 1. Structure (Should; keep this order)

1. **Decision required** (1-2 sentences): what must be decided, by whom, by when, and what happens if the date passes.
2. **Recommendation** (one sentence, plus up to three key reasons)
3. **Background** (at most three sentences): only why a decision is needed now.
4. **Options compared**
5. **Why this option:** why not the others, and what we give up.
6. **Risks and mitigations:** where the recommendation could be wrong, and how we would notice.
7. **Revisit criteria:** the signals that reopen or reverse the decision.
8. **Execution plan:** owners, dates, the first milestone.

## 2. Must

1. **Include the status quo** as an option: not deciding is also a choice.
2. **No straw men.** For each option, write why a reasonable person might pick it.
3. **Say what we give up.**
4. **Answer the strongest objection** found in the challenge step, in the memo itself.
5. **Revisit criteria are measurable,** and proposed thresholds are labelled as proposals.
6. **Owners and dates the source does not give stay open** (`[TODO]`), or are labelled "proposed".
7. **Estimates carry their basis.** Add a short basis of estimates whenever a number is derived.
8. **The recommendation states when it holds.** If a plausible sensitivity case changes the ranking of the options, say so in the recommendation and in "Why this option": the condition, the option that wins under it, and what to check first.
9. **Run-rate and realized effects are shown separately** when an option rolls out in stages: the monthly effect once complete, and what accrues on the planned schedule.

## 3. Should

1. **Compare options on:** one-time and recurring cost, effect (measured or estimated), time to effect, largest risk, and reversibility (two-way or one-way door).
2. **Match the evidence to reversibility.** Move fast on two-way doors; ask for more evidence on one-way doors.
3. **Express uncertainty as a range** with its basis. Not "significant savings", but "$35-59K/month (estimate, based on a 300-restaurant pilot)".
4. **Say exactly what the decision maker must do.** Not "please review", but "decide on option B before the budget locks on Oct 23 (proposed: by Oct 20)".
5. Wording follows `style`.

## 4. Defaults

- Two to four options.
- One to two pages.

## 5. Quality check (silent)

- Can a reader tell what to decide from the first two sentences?
- Would someone who opposes the recommendation call the comparison fair?
- Does the memo say what gets worse, and by how much, if the decision slips?
- Can every derived number be reproduced from the basis of estimates?

## 6. Output

The memo, using the section 1 structure as headings, with a **Basis of estimates** when numbers are derived. **Open questions** follow the memo, apart from it.
