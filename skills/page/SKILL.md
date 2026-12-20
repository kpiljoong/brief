---
name: page
description: Lay out a report, update, memo, explainer or summary as one page for its reader - a one-page brief for leadership, an explainer or onboarding page for a team, a project or results page for the public, a research summary for an academic audience - delivered as one self-contained HTML file that reads on a phone and prints on one or two pages. Opens with the point, what the reader should do and the evidence, then short sections whose headings state their point. Use for requests like "one-pager", "make this a page I can share", "report page", "explainer page for the team", "summarize this as a brief", "보고서 페이지로 만들어줘", "한 장짜리로 정리해줘", "1-pager", "공유할 페이지", "팀 소개 페이지".
---

# Page

Goal: a reader who reads only the top screen knows the point, what they should do, and the evidence behind it. Everything below is there for whoever wants to check or learn more.

**Read `references/principles.md` first.** Its Must rules (evidence integrity, challenging the recommendation, composition and output, one reader) override this file.

**Know the reader** (`references/readers.md`): its "Open with" and "Page and deck" lines decide what goes in the top band.

Write the page in the language of the source or of the request.

## 1. Before designing (Should)

1. **Get the content first.** For leadership, a status or quarterly report follows `leadership-update`, a decision follows `decision-memo`, a request for people or budget follows `resource-request`; anything else, for any reader, follows `structure`. This skill lays the result out. It does not replace those structures.
2. **Pick the evidence for the top band:** 3-4 key figures when the point is quantitative, or one diagram or worked example when the point is how something works. Everything else goes in the sections.

## 2. Page structure (Should)

1. **Top band (first screen):**
   - Headline: the point as one sentence, with a number when the point is quantitative, or the specific decision, change or result when it is not.
   - Status, if it is an update (On track / At risk / Off track), with its reason in the same line.
   - **What the reader should do:** for leadership, the ask and its deadline, or "No decision needed"; for a team, the one action or change in their work; for the public, how to try it or where to start; for an academic audience, the contribution and where the full work is.
   - The evidence: key figures, each as previous -> current with target or baseline and its kind (measured, estimate); or one diagram or worked example that shows how it works.
   - One summary graphic, only if it proves the headline faster than the figures or the text do.
2. **Sections** with headings that are claims, in the order of the underlying structure. Short paragraphs or at most five bullets each.
3. **Problems are a section of their own**, never folded into "Other". Each with impact, cause, action.
4. **Gaps are marked in place** as "To confirm" (Korean: "확인 필요"). The full list of open questions goes in the reply, not on the page, so the page can be shared as is; add it to the page only when the user wants a draft for review.
5. **Footer:** author or team, date, source, and "draft" if it is one.

## 3. Must

1. **Every material problem or limit is on the page:** anything that affects the reader's decision, work or use: customers, delivery, cost, risk, known limits. Minor operational detail may move to supporting material, but a problem is never left out because it is unfavourable.
2. **Targets, causes and dates come from the source.** A figure without a stated target is not marked as missed; one without a known cause says so.
3. **Caveats sit next to the number they qualify.**
4. **The page agrees with every other document from the same source.**

## 4. Rules (Should)

1. **The point first.** No background, overview or table of contents at the top.
2. **Each fact once.** A figure in the top band is not repeated in a section; the section explains it.
3. **Tables only for comparison** (metrics against targets, options). Wider tables become rows that stack on a phone.
4. **Misses against stated targets, incidents and limits are marked in the accent colour** so they are seen, not softened.
5. **No decoration:** no stock images, icons, emoji, gradients, hero illustrations or slogans.
6. Wording follows `style`.

## 5. Defaults

- A reader finishes the page in two minutes (leadership) to five (a team, the public, an academic audience); detail beyond that goes to a linked document.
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

- Covering everything below the top band: does this reader know the point, what to do and the evidence?
- Is every material problem on the page, and was anything left out only because it looks bad?
- Is any number shown twice?
- Does it read at 360px and print cleanly?

## 8. Reply

Give the file path, the reader, the headline and what the reader should do in three lines. **Open questions** follow, apart from the page.
