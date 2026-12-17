# 8. executive-review

- Input: the first draft of the decision memo, [drafts/03-decision-memo-draft.md](drafts/03-decision-memo-draft.md), checked against [source.md](source.md)
- Reader of the review: the memo's author, before it goes to the VP
- The fixed memo is [03-decision-memo.md](03-decision-memo.md)

---

## Verdict: Not ready for decision

The recommendation may well be right, but the memo claims B "saves the most" when a plausible case reverses that, and its headline Q1 figure multiplies a full-rollout saving by three months although Vendor K is not covered until the end of March. Both reach the VP as facts.

## Findings

| Severity | Where | Finding | Why it matters | The fix must |
|---|---|---|---|---|
| Critical | 5. Why B: "It saves the most." | B's net saving depends on Vendor K's share of searches, which the source does not give. With no hits on Vendor K, B's net ($192K x 71% x (1 - share) - $45K) falls below A's best case of $38K once Vendor K passes about 39% of searches; at 50% it is $23K. | The VP would approve on a ranking that may be wrong. | State the condition under which B wins, and what to check before committing (search volume by vendor). |
| Critical | Basis: "65% non-K share x 71%" | Vendor K is 35% of **restaurants** in the source. The memo uses it as 35% of **searches** without saying so. | Every saving figure rests on this; the reader cannot see it. | Name the assumption and show what changes if it is wrong. |
| Critical | 1. Decision required: "Q1 partner API fees run $220-360K higher" | $74-121K is the monthly saving once every vendor is cached; Vendor K is not covered before the end of March, and the source does not say all 8,400 restaurants arrive on Jan 1. | Overstates the cost of delay by up to $140K. | Separate run-rate from realized Q1 savings and build Q1 from the rollout schedule. Realized: $35-74K a month, $110-220K for the quarter. |
| Major | 1. Decision required: "Decide by Friday, Oct 20" | The source gives only "budget locks the week of Oct 23". Oct 20 is the author's proposal. | The VP may treat an internal proposal as an external deadline. | Show the budget lock as the constraint and Oct 20 as proposed. |
| Major | 8. Plan: "End Dec: cache on all non-K vendors" | The memo's own open questions ask whether the rollout can proceed without the SRE, who joins in January. | The plan depends on an answer the memo does not have. | Make the milestone conditional on that answer. |
| Major | 6. Risks: "Even with no K hits, B saves $44K/month net" | True only if Vendor K is 35% of searches and the chain restaurants are all live. | Presents the best case of an unknown as the safety net. | Give the condition, and the figure under the 50% case ($23K). |
| Minor | 7. Revisit criteria | The thresholds (2.1%, 50%, 1.3x) are sensible but not in the source. | A reader may think they were agreed. | Label them as proposed. |

## Questions the VP will ask

| Question | Answered by the draft? |
|---|---|
| What share of our searches goes through Vendor K? | No |
| How much do we actually save in Q1, given the rollout dates? | No: it gives the full-rollout figure |
| If the rate deal comes through, do we still need two engineers? | Partly: says A and B combine, not whether the SRE is still worth it |
| Can the backend engineer start the rollout without the SRE? | No: listed as an open question, yet the plan assumes it |
| What happens if the chain restaurants arrive late? | No |

## What is strong

- The comparison is fair: the status quo is an option, each option says why someone would choose it, and C is rejected with a reason.
- Reversibility is explicit and per vendor, which lowers the stakes of being wrong.
- The basis of estimates exists, which is how this review could find the errors.
