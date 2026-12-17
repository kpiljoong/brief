# 2. pyramid-structure

- Input: the raw notes (A) in [source.md](source.md), written in the order things happened
- Goal: the argument for a leadership review and its slides

## Before: the order of the notes

Team -> current cost -> chain partnership -> pilot -> cache cost -> options A, B, C -> staffing -> Q3 results -> incidents -> open items -> budget date

The ask (what leadership must decide) is on the last line.

## After

### 1. Governing thought

> Approve the availability cache (option B) and two engineers before the budget locks the week of Oct 23. In the pilot it kept booking failures flat, and it cuts partner API fees by $74-121K a month once it covers every vendor at Q1 volume. The case holds if Vendor K carries under about 39% of searches.

### 2. SCQA (in A -> S -> C order)

- **Answer:** the governing thought above
- **Situation:** every availability search calls the restaurant's POS partner API live, at $96K a month.
- **Complication:** the chain partnership doubles restaurants in Q1, and API fees with them, to $192K a month. The team is fully assigned to on-call, chain onboarding, the waitlist and monitoring.
- (Question: how do we stop fees doubling without hurting bookings, and what does it take?)

### 3. Pyramid

```
GT: approve B + 2 engineers -> API fees down $74-121K/month at full rollout (if Vendor K < ~39% of searches)
│
├── KL1. On the current design, API fees double to $192K/month in Q1
│   ├── Every search is a live call (48M/month, $0.002 each)
│   └── Chain partnership: 4,200 -> 8,400 restaurants
│
├── KL2. In a 300-restaurant pilot, a 30-second cache answered 71% of searches without more failed bookings
│   ├── Pilot: 300 restaurants, 2 weeks, 71% hit rate
│   ├── "Slot gone at checkout" 1.9% vs 2.1% live
│   └── Not tested: Vendor K (35% of restaurants; share of searches unknown), which caps caching at 5 seconds
│
├── KL3. B saves the most of the three options unless Vendor K carries over ~39% of searches, and can be undone vendor by vendor
│   ├── A (rate deal): at most $38K/month, unsigned, can run alongside B
│   ├── B (cache): $44-91K/month net at full rollout; $23K if Vendor K is 50% of searches and never hits
│   └── C (inventory sync): $42K/month fixed cost, 6+ months, needs adoption, unproven
│
└── KL4. A backend engineer from November can put B on non-K vendors by end of December, if that can proceed without the SRE (to confirm); the SRE, from January, is needed for Vendor K
    ├── Team of 7: on-call 2, chain onboarding 3, waitlist 1, monitoring 1
    ├── Backend from Payments (likely), SRE hired externally (2-3 months)
    └── Slipping to Q2 forgoes $110-220K of Q1 fee savings (estimate; depends on when chain restaurants arrive)
```

**Shape:** sequential (why now -> does it work -> why this option -> what it takes), so the key lines are different kinds on purpose; each follows from the one before. Q3 results and incidents do not support this decision, so they go to a separate update (see [04](04-leadership-update.md)).

### 4. Headline test

> Approve option B and two engineers before the budget locks the week of Oct 23. On the current design, API fees double to $192K/month in Q1. In a pilot, a 30-second cache answered 71% of searches without more failed bookings. B saves the most of the three options unless Vendor K carries over about 39% of searches, and can be undone vendor by vendor. A backend engineer from November can put it on non-K vendors by end of December, if that can proceed without the SRE (to confirm); the SRE, from January, is needed for Vendor K.

- The titles alone carry the conclusion and the reasons: **pass**
- Removing any key line breaks the argument (without KL2, "does it work?" is open; without KL4, "why headcount?"): **pass**
- Every title has a number or a concrete object: **pass**

### 5. Slide order (5 slides and an appendix)

| # | Slide title (the headline) |
|---|---|
| 1 | Approving option B and two engineers cuts API fees by $74-121K a month at full rollout |
| 2 | On the current design, API fees double from $96K to $192K a month in Q1 |
| 3 | In a 300-restaurant pilot, a 30-second cache answered 71% of searches without more failed bookings |
| 4 | B saves the most of three options unless Vendor K carries over ~39% of searches |
| 5 | A backend engineer from November can put B on non-K vendors by end of December; the SRE in January is needed for Vendor K |
| Appendix | Basis of estimates, pilot detail, rollout by vendor |
