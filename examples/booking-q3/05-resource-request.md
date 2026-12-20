# 5. resource-request

- Input: the staffing and cost notes in the raw notes (A) in [source.md](source.md)
- Reader: the VP of Engineering and Finance, attached to the budget review

## Before

The notes: "B needs 1 backend engineer + 1 SRE. The team is full."

"The team is full" is not evidence. The approver's first question is "can't the current team do it?"

## After

# Headcount: two engineers for the availability cache

## 0. Summary

To roll out the availability cache (option B), we ask for **one backend engineer (transfer from Payments, in discussion, from November) and one SRE (external hire, from January)**. Together they cost $360K a year. Once the cache covers every vendor at Q1 volume, it cuts partner API fees by $74-121K a month (estimate); in Q1 itself, with Vendor K not yet covered, the saving is $35-74K a month depending on when chain restaurants arrive.

## 1. Resource gap

**The team of 7 today**

| People | Work | Can it move? |
|---|---|---|
| 2 | On-call and partner support | No, in the team's judgement: the minimum after two Q3 incidents |
| 3 | Chain onboarding | Yes, but chain restaurants would launch late |
| 1 | Waitlist feature | Yes, but it has already slipped once |
| 1 | Booking-integrity monitoring | No: prevents a repeat of the double bookings, and the cache's safety net depends on it |

**New work:** cache rollout for all vendors, about 2 people x 3 months (team estimate)

**Internal options checked**

| Option | Result |
|---|---|
| Move 2 from chain onboarding | Chain launch slips about 3 months, as the partnership starts (estimate: the cache work is 2 people x 3 months) |
| Move the waitlist engineer | Waitlist slips a second time, and one person is not enough |
| Transfer from Payments | Covers the backend role (in discussion, likely) |
| SRE from inside | No SRE with spare capacity in nearby teams [TODO: confirm] -> hire |
| Contractor | Needs production access and partner API knowledge; a poor fit for 3 months (judgement) |

## 2. Roles

| Role | Work | Skills | Start | Path |
|---|---|---|---|---|
| Backend engineer | Cache in the search path, per-vendor rollout and rollback | High-traffic services | Early Nov | Transfer from Payments |
| SRE | Cache infrastructure, capacity for Q1, freshness alerts | Caching at scale, observability | Jan (hire takes 2-3 months) | External hire |

## 3. Deliverables

| When | Deliverable |
|---|---|
| End Nov | Cache on the largest non-K vendor; hit rate and failed bookings measured daily |
| End Dec | Cache on all non-K vendors, if the rollout can proceed without the SRE (to confirm) |
| Jan | Vendor K pilot under its 5-second cap |
| End Mar | Cache on all vendors |

## 4. Impact (per month, estimate)

Monthly run-rate once the cache covers every vendor:

| | Today (4,200 restaurants) | Q1 (8,400 restaurants) |
|---|---|---|
| Partner API fees, current design | $96K | $192K |
| With option B (API + cache) | $37-61K | $71-118K |
| Saving | $35-59K | $74-121K |
| Two engineers | $30K | $30K |
| **Net saving** | **$5-29K** | **$44-91K** |

- **Realized in Q1:** only non-K vendors are on the cache (Vendor K not before end of March), so Q1 saves $35-74K a month: $35K if no chain restaurants arrive in Q1, $74K if all 8,400 are live on Jan 1. After salaries, $5-44K a month.
- **Payback:** before Q1 we pay only the backend engineer, $30K for November and December. In Q1 the net saving is $5K a month before the chain restaurants arrive and $44K after, so the $30K is recovered in January if they are live on Jan 1, and within Q1 as long as they arrive by about mid-March. If none arrive in Q1, Q1 nets only $15K and the $30K is not recovered within the quarter (estimate). Hiring cost is not included (see open questions).
- **Assumptions:** API price stays at $0.002 per call; $180K per person per year, loaded; low end has no cache hits for Vendor K, high end 71% for every vendor; Vendor K's share of searches equals its 35% share of restaurants (if it were 50%, the Q1 low-end saving would be $53K, or $23K net)

## 5. Ask, and if declined

**Ask:** approve two engineers before the budget locks the week of Oct 23 (proposed decision date: Oct 20)

| Scenario | Result |
|---|---|
| Approve both (ideal) | Non-K live end of December if the backend engineer can do it without the SRE (to confirm), all vendors end of March; Q1 net saving $5-44K/month, $44-91K/month at full rollout |
| Backend transfer only (minimum) | Non-K vendors only; saving stays at the low end [TODO: can the rollout run without an SRE?] |
| Decline, use the current team | Chain onboarding slips about 3 months (estimate) |
| Decline, push B to Q2 | $110-220K of Q1 fee savings forgone, partly offset by $90K of salaries not paid |

## 6. Success measures (proposed, end of March)

- Partner API calls down at least 46% (the low end)
- "Slot gone at checkout" at or below 2.1% where the cache is on
- Q1 API and cache cost at or below $118K a month (current design: $192K)
- No integrity incident found by a restaurant before our alerts

---

## Open questions

- When will the Payments transfer be confirmed, and what does Payments lose?
- Is there really no SRE capacity in nearby teams?
- Should hiring cost and the onboarding period be in the payback?
- The chain-launch delay of about 3 months is inferred from "2 people x 3 months" in the notes.
- Search volume by POS vendor, to replace the assumption that Vendor K's share of searches equals its share of restaurants. Above about 39%, the SRE's half of this request is hard to justify until the Vendor K pilot.
- When chain restaurants go live during Q1.
