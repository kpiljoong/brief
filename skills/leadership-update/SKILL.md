---
name: leadership-update
description: Write weekly, monthly or quarterly progress reports and leadership updates. Leads with outcomes (what changed) rather than activities (what we did), states misses and incidents plainly, and ends with next steps and clear asks. Use for requests like "write the weekly update", "summarize the quarter", "status report", "update for my VP", "주간 보고 써줘", "분기 성과 정리", "경영진 업데이트", "리더십 보고".
---

# Leadership Update

Goal: a leader learns in one minute **whether things are on track, and what they need to know or help with**.

**Read `references/principles.md` first.** Its Must rules (evidence integrity, composition and output) override this file. The reader is leadership: follow its profile in `references/readers.md`.

Write in the language of the source or of the request.

## 1. Activity, output, outcome

| Kind | Definition | Example | Place in the update |
|---|---|---|---|
| Activity | What we did | Worked on the availability cache | Rarely used |
| Output | What we produced | Shipped the availability cache | Evidence |
| Outcome | What changed | Search latency p95 2.4 s -> 0.9 s | The headline |

Headlines are outcomes. If there is no outcome yet, write the output and say when the outcome will be measured. Activity alone is worth reporting only when it carries news a leader needs: a dependency, a delay risk, or the result of a validation.

## 2. Structure (Should)

1. **TL;DR** (at most 3 lines): overall status (On track / At risk / Off track) with its reason, and whether there is an ask. Without a target or plan to judge against, state the facts instead of a status (Must 5).
2. **Outcomes:** metrics that moved, as previous -> current, against target where a target exists.
3. **Evidence:** the outputs behind them. Brief.
4. **Gaps and problems:** missed targets, incidents, delays, each with impact, cause, action and prevention.
5. **Next steps:** target outcomes, milestones and dates.
6. **Asks:** what leadership must decide or help with. If nothing, write "None".

## 3. Must

1. **Every problem in the source appears in Gaps and problems.** Bad news goes first, briefly, with the action.
2. **Targets come from the source.** A metric without a stated target gets "no target set" or `[TODO]`, never an invented one, and is not marked "missed".
3. **Outputs and outcomes are linked by evidence, not by timing.** "Latency fell after the move" unless something rules out other causes.
4. **Incidents are described by customer impact:** scope, duration, and how they were detected (internal alert or customer report).
5. **A status needs something to be judged against.** "On track", "At risk" and "Off track" compare progress with a target, plan, date or commitment in the source. If the source has none, do not give one: write what changed and what is open, and add the missing target or plan to the open questions. Improving metrics alone do not make a team "on track".

## 4. Should

1. **Give the status with its reason.** "At risk: the chain partner's table data is two weeks late."
2. **Numbers as previous -> current (target).**
3. **Credit the team specifically:** who did what, and what changed.
4. Wording follows `style`.

## 5. Defaults

- Half a page weekly, one page quarterly. The rest goes to an appendix.
- A table only for the outcome metrics.

## 6. Quality check (silent)

- Could a leader who read only the TL;DR describe the state accurately?
- Is any headline an activity?
- Were there problems while Gaps is empty?
- Is any target, cause or date in the update missing from the source?

## 7. Output

The update, with the section 2 structure as headings. **Open questions** follow it, apart from it.
