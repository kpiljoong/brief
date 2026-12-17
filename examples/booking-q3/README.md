# Example: restaurant booking platform, Q3

A made-up quarter for a seven-person team that runs table search and reservations, and each skill applied to the same source. Every name and number is fictional.

| File | Skill | Input |
|---|---|---|
| [source.md](source.md) | | A. the team lead's raw notes, B. an AI-written draft |
| [01-exec-style.md](01-exec-style.md) | `exec-style` | The AI draft (B) |
| [02-pyramid-structure.md](02-pyramid-structure.md) | `pyramid-structure` | The raw notes (A) |
| [03-decision-memo.md](03-decision-memo.md) | `decision-memo` | The raw notes (A) |
| [04-leadership-update.md](04-leadership-update.md) | `leadership-update` | The Q3 results and incidents in A |
| [05-resource-request.md](05-resource-request.md) | `resource-request` | The staffing and cost notes in A |
| [06-exec-deck.html](06-exec-deck.html) | `exec-deck` | The decision memo (03), laid out as 7 slides |
| [07-exec-page.html](07-exec-page.html) | `exec-page` | The Q3 update (04), laid out as a one-page brief |
| [08-executive-review.md](08-executive-review.md) | `executive-review` | The first draft of the decision memo, [drafts/03-decision-memo-draft.md](drafts/03-decision-memo-draft.md) |
| [09-strategy-memo.md](09-strategy-memo.md) | `strategy-memo` | The raw notes (A) |
| [ko/03-decision-memo.md](ko/03-decision-memo.md) | `decision-memo` | The raw notes (A), written in Korean |

Open the two HTML files in a browser. The deck takes arrow keys and prints one slide per page.

Things worth noticing:

- The review (08) is of a real earlier draft of the decision memo. It finds the errors that were in it: a ranking that a sensitivity case reverses, a share of restaurants used as a share of searches, and a full-rollout saving multiplied over a quarter in which the rollout is not finished. The current memo (03) is the fixed version.
- The AI draft says the team "seamlessly handled a variety of operational challenges". The notes show 310 double-booked tables that restaurants found before the team did. `exec-style` and `leadership-update` both put it back.
- Savings are a range, not one number: Vendor K (35% of restaurants) was not in the pilot, so the low end assumes no cache hits there. Every document also states that it treats Vendor K's share of restaurants as its share of searches, and what changes if that is wrong. The derivation is at the end of [03-decision-memo.md](03-decision-memo.md).
- Anything the notes do not say (targets, owners, root causes) is left as `[TODO]` rather than filled in. Proposed dates and thresholds are labelled as proposals.
- Improvements are said to follow the move to the new service, not to be caused by it: the notes show timing, not cause.
- Open questions are listed after each Markdown document. The deck and the page mark gaps in place and keep the list out, so they can be shared as they are.
