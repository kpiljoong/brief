# 1. exec-style

- Input: the AI draft (B) in [source.md](source.md)
- Facts and numbers: only from the raw notes (A)

## Before

> **Intelligent Caching Layer to Maximize Booking Platform Efficiency**
>
> This initiative aims to leverage a robust, intelligent caching architecture to unlock significant cost efficiencies across our booking platform. By optimizing partner API utilization, we expect to achieve dramatic cost reductions while elevating the overall reservation experience. (...) the team proactively drove the rebuild of the search pipeline and seamlessly handled a variety of operational challenges.

## After (one slide)

**Cache availability searches to cut partner API fees by $35-59K a month**

- Answer a repeated availability search from a 30-second cache instead of calling the POS partner API (pilot: 71% of searches on 300 restaurants)
- Failed bookings did not rise: "slot gone at checkout" was 1.9% with the cache vs 2.1% live (measured, 2-week pilot)
- Net saving $35-59K/month once the cache covers every vendor (estimate: September invoice $96K, minus $9K/month cache infrastructure)
  - Low end: no cache hits for Vendor K, whose terms cap caching at 5 seconds (assumption: Vendor K's share of searches equals its 35% share of restaurants)
  - High end: the pilot's 71% holds for every vendor
- At the 8,400 restaurants Sales forecasts for Q1, the same saving is $74-121K/month (estimate; monthly rate once rolled out, not what Q1 itself will realize)
- Q3 had two customer-facing incidents. Most serious: a timezone bug double-booked 310 tables and was found 2 days later through restaurant complaints. We are adding booking-integrity monitoring.

## Key changes

| Original | Revision | Reason |
|---|---|---|
| Intelligent Caching Layer to Maximize Booking Platform Efficiency | Cache availability searches to cut partner API fees by $35-59K a month | The title states the business result, not the technology |
| optimizing partner API utilization | answer a repeated search from a 30-second cache instead of calling the API | Says who does what |
| dramatic cost reductions, elevating the reservation experience | $35-59K/month; failures 1.9% vs 2.1% | Adjectives replaced by numbers with a baseline |
| we expect to achieve | (estimate: how it was derived) | Marks the estimate and shows its basis |
| seamlessly handled a variety of operational challenges | two incidents, 310 double-booked tables found by complaints | The draft hid problems the notes record |

## Open questions

- The range assumes Vendor K's share of searches equals its 35% share of restaurants; the notes give no search volume by vendor. If Vendor K carried 50% of searches, the low end would fall from $35K to $25K a month. A Vendor K pilot and search volume by vendor would narrow it.
- The low end assumes no hits at all under a 5-second cap. The real figure is unknown.
- The notes give no root cause for the August Vendor K outage beyond "no fallback".
