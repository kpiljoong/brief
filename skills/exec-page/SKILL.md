---
name: exec-page
description: Lay out a report, update or memo as a one-page executive brief, delivered as one self-contained HTML file that reads on a phone and prints on one or two pages. Opens with the conclusion, the ask and the key figures, then short sections whose headings state their point. Use for requests like "one-pager", "make this a page I can share", "report page", "summarize this as a brief", "보고서 페이지로 만들어줘", "한 장짜리로 정리해줘", "1-pager", "공유할 보고 페이지".
---

# Executive Page

Goal: a leader who reads only the top screen knows the conclusion, what they must do, and the three or four numbers behind it. Everything below is there for whoever wants to check.

**Read `references/principles.md` first.** Its Must rules (evidence integrity, challenging the recommendation, composition and output) override this file.

Write the page in the language of the source or of the request.

## 1. Before designing (Should)

1. **Get the content first.** A status or quarterly report follows `leadership-update`; a decision follows `decision-memo`; a request for people or budget follows `resource-request`; anything else follows `pyramid-structure`. This skill lays the result out. It does not replace those structures.
2. **Pick the 3-4 key figures** that prove the conclusion. Everything else goes in the sections.

## 2. Page structure (Should)

1. **Top band (first screen):**
   - Headline: the conclusion as one sentence, with a number when the point is quantitative, or the specific decision or responsibility when it is not.
   - Status, if it is an update (On track / At risk / Off track), with its reason in the same line.
   - **The ask:** what the reader must decide or do, and by when. If there is no ask, say "No decision needed".
   - Key figures: 3-4, each as previous -> current, with target or baseline and its kind (measured, estimate).
   - One summary graphic, only if it proves the headline faster than the figures do (for example, metrics against targets as bars).
2. **Sections** with headings that are claims, in the order of the underlying structure. Short paragraphs or at most five bullets each.
3. **Problems are a section of their own**, never folded into "Other". Each with impact, cause, action.
4. **Gaps are marked in place** as "To confirm" (Korean: "확인 필요"). The full list of open questions goes in the reply, not on the page, so the page can be shared as is; add it to the page only when the user wants a draft for review.
5. **Footer:** author or team, date, source, and "draft" if it is one.

## 3. Must

1. **Every material problem is on the page:** anything that affects a decision, customers, delivery confidence, cost or risk. Minor operational detail may move to supporting material, but a problem is never left out because it is unfavourable.
2. **Targets, causes and dates come from the source.** A figure without a stated target is not marked as missed; one without a known cause says so.
3. **Caveats sit next to the number they qualify.**
4. **The page agrees with every other document from the same source.**

## 4. Rules (Should)

1. **Conclusion first.** No background, overview or table of contents at the top.
2. **Each fact once.** A figure in the top band is not repeated in a section; the section explains it.
3. **Tables only for comparison** (metrics against targets, options). Wider tables become rows that stack on a phone.
4. **Misses against stated targets, and incidents, are marked in the accent colour** so they are seen, not softened.
5. **No decoration:** no stock images, icons, emoji, gradients, hero illustrations or slogans.
6. Wording follows `exec-style`.

## 5. Defaults

- A reader finishes in two minutes; detail beyond that goes to a linked appendix or memo.
- 3-4 key figures; tables of four columns or fewer.

## 6. Output: one HTML file

Unless the user names another format (Google Docs, Notion, Markdown, PDF), produce one HTML file that works offline:

- Content column up to about 760px for text; the top band may run full width.
- Readable at 360px wide with no sideways scrolling; tables either fit or stack.
- `@media print`: A4 or Letter, no background colours that waste ink, sections kept from splitting where possible.
- Light and dark from `prefers-color-scheme`. One accent colour for the ask and the misses, black or white text, one grey. A web font is optional and always has a system fallback.
- No external scripts, images or data. Graphics are HTML rows with `%` widths or inline SVG.

If the agent has a native document or artifact format and the user prefers it, use it, and keep every rule in sections 2-4.

## 7. Quality check (silent)

- Covering everything below the top band: does the reader know the conclusion, the ask and the evidence?
- Is every material problem on the page, and was anything left out only because it looks bad?
- Is any number shown twice?
- Does it read at 360px and print cleanly?

## 8. Reply

Give the file path, the headline and the ask in two lines. **Open questions** follow, apart from the page.
