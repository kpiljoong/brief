---
name: structure
description: Design or restructure the argument or explanation of any document - a report, proposal, design doc, README, blog post, talk or paper - for its reader (leadership, a team, the public or an academic audience), using the Pyramid Principle (Barbara Minto) - answer first, an SCQA opening, grouped support and a headline test. Use for requests like "structure this", "make it answer-first", "outline the deck", "outline the post", "the logic doesn't read", "draft a table of contents", "구조 잡아줘", "두괄식으로", "슬라이드 흐름 짜줘", "목차 짜줘", or to turn scattered notes and meeting minutes into one argument.
---

# Structure

Goal: a reader knows the conclusion from the top sentence alone, and the titles read in order make the whole argument.

**Read `references/principles.md` first.** Its Must rules (evidence integrity, challenging the recommendation, composition and output, one reader) override this file. When another skill uses structure, only its structure applies; that skill decides the output.

**Know the reader** (`references/readers.md`): it decides what the top sentence must hold and which shape in section 3 fits.

Write in the language of the source or of the request.

## 1. Parts

```
Governing thought (one sentence: claim + key reason + ask)
├── Key line 1 (a claim, not a topic)
│   ├── Support 1-1 (fact, number)
│   └── Support 1-2
├── Key line 2
└── Key line 3
```

- **Governing thought:** the one sentence the reader must remember. If you need something from the reader (a decision, a review, a change in their work), it goes here.
- **Key lines:** each answers a question the reader would ask of the governing thought ("why?", "how?", "really?").
- **Support:** facts, data and cases behind each key line.

## 2. Must

1. **The conclusion comes first.** Never open with background.
2. **Titles are claims, not topics,** except section names a venue fixes (a paper's "Method"); there the section's first sentence carries the claim. "Cost overview" is wrong; "Partner API fees double to $192K/month in Q1 on the current design" is right.
3. **Every key line has support,** and every piece of support belongs to its key line.
4. **A key line claims no more than its support shows.** A pilot result is a pilot result in the title too ("answered 71% of searches in a 300-restaurant pilot").

## 3. Should

1. **Choose the shape of the argument, then keep to it.**
   - **Grouped (inductive):** key lines are parallel reasons of one kind that together support the governing thought ("A, B and C, therefore X"). They must not overlap and must together be enough. Do not mix kinds on one level: if one key line is a cause, they all are.
   - **Sequential (a chain):** key lines are steps of one line of reasoning, such as problem -> cause -> fix -> what it takes, or why now -> does it work -> why this option -> what we need. Here each key line is a different kind on purpose; what matters is that each step follows from the previous one.
   - **By the reader's questions (an explanation):** for a document that teaches rather than argues (onboarding, a README, a tutorial, a design walkthrough), key lines follow the questions the reader asks in the order they ask them ("what is it?", "how does it work?", "what do I do?"). The top sentence still states the point.
   - Leadership usually reads grouped arguments faster; decisions and proposals usually need a chain; a team and the public usually need an explanation; an academic paper keeps its venue's sections, each answer-first.
2. **Open an argument with SCQA in A -> S -> C order:** the Answer, then a short Situation the reader already agrees with, then the Complication. The Question may stay implicit.
3. **Run the headline test** (section 5) before writing anything else.

## 4. Common LLM mistakes (avoid)

- Opening with background, definitions or history
- Empty sentences such as "as follows" or "다음과 같습니다"
- Hiding the conclusion in a final "Summary" section
- Topic-shaped outlines: "Overview / Current state / Issues / Improvements / Expected effects" ("개요 / 현황 / 문제점 / 개선방안 / 기대효과")

## 5. Headline test

Read only the governing thought and the key line titles in order:

- Do they alone convey the conclusion and the reasons?
- Does removing any one break the argument? (If not, that key line is unnecessary.)
- Does each title contain a number or a concrete object?
- Does any title claim more than its support?

## 6. Defaults

- 2-5 key lines; 3-4 is typical.
- One key line per section. In a deck, one message per slide: a key line with heavy support may take more than one slide.

## 7. Output, when structure is the primary skill

1. **Governing thought**
2. **SCQA** (A -> S -> C)
3. **Pyramid tree**, saying whether it is grouped, sequential or by the reader's questions
4. **Headline test** (the titles read as a paragraph, with pass or fail per check)
5. **Proposed document or slide order**
