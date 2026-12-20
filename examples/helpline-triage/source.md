# Notes: Triage agent and its eval harness, Helpline team (fictional)

Internal notes from the team that built an AI agent which triages incoming support tickets. Everything here is made up.

## What it does
- Reads each new support ticket (email or web form), assigns one of 14 queues (billing, login, shipping, ...) and a priority (P1-P4), and drafts a first reply for the human agent. It never sends a reply by itself.
- Built on a hosted LLM with tool calls: `lookup_order(order_id)`, `lookup_account(email)`, `search_kb(query)` (knowledge base, 1,900 articles).
- Runs as a worker on the ticket queue; each ticket takes 6-9 s; cost about $0.011 per ticket (Oct average).
- Code: `services/triage/` (worker), `evals/harness/` (eval harness), `evals/sets/` (labelled sets). Config in `services/triage/config.yaml` (model name, temperature 0.2, max 4 tool calls).

## How it was evaluated
- Labelled set: 1,200 past tickets, queue and priority labelled by two senior support agents independently; they agreed on queue for 91% and on priority for 78% (Cohen's kappa 0.71 for priority). Disagreements settled by a third agent.
- Harness replays each ticket with tools stubbed from recorded responses (so results are repeatable), compares queue and priority to labels, and has a second LLM grade the draft reply against a 5-point rubric (correct facts, asks for missing info, tone, no promises, links right KB article).
- The rubric grader was checked against 150 human-graded replies: it agreed within 1 point on 88%.
- Results (Oct, v3 prompt): queue accuracy 89.5% (humans 91% agreement), priority accuracy 74% (humans 78%), reply rubric mean 4.1/5. P1 recall 93% (28 of 30 P1 tickets in the set found).
- Failure modes found: tickets in two languages (accuracy 71% on 140 non-English tickets); refund requests routed to billing instead of returns when the order lookup times out; the agent invents an order number when the customer gives none (12 of 1,200).
- Live: shadow mode since 2 Oct on 100% of tickets (suggestions shown, humans decide). Human agents accepted the suggested queue 86% of the time (Oct). Median time to first human reply fell from 41 min to 29 min in Oct, but staffing also rose by two agents on 9 Oct.

## Team and process
- Owners: Helpline platform team (4 engineers). On-call shares the ticket-queue rota.
- Every prompt change must pass the harness: queue accuracy may not drop more than 1 point, P1 recall may not drop at all.
- Run locally: `make eval SET=core` (about 7 min, $13 in API calls); CI runs a 200-ticket subset on each PR.
- Open questions: whether to let it auto-route P4 tickets without human review; how to handle non-English tickets; whether the harness can be open-sourced (legal says the labelled tickets cannot be; the harness code can).
