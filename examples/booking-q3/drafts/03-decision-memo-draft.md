# Draft: decision memo, first version

- The first draft of [03-decision-memo.md](../03-decision-memo.md), kept as the input to [08-executive-review.md](../08-executive-review.md). It has the errors the review finds; do not copy from it.
- Source: [source.md](../source.md)


# Decision: availability cache (option B) and two engineers

## 1. Decision required

Decide by Friday, Oct 20 whether to roll out the availability cache (option B) and approve two engineers for it. If it misses the budget lock the week of Oct 23, it cannot be live before the chain partnership doubles our restaurants in Q1, and Q1 partner API fees run $220-360K higher (estimate).

## 2. Recommendation

**Approve option B, and keep negotiating rates (option A) alongside it.**

- Cuts partner API calls by 46-71% without more failed bookings (estimate from the pilot)
- Rolls out one POS vendor at a time; any vendor can go back to live calls
- The two engineers ($30K/month) are paid back by the saving on vendors other than K alone

## 3. Background

Every availability search calls the restaurant's POS partner API live, at $96K a month (September invoice). The chain partnership takes us from 4,200 to 8,400 restaurants in Q1, which doubles that to $192K. In September a 30-second cache answered 71% of searches on 300 restaurants without raising failed bookings.

## 4. Options (Q1 volume, per month)

| | A. Keep design, negotiate rates | B. Availability cache (recommended) | C. Direct inventory sync |
|---|---|---|---|
| What | Lower the API rate, change nothing else | Serve repeat searches from a 30-second cache, call the API on a miss | Restaurants push availability to us by webhook |
| Added cost | None | $30K people | $30K people + $12K infra = $42K |
| Saving | Up to $38K (20% cut, unsigned) | $74-121K, after cache infra (estimate) | Unproven |
| Time to effect | When signed | Non-K vendors end of Dec, all vendors end of Mar | 6+ months, Q2 at the earliest |
| Largest risk | Rate cut not agreed; fees still grow with volume | Vendor K hit rate unknown | Needs vendors and restaurants to adopt it |
| Reversibility | High | High (per vendor, back to live calls) | Low (hires, integrations) |
| Why someone would pick it | No people needed, immediate | Proven in a pilot, largest net saving | Removes per-call fees for good |

## 5. Why B

- **It saves the most.** After its people cost, B saves $44-91K a month in Q1, more than A's best case of $38K.
- **It is the only structural change that lands before Q1.** C pays off in Q2 at the earliest and has not been tested.
- **It works with A.** A lower rate also applies to the calls the cache still makes.
- **What we give up:** a faster path off per-call fees through C, and $360K a year in salaries. We propose revisiting C in H2, once B's data shows which restaurants still need live calls.

## 6. Risks

| Risk | How we would notice | Response |
|---|---|---|
| Low hit rate for Vendor K | Vendor K pilot in January | Even with no K hits, B saves $44K/month net |
| Stale cache causes failed bookings | Daily "slot gone at checkout" rate per vendor (needs integrity monitoring first) | That vendor goes back to live calls |
| SRE hire runs late | Hiring status end of November | Non-K rollout continues with the transferred engineer; only Vendor K waits |

## 7. Revisit criteria

- "Slot gone at checkout" above **2.1% for two weeks** for a vendor -> that vendor back to live calls, then decide whether to retry
- Non-K API calls **down less than 50%** by end of December (pilot 71%) -> stop the rollout and revisit
- Sales cuts the Q1 forecast to **1.3x or less** -> revisit the headcount

## 8. Plan

| When | Milestone | Owner |
|---|---|---|
| Early Nov | Backend engineer joins from Payments; SRE hiring opens | [TODO] |
| Mid Nov | Booking-integrity monitoring live (needed to measure the revisit criteria) | Monitoring engineer |
| End Nov | Cache on half of the non-K vendors | [TODO] |
| End Dec | Cache on all non-K vendors, before Q1 volume | [TODO] |
| Jan | SRE joins; Vendor K pilot under the 5-second cap | [TODO] |
| End Mar | Cache on all vendors | [TODO] |

---

## Open questions

- Does the VP decide alone, or does Finance need to sign off? Does Oct 20 fit the budget calendar?
- When will the Payments transfer be confirmed?
- Who owns the rate negotiation, and where does it stand?
- Milestone dates are worked back from the notes' "2 people x 3 months".
- Can the non-K rollout go ahead without the SRE?

## Basis of estimates

- API price: $96K / 48M calls = $0.002 per call, unchanged in Q1
- Hit rate, low end: 65% non-K share x 71% = 46%, no hits for Vendor K. High end: 71% for all vendors.
- B in Q1, low end: $192K x (1 - 0.46) + $15K cache = $118K. High end: $192K x (1 - 0.71) + $15K = $71K
- Saving: $192K - $118K = $74K; $192K - $71K = $121K
- People: 2 x $180K / 12 = $30K per month
- Cost of slipping to Q2: $74-121K x 3 months = $220-360K
