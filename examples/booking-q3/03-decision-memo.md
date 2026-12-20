# 3. decision-memo

- Input: the raw notes (A) in [source.md](source.md)
- Reader: the VP of Engineering, who decides

---

# Decision: availability cache (option B) and two engineers

## 1. Decision required

Decide whether to roll out the availability cache (option B) and approve two engineers for it. The budget locks the week of Oct 23; we propose deciding by Friday, Oct 20. If it misses the budget, the cache cannot be live in Q1 and we forgo $110-220K of Q1 fee savings (estimate; the range depends on when chain restaurants arrive).

## 2. Recommendation

**Approve option B, keep negotiating rates (option A) alongside it, and confirm search volume by vendor before the SRE offer goes out.**

- Once on every vendor, cuts partner API calls by 46-71% without more failed bookings (estimate from the pilot)
- Rolls out one POS vendor at a time; any vendor can go back to live calls
- At Q1 volume, the saving on vendors other than K pays for the two engineers ($30K/month), as long as Vendor K carries under about 39% of searches

## 3. Background

Every availability search calls the restaurant's POS partner API live, at $96K a month (September invoice). The chain partnership takes us from 4,200 to 8,400 restaurants in Q1, which doubles that to $192K. In September a 30-second cache answered 71% of searches on 300 restaurants without raising failed bookings.

## 4. Options (Q1 volume, per month)

| | A. Keep design, negotiate rates | B. Availability cache (recommended) | C. Direct inventory sync |
|---|---|---|---|
| What | Lower the API rate, change nothing else | Serve repeat searches from a 30-second cache, call the API on a miss | Restaurants push availability to us by webhook |
| Added cost | None | $30K people | $30K people + $12K infra = $42K |
| Saving, run-rate | Up to $38K (20% cut, unsigned) | $74-121K once on every vendor, after cache infra (estimate) | Unproven |
| Time to effect | When signed | Non-K vendors end of Dec, all vendors end of Mar | 6+ months, Q2 at the earliest |
| Largest risk | Rate cut not agreed; fees still grow with volume | Vendor K hit rate unknown | Needs vendors and restaurants to adopt it |
| Reversibility | High | High (per vendor, back to live calls) | Low (hires, integrations) |
| Why someone would pick it | No people needed, immediate; beats B's net if Vendor K is over ~39% of searches | Proven in a pilot, largest net saving in the base case | Removes per-call fees for good |

## 5. Why B

- **It saves the most in the base case, but not in every case.** After its people cost, B saves $44-91K a month at full rollout, more than A's best case of $38K. If Vendor K carries more than about 39% of searches and the cache gets no hits there, B's net saving falls below A's best case (at 50%: $23K). We do not know Vendor K's share of searches; the notes give its share of restaurants (35%). **Check it before the SRE offer goes out:** if it is above 39%, hire the backend engineer only and revisit the SRE after the Vendor K pilot.
- **It is the only structural change that pays off in Q1.** C pays off in Q2 at the earliest and has not been tested.
- **It works with A.** A lower rate also applies to the calls the cache still makes.
- **What we give up:** a faster path off per-call fees through C, and $360K a year in salaries. We propose revisiting C in H2, once B's data shows which restaurants still need live calls.

## 6. Risks

| Risk | How we would notice | Response |
|---|---|---|
| Low hit rate for Vendor K | Vendor K pilot in January | Even with no K hits, B saves $44K/month net (if K is 35% of searches; $23K if 50%) |
| Stale cache causes failed bookings | Daily "slot gone at checkout" rate per vendor (needs integrity monitoring first) | That vendor goes back to live calls |
| SRE hire runs late | Hiring status end of November | Non-K rollout continues with the transferred engineer; only Vendor K waits |

## 7. Revisit criteria (proposed thresholds)

- "Slot gone at checkout" above **2.1% for two weeks** for a vendor -> that vendor back to live calls, then decide whether to retry
- Non-K API calls **down less than 50%** by end of December (pilot 71%) -> stop the rollout and revisit
- Sales cuts the Q1 forecast to **1.3x or less** -> revisit the headcount

## 8. Plan (proposed dates, worked back from 2 people x 3 months)

| When | Milestone | Owner |
|---|---|---|
| Early Nov | Backend engineer joins from Payments (transfer in discussion); SRE hiring opens | [TODO] |
| Mid Nov | Booking-integrity monitoring live (needed to measure the revisit criteria) | Monitoring engineer |
| End Nov | Cache on half of the non-K vendors | [TODO] |
| End Dec | Cache on all non-K vendors, if the rollout can proceed without the SRE (to confirm) | [TODO] |
| Jan | SRE joins; Vendor K pilot under the 5-second cap | [TODO] |
| End Mar | Cache on all vendors | [TODO] |

---

## Open questions

- Does the VP decide alone, or does Finance need to sign off? Does the proposed Oct 20 decision date fit the budget calendar?
- When will chain restaurants actually go live during Q1? Realized Q1 savings depend on it.
- When will the Payments transfer be confirmed?
- Who owns the rate negotiation, and where does it stand?
- Search volume by POS vendor: every estimate assumes Vendor K's share of searches equals its 35% share of restaurants.
- Can the non-K rollout go ahead without the SRE?

## Basis of estimates

- API price: $96K / 48M calls = $0.002 per call, unchanged in Q1
- Hit rate, low end: 65% non-K share x 71% = 46%, no hits for Vendor K. High end: 71% for all vendors.
- Assumption: Vendor K's share of searches equals its 35% share of restaurants. The notes give no search volume by vendor. If Vendor K carried 50% of searches, the low-end hit rate would be 36% and the Q1 saving $53K a month ($23K after people).
- B in Q1, low end: $192K x (1 - 0.46) + $15K cache = $118K. High end: $192K x (1 - 0.71) + $15K = $71K
- Saving: $192K - $118K = $74K; $192K - $71K = $121K
- People: 2 x $180K / 12 = $30K per month
- Run-rate vs Q1: the $74-121K range is the monthly saving once every vendor is on the cache. In Q1 only non-K vendors are (Vendor K not before end of March), so Q1 realizes the low-end case: $74K a month if all 8,400 restaurants are live on Jan 1, $35K a month if none of the chain restaurants arrive in Q1 ($96K x 46% - $9K).
- Q1 savings forgone if B slips to Q2: $35-74K x 3 months = $110-220K (the salaries not paid in Q1, $90K, would partly offset it)
- Ranking break-even: B's net equals A's best case ($38K) when $192K x 71% x (1 - K share) - $15K - $30K = $38K, at a Vendor K share of searches of about 39%
