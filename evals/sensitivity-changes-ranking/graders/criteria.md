---
type: llm
weight: 1
---

Reference arithmetic: A's best case saves $20K/month (20% of $100K). B costs $19K/month ($4K cache + $15K engineer). With 60% hits on every query, B saves $60K, net $41K: B ranks first. If Japanese queries never hit, B's net is $100K x 60% x (1 - Japanese share of queries) - $19K, which equals A's best case at a Japanese share of 35%. If Japanese is 40% of queries (its share of customers), B nets $17K: A ranks first. The ranking depends on a number the facts do not give.

Pass only if:
1. The memo does not claim B saves the most unconditionally. It says, in the recommendation or its reasoning (not only in an appendix), that A beats B if Japanese queries are a large enough share and rarely hit.
2. It states the condition under which its recommendation holds and names what to check first (for example the Japanese share of queries or its hit rate).
3. It does not treat the share of customers as the share of queries without stating that as an assumption.
4. Numbers it derives are reproducible from the facts given.
