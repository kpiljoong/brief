---
name: doc-review
description: Review a finished document (memo, update, request, strategy, design doc, README, post, paper, deck or page) the way its reader would - leadership, a team, the public or an academic audience - before it is sent. Checks the conclusion against its evidence, recomputes derived numbers, compares documents from the same source, finds the weakest assumption and the question the reader will raise, checks fit to the reader, and returns a verdict with prioritized fixes. Use for requests like "review this before I send it", "is this ready for my VP", "will the team get this", "poke holes in this", "check the numbers", "검토해줘", "보내기 전에 봐줘", "경영진 관점에서 리뷰해줘", "허점 찾아줘".
---

# Document Review

Goal: tell the author, before the reader does, whether the document can be sent, and what to fix first.

**Read `references/principles.md` first.** Its Must rules are the main checklist: a document that breaks one is not ready, however well written.

**Know the reader** (`references/readers.md`): review as that reader. If the request does not say who it is for, ask, or review for the reader the document itself addresses and say which.

Review in the language of the request. Quote the document in its own language.

## 1. Read like the reader (Must)

1. **Read the source too, if there is one.** Most serious errors are differences between the source and the document: an invented target, a changed denominator, a proposal shown as a fact. Without the source, say that the review could not check them.
2. **Recompute every derived number** from the inputs the document states. Show the arithmetic for any that do not reproduce.
3. **Compare every document from the same source:** numbers, dates, people, assumptions.
4. **Check claims against evidence:** causality from timing, pilots generalized, estimates shown as facts, ranges collapsed to points, run-rate presented as realized.
5. **If the document recommends or asks for something, run the challenge** in principles section 2 against it: the strongest objection, the weakest assumption, the cheapest alternative, the sensitivity case that changes the ranking. Check whether the document answers each.
6. **Check what the reader must do:** who must do what, by when, and whether the date is a fixed constraint or a proposal. A document with nothing to do says so.
7. **Check fit to the reader:** does it open with what this reader needs first, use evidence they trust, define the terms they may not know, and answer the questions their profile lists?
8. **Do not rewrite the document.** Point to the sentence, say what is wrong and what a fix must do. Offer a rewritten sentence only where it is the clearest way to show the fix.
9. **Do not invent problems to look thorough.** Every finding names a specific sentence, number or omission.

## 2. Severity (Should)

| Severity | Meaning |
|---|---|
| Critical | Breaks a Must rule, or would lead the reader to a wrong decision or a wrong action: a wrong number, an invented fact, a recommendation that does not hold under a plausible case |
| Major | Weakens the case or invites a question the document cannot answer: a missing alternative, an unanswered objection, an unclear ask, a step the reader cannot follow, written for the wrong reader |
| Minor | Clarity and wording: abstract phrasing, a topic title, length |

## 3. Verdict (Must)

One of:

- **Ready to send:** no Critical or Major findings.
- **Ready with revisions:** Major findings only, each fixable without new information.
- **Not ready:** any Critical finding, or a Major one that needs information the author does not have yet.

## 4. Output

1. **Verdict** and the reader it was reviewed for, with its reason in one or two sentences.
2. **Findings** as a table, most severe first: severity, where (quote or section), finding, why it matters to the reader, what the fix must do.
3. **Questions the reader will ask**, at most five, with whether the document answers each.
4. **What is strong**, in at most three lines, so the author keeps it while fixing the rest.

No rewritten document unless the user asks for one.
