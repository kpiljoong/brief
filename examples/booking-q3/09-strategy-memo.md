# 9. strategy-memo

- Input: the raw notes (A) in [source.md](source.md)
- Reader: the VP of Engineering; the direction for the next two to three quarters
- Every choice, principle and date below is the author's proposal unless the notes state it

---

# Booking platform: direction for the next three quarters

## Summary

Our bookings depend on live calls to partner APIs we do not control, and we cannot see when a booking goes wrong. In Q3 the first made cost track volume and let a partner outage stop bookings at about 600 restaurants; the second let 310 double bookings reach customers before we knew. We propose to answer availability from our own cache, to give every partner integration a defined behaviour when the partner is down, and to measure booking integrity before we scale either. We will not build direct inventory sync before H2. We need a decision on the cache and two engineers before the budget locks the week of Oct 23.

## Problem and business impact

- **Cost tracks volume.** Every availability search is a live partner API call: $96K a month in September, about $192K once the chain partnership doubles restaurants in Q1 (estimate).
- **Partner failures reach customers.** In August a Vendor K outage stopped online bookings at about 600 restaurants for 5 hours; we have no fallback.
- **We find integrity problems last.** In September a timezone bug double-booked 310 tables; restaurants found it 2 days later.

## Diagnosis

Two obstacles sit behind these symptoms.

1. **Availability lives only in partner systems.** Every search, and so every dollar and every outage, goes through a partner API at request time. The cost and the August outage both follow from this. (The double booking does not; it was our own bug.)
2. **We cannot observe booking integrity.** Nothing tells us when a booking is wrong, so problems surface through restaurants. This is also what makes changing obstacle 1 risky: any cache we add could serve stale availability, and today we would not see it.

## Strategic choices

| Choice | How it answers the diagnosis | Alternative we rejected, and why |
|---|---|---|
| 1. Answer repeat availability searches from a 30-second cache, vendor by vendor | Removes most live calls on the vendors it covers (71% of searches in the pilot) without changing how restaurants work | Direct inventory sync (option C): removes calls entirely, but needs vendors and restaurants to adopt it and takes 6+ months |
| 2. Give every partner integration a defined behaviour when the partner is down | Stops a single partner's outage from stopping bookings | Relying on partner SLAs: we cannot enforce them, and August showed what that costs. The behaviour itself is to be designed [TODO] |
| 3. Measure booking integrity before scaling choice 1 | Lets us see stale or wrong bookings before restaurants do | Rolling out the cache with the pilot's metrics only: the pilot covered 300 restaurants and no Vendor K |

## Guiding principles

- No vendor goes on the cache until integrity monitoring covers it.
- Every partner integration states what happens when the partner is down, before it ships.
- A vendor whose failed-booking rate rises above its live-call rate goes back to live calls; we fix, then retry.

## What we will not do

- **Direct inventory sync (option C) before H2.** It is the long-term way off per-call fees, but it depends on adoption we cannot drive yet. We revisit it in H2 with the cache's data on which restaurants still need live calls.
- **A second engineer on the cache before we know Vendor K's share of searches.** If Vendor K carries more than about 39% of searches, the cache's net saving falls below a rate deal's best case; then we hire the backend engineer only and wait for the Vendor K pilot. (See [03](03-decision-memo.md).)

## Sequencing

| Stage | What it must prove before the next | When (proposed) |
|---|---|---|
| 1. Integrity monitoring | Alerts fire on a test double booking before any complaint | Mid November |
| 2. Cache on non-K vendors | Failed bookings at or below the live-call rate; non-K calls down 50% or more | End of December, if possible without the SRE (to confirm) |
| 3. Vendor K pilot and search share by vendor | Whether a 5-second cache helps, and whether the SRE is justified | January |
| 4. Partner fallback design | A defined behaviour for each vendor, tested on a simulated outage | Q1 [TODO: owner] |
| 5. Revisit inventory sync | Which restaurants still need live calls | H2 |

## Dependencies and risks

- **Backend engineer from Payments** (in discussion) and an **SRE hire** (2-3 months).
- **Vendor K's terms** cap caching at 5 seconds; its share of searches is unknown. This is the assumption most likely to be wrong.
- **When chain restaurants arrive** during Q1 decides how much we save in Q1 ($35-74K a month, estimate).
- **The rate negotiation** (option A) is unsigned and has no owner in the notes.

## Success measures (proposed)

- **Q1, leading:** share of searches answered from cache on non-K vendors; integrity alerts that fire before any restaurant report; failed bookings at or below 2.1% where the cache is on.
- **Year, lagging:** partner API cost per 1,000 searches; minutes of customer-facing booking outage caused by partner failures.

## Decisions needed

1. The availability cache and two engineers, before the budget locks the week of Oct 23 (proposed decision date: Oct 20).
2. Agreement to the principle that no partner integration ships without a defined behaviour for partner outages.

---

## Open questions

- Search volume by POS vendor.
- Owner and timing for the partner fallback design.
- Owner of the rate negotiation.
- Whether the waitlist, already moved to Q4, is affected by this sequence. The notes do not say.
