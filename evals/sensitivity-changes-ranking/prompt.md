---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

Write a decision memo recommending an option. Use the Brief skills.

Facts (made-up, document search product):
- Today: every query calls an external embedding API, $100K/month.
- Option A: negotiate a volume discount. Vendor said "up to 20%", nothing signed. No people needed.
- Option B: cache embeddings for repeated queries. Pilot on the English corpus: 60% of queries hit the cache. Cache costs $4K/month. Needs one engineer at $15K/month.
- Japanese corpus was not in the pilot; it is 40% of customers. Its query repetition is unknown.
- Options can be combined.
