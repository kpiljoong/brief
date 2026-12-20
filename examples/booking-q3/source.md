# Source: restaurant booking platform, Q3 notes

Every skill in this folder takes this file as its only input. All names and numbers are made up.

## A. The team lead's raw notes

- Booking platform team, 7 engineers. We run table search and reservations for 4,200 restaurants.
- Every availability search calls the restaurant's POS partner API live. About 48M calls a month, September invoice $96K.
- Sales: the chain partnership is signed, restaurants go to about 8,400 in Q1. Same design means about $192K/month.
- September pilot: 30-second availability cache on 300 restaurants for 2 weeks. 71% of searches answered from cache.
  - "Slot gone at checkout" failures were 1.9% with the cache vs 2.1% live (live calls time out more often).
  - Vendor K restaurants (35% of all) were not in the pilot. Their terms cap caching at 5 seconds, so the hit rate there could be much lower.
- Cache infrastructure about $9K/month (SRE estimate), about $15K/month at Q1 volume.
- Options we looked at:
  - A) Keep the design, negotiate API rates (vendor floated up to 20%, nothing signed)
  - B) Availability cache, rolled out POS vendor by vendor. 2 people x 3 months for all vendors.
  - C) Direct inventory sync: restaurants push availability to us by webhook. 2 hires + about $12K/month infra, 6+ months, needs vendors and restaurants to adopt it, unproven.
- B needs 1 backend engineer + 1 SRE. The team is full:
  - on-call and partner support 2, chain onboarding 3, waitlist feature 1, monitoring 1
  - backend: transfer from the Payments team being discussed (likely). SRE: external hire, usually 2-3 months.
  - assume $180K/year per person, loaded.
- Q3 done:
  - search moved to the new availability service (shipped late August)
  - search latency p95 2.4 s -> 0.9 s
  - booking success rate 93.1% -> 96.4% (target 97%)
  - incidents: August, Vendor K API outage, 5 hours, online bookings failed for about 600 restaurants (no fallback). September, timezone bug double-booked 310 tables over a weekend, found 2 days later through restaurant complaints.
- Still open: waitlist feature slipped to Q4. No booking-integrity monitoring (why the September bug took 2 days to find).
- Budget locks the week of Oct 23. Need B and the headcount decided before that.

## B. A first draft written with AI (to be edited)

> **Intelligent Caching Layer to Maximize Booking Platform Efficiency**
>
> This initiative aims to leverage a robust, intelligent caching architecture to unlock significant cost efficiencies across our booking platform. By optimizing partner API utilization, we expect to achieve dramatic cost reductions while elevating the overall reservation experience. Furthermore, it will lay a scalable foundation that positions us strongly for future growth. It's worth noting that this quarter the team proactively drove the rebuild of the search pipeline and seamlessly handled a variety of operational challenges.
