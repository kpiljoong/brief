# 4. leadership-update

- Input: the Q3 results and incidents in the raw notes (A) in [source.md](source.md)
- Format: quarterly update, one page

## Before

The notes: "Q3 done: search moved to the new availability service, p95 2.4 s -> 0.9 s, success 93.1% -> 96.4%, 2 incidents. Still open: waitlist, no monitoring."

The AI draft turned the same quarter into "proactively drove the rebuild of the search pipeline and seamlessly handled a variety of operational challenges". The incidents disappeared.

## After

# Booking platform: Q3 update

## TL;DR

- **Status: At risk.** Search is faster and more bookings go through, but we have no booking-integrity monitoring: a bug double-booked 310 tables and restaurants found it before we did. API fees double in Q1 (estimate) with the chain partnership.
- **Ask: decide on the availability cache (option B) and two engineers before the budget locks the week of Oct 23** (proposed: by Oct 20; separate decision memo)

## Outcomes

| Metric | Before -> now | Target | |
|---|---|---|---|
| Search latency p95 | 2.4 s -> 0.9 s | [TODO] | Better |
| Booking success rate | 93.1% -> 96.4% | 97% | Missed by 0.6 pt |
| Customer-facing incidents | 2 (5-hour outage; 310 double bookings) | No target set | Problem, see below |
| Partner API fees | $96K/month (September) | | Doubles in Q1 (estimate) |

## Evidence

- Search moved to the new availability service in late August. Latency and success rate improved after the move; the notes do not separate its effect from other changes.
- September cache pilot: 71% of searches answered from cache, failed bookings 1.9% vs 2.1% live -> the basis for option B

## Gaps and problems

1. **Double bookings (most serious)**
   - Impact: 310 tables double-booked over a weekend; found 2 days later through restaurant complaints
   - Cause: a timezone bug [TODO: which change], and no integrity monitoring to catch it
   - Action: one engineer is building booking-integrity alerts, due [TODO]
2. **Vendor K outage, August**
   - Impact: online bookings failed for about 600 restaurants for 5 hours
   - Cause: Vendor K's API went down and we have no fallback. Fallback plan [TODO]
3. **Booking success rate below target:** 96.4% against 97%
4. **Waitlist slipped to Q4**

## Next steps (Q4)

| Outcome | Milestone | When |
|---|---|---|
| We find integrity problems before restaurants do | Booking-integrity alerts | [TODO] |
| Chain restaurants take bookings from day one | Chain onboarding (3 engineers) | Before Q1 |
| API fees do not double in Q1 | If B is approved: cache on all non-K vendors | End of December, if possible without the SRE (to confirm) |
| Waitlist ships | Waitlist feature | [TODO] |

## Asks

1. Decide on option B and two engineers before the budget locks the week of Oct 23 (proposed: by Oct 20; see the decision memo)
2. Help confirm the backend engineer's transfer from Payments

---

## Rules applied

- Headlines are outcomes (p95 2.4 s -> 0.9 s), not activity ("drove the rebuild").
- The status comes with its reason: the speed numbers are good, but an incident customers found first and a doubling cost make it At risk, not On track.
- Incidents are described by customer impact: scope, duration and how they were found.
- The missed target stays in the table.
- Targets, causes and dates the notes do not give are left as [TODO]. The incident count has no target in the notes, so it is reported as a problem, not as a missed target.
- The gains are said to follow the move, not to be caused by it: the notes show timing, not cause.
