---
name: deck
description: Turn an argument or explanation into a slide deck for its reader - a leadership review, a team meeting, a meetup or conference talk, a class or a thesis defense - delivered as one self-contained HTML file (16:9 slides, arrow keys, prints one slide per page). Every slide title is a claim, every slide carries one message and one piece of evidence, and the deck opens with the point. Use for requests like "make a deck", "slides for the leadership review", "slides for the team meeting", "talk slides", "turn this memo into slides", "발표자료 만들어줘", "슬라이드로 만들어줘", "경영진 발표 자료", "세미나 발표 자료", "PPT 초안".
---

# Deck

Goal: a reader who reads only the slide titles, in order, gets the point, the reasons and what they should do. The body of each slide proves its title and nothing else.

**Read `references/principles.md` first.** Its Must rules (evidence integrity, challenging the recommendation, composition and output, one reader) override this file. A deck that asks for something gets the challenge step before any slide is written.

**Know the reader** (`references/readers.md`): it decides what slide 1 and the last slide hold, and whether the deck is read or presented.

Write the deck in the language of the source or of the request.

## 1. Before designing (Should)

1. **Get the argument first.** If the input is raw notes, build it with `structure`: governing thought, 3-5 key lines, support. If the input is a decision memo or update, take its structure.
2. **Write all slide titles as a list and run the headline test** (`structure` section 5) before any layout.
3. **Map the deck:**
   - Slide 1: the governing thought as the title, and beneath it what the reader should do: for leadership, the ask and its deadline; for a team, what changes for them; for a talk, the question and what the audience will take away; for an academic audience, the question and the contribution.
   - One slide per key line.
   - Last slide: for leadership, the decision or ask, what we give up and the revisit criteria; for a team, next steps with owners; for the public, how to start and where to go; for an academic audience, the contributions, the limits and future work.
   - Appendix: basis of estimates, references and detail a skeptic may ask for.

## 2. Must

1. **A title claims no more than the slide proves.** A pilot result stays a pilot result in the title.
2. **Every number keeps its baseline and its kind** (measured, estimate, target, assumption, proposal), with the source or assumption in a one-line footnote on the slide.
3. **Caveats stay beside the number they qualify,** not in the appendix.
4. **Gaps stay visible.** What the source does not give is shown as "To confirm" (Korean: "확인 필요"), never invented.
5. **Slides agree with each other and with any memo from the same source:** the same numbers, dates and people.

## 3. Slide rules (Should)

1. **The title is a full-sentence claim** with a number, or the specific decision, owner or change when the point is not quantitative. "Cost overview" is a topic, not a title.
2. **One message per slide.** If a slide needs two titles, split it.
3. **One piece of evidence per slide:** a chart, a table, a timeline, two or three large figures, or at most three bullets. Never several.
4. **The figure that proves the title is the most prominent thing on the slide**, in the one accent colour.
5. **Choose the visual by the claim,** and use the simplest one that keeps the meaning:

   | The title claims | Use |
   |---|---|
   | A comparison of amounts | Horizontal bars or a comparison table |
   | A change over time | A line or a before -> after pair |
   | Where a problem comes from | A breakdown (stacked bar or ranked list) |
   | How a system is built, now and after | A simplified component diagram, before and after |
   | How work flows | A flow diagram of 3-7 steps |
   | Who owns what | A responsibility matrix |
   | When things happen | A timeline or roadmap |
   | A trade-off or a condition | A scenario table, a two-axis chart, or a small decision tree |

   Values and labels sit on the marks; no legend, no 3D, no pie; one scale per chart; ranges drawn as ranges. Diagrams are inline SVG or HTML boxes, not images.
6. **No decoration:** no stock images, icons, emoji, gradients, section-number badges or slogans.
7. Wording follows `style`.
8. **A deck that is presented** (a talk, a class, a defense) keeps even fewer words on the slide and puts what is said in speaker notes (`<aside class="notes">` per slide, hidden on screen, shown in print).

## 4. Defaults

- 5-8 main slides plus an appendix for a read deck; about one slide per minute for a presented one. More usually means the argument is not yet sharp.
- Titles of at most about 15 words (Korean: about 40 characters).

## 5. Output: one HTML file

Unless the user names another format (PowerPoint, Google Slides, Marp), produce one HTML file that works offline:

- `<section class="slide">` per slide, in a horizontal scroller with `scroll-snap-type: x mandatory`; slides are 16:9 (`aspect-ratio: 16/9`) and type is sized in container units (`cqw`) so the slide scales as a picture.
- Previous and Next buttons, left and right arrow keys, and a slide counter ("3 / 7").
- `@media print`: one slide per landscape page, controls hidden, so "Print -> Save as PDF" gives a handout.
- Below 700px wide, slides stack vertically and type falls back to readable fixed sizes.
- Light and dark from `prefers-color-scheme`. One accent colour, black or white text, one grey. A web font is optional and always has a system fallback.
- No external scripts, images or data. Charts are HTML rows with `%` widths or inline SVG.
- Each slide has a small footer: deck name, slide number, source line.

If the agent has a native slides or artifact format and the user prefers it, use it, and keep every rule in section 2.

## 6. Quality check (silent)

- Read only the titles: is the argument complete, and does slide 1 say what this reader should do?
- Does each slide have exactly one piece of evidence, and does it prove that slide's title?
- Can every number be traced to the source, with its baseline?
- Would the deck still be honest if the appendix were lost?
- Does it work with arrow keys, print one slide per page, and read on a phone?

## 7. Reply

Give the file path and the slide titles as a numbered list. **Open questions** follow, apart from the deck.
