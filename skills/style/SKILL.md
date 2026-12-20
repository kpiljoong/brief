---
name: style
description: Edit Korean or English writing into plain, specific prose for its reader - leadership, a team, the public or an academic audience. Strips abstract wording and AI-sounding phrasing so each sentence says what happens, by how much, and why, without overstating the evidence. Use for reports, docs, READMEs, blog posts, papers, slide copy, updates and emails, for requests like "tighten this", "remove the AI tone", "make this exec-ready", "make this clearer for the team", "문체 다듬어줘", "AI 같은 표현 빼줘", "경영진 보고용으로 바꿔줘", "블로그 글 다듬어줘", and as the wording rules of every other Brief skill.
---

# Style

Goal: the reader can tell from a sentence **what happens, by how much, and why**, and the sentence claims no more than the evidence supports.

**Read `references/principles.md` first.** Its Must rules (evidence integrity, composition and output, one reader) override this file. When another skill uses style, only sections 1-4 apply; that skill decides the output.

**Know the reader** (`references/readers.md`). The rules below hold for every reader; the reader sets the register: plain business prose for leadership and a team, plain and friendly with every term defined for the public, formal and exactly scoped for an academic audience.

Write in the language of the source text. Korean examples show patterns specific to Korean writing; keep them in Korean when applying them.

## 1. Must

1. **Editing never adds or strengthens a claim.** A clearer sentence keeps the original's facts, uncertainty and scope. Never invent numbers or effects the source does not support: leave `[TODO: what is missing]` (Korean `[확인 필요: ...]`).
2. **Facts, estimates, targets, assumptions and proposals stay distinguishable.** When the kind is not obvious, tag it: `(measured)`, `(estimate)`, `(target)`, `(assumption: ...)`, `(proposed)`. Korean: `(실측)`, `(추정)`, `(목표)`, `(가정: ...)`, `(제안)`.
3. **Problems stay visible.** Incidents, delays and misses are stated as facts with cause and action, never covered by "handled smoothly" ("원활하게 대응").

## 2. Should

1. **Name the object, the change and the size instead of abstract nouns.** Not "efficiency", but what was cut and by how much.
2. **Give performance and comparison figures a baseline:** a period, a comparison or a source. ("$96K/month, September invoice", "월 9,600만 원(9월 청구액 기준)") Plain counts, dates and amounts that compare nothing do not need one.
3. **Tie technical terms to what they mean for this reader:** cost, risk or delivery for leadership; what changes in their work for a team; what the reader can do with it for the public; what it shows for an academic audience. Define a term the reader may not know the first time it appears.
4. **One message per sentence.**
5. **Ask "so what?" of every sentence and paragraph.** If the answer is missing, add it or cut the sentence.
6. **Keep sentence endings consistent within a document (Korean).** Body text uses one register: "~합니다" or "~함/~임" for reports, "~합니다" or "~해요" for public writing, "~이다" for academic writing; never mixed. Slide bullets may end in nouns but keep the verb visible ("조회 결과를 30초간 캐시" is good, "조회 성능 최적화" is not).
7. **Punctuation:** no middle dots (·) and no em dashes. Commas for lists, `->` for flow or change of state, parentheses, a colon or a separate sentence for asides.

## 3. Natural Korean writing (Should)

Sentences can avoid every banned word and still read wrong. The usual causes are verbs and structures that practitioners do not use.

- Use the verbs a practitioner in the domain would say to this reader.
- Do not personify systems, processes, metrics or rules ("캐시가 비용을 지켜 줍니다").
- Avoid translated metaphors and slogan-like headlines.
- Prefer established domain terms to invented phrases; never trade a precise technical term for a vague business one.

Each rewrite uses only the facts in the middle column. A concrete sentence needs a fact; when the source has none, keep the meaning and leave `[확인 필요: ...]` rather than supplying one.

| Avoid | Facts in the source | Write instead |
|---|---|---|
| 검색 성능을 고도화했습니다 | p95 2.4초 -> 0.9초 | 검색 응답 시간(p95)을 2.4초에서 0.9초로 줄였습니다 |
| 캐시가 비용을 지켜 줍니다 | 파일럿에서 검색의 71%를 캐시가 응답 | 파일럿에서 검색의 71%를 캐시로 처리해 외부 API 호출을 줄였습니다 |
| 장애가 고객에게 새어 나갑니다 | 이중 예약 310건, 식당 신고로 2일 뒤 발견 | 이중 예약 310건이 고객에게 노출됐고, 식당 신고로 2일 뒤에 알았습니다 |
| 예약 품질을 끌어올리는 구조를 만듭니다 | 예약 무결성 모니터링을 구축 중 | 이중 예약을 식당 신고보다 먼저 감지하도록 예약 무결성 모니터링을 구축합니다 |
| 다음 단계로 넘어갑니다 | 확대 여부는 파일럿 결과로 결정 | 파일럿 결과를 확인한 뒤 확대 여부를 결정합니다 |

## 4. Patterns to replace (Should)

| Avoid | Write instead |
|---|---|
| 효율성 극대화, 최적화 (maximize efficiency, optimize) | What was reduced or increased, and by how much |
| 운영 체계 고도화 (advance the operating model) | What specifically changes |
| 전략적 기반 마련, 경쟁력 제고 (lay a strategic foundation) | The capability gained or the expected effect |
| 업무를 진행했습니다 (we worked on X) | What was finished and what remains |
| 긍정적인 효과가 기대됩니다 (positive effects expected) | The expected figure and how it was derived |
| 획기적, 혁신적, 다양한, 적극적으로, 원활하게 | Delete, or replace with a supported fact |
| "~를 통한 ~의 ~화" noun chains | A sentence with a subject and a verb |
| "~할 수 있을 것으로 기대됩니다" | "~합니다 (추정 근거: ...)" or "목표: ..." |

**In English, avoid:** leverage, synergy, robust, seamless, unlock, holistic, cutting-edge, "drive value", "It's worth noting that", "In today's fast-paced environment", "This initiative aims to". Use a subject, a verb and a number instead.

**Untangling a noun chain (Korean):**

- Original: "캐시 계층 도입을 통한 외부 API 호출 최적화로 비용 효율적인 예약 운영 체계 구축"
- Who does what: 30초 안에 다시 들어온 예약 가능 시간 조회는 외부 API를 부르지 않고 캐시에서 답한다.
- How much: 파일럿에서 검색의 71%를 캐시로 처리했다(실측, 식당 300곳).
- So what: 월 API 비용이 9,600만 원에서 3,700만-6,100만 원으로 줄어든다(추정, 캐시 운영비 포함).

## 5. Defaults

- About 60 Korean characters or 25 English words per sentence.
- Up to 5 rows in the key-changes table.

## 6. Output, when style is the primary skill

1. **Revised text**
2. **Key changes:** original, revision and reason
3. **Open questions:** numbers or facts the author must supply
