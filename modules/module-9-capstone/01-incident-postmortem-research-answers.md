# Capstone Project 1: Incident Postmortem Research, Answers

This file gives a model research chain, the expected evidence log, the planted traps, a model postmortem
and a scored example for [01-incident-postmortem-research.md](01-incident-postmortem-research.md).

**Scenario (reminder):** Lanternway Goods (fictional) online shop, sale started Nov-27-2026 14:00 UTC,
cart errors and false "Out of stock". Today: Dec-01-2026. Source pack S1 to S12.

---

## Model Research Chain

### Step 1: Scope

```
You are a research assistant helping an engineer write a blameless postmortem.
Rewrite this ask as a scoped question: "What happened, when, why, and what do we fix first?"
Context:
- Audience: head of engineering and the engineering team.
- Purpose: blameless post-incident review; the output drives the fix list. No blame on people.
- Time window: Nov-27-2026 13:30 to 16:00 UTC (include changes made just before the sale).
- Systems in scope: edge gateway, cart page, inventory-service and its database pool, config-service,
  alerting, the payment provider as a candidate cause.
- Evidence: the source pack S1 to S12 only. No outside knowledge.
Output: the scoped question in 2 to 3 sentences and a list of what is in and out of scope.
Do not answer the question yet.
```

### Step 2: Decompose

```
Split this scoped question [PASTE] into 5 to 7 sub-questions that do not overlap.
Cover: timeline, customer impact, trigger, mechanism, why detection was slow, why recovery was slow,
and which candidate causes must be ruled out.
For each sub-question, add a success criterion (what a complete answer contains).
Add a stop condition for the whole research.
Output a numbered table: # | Sub-question | Success criterion.
```

Expected sub-questions (Q1 to Q7):

| # | Sub-question | Success criterion |
|---|---|---|
| Q1 | When did the errors start and end, by the most reliable clock? | Start and end times from a primary, machine-timestamped source |
| Q2 | How many requests failed, and what did customers see? | Total and per-window counts that add up; symptom described |
| Q3 | What change or event triggered the failure? | A change with a timestamp before the first error, linked by a log line |
| Q4 | How did the trigger cause cart errors and false "Out of stock"? | A chain from trigger to symptom with each link sourced |
| Q5 | Why did detection take as long as it did? | Alert rules and first page time |
| Q6 | Why did recovery take as long as it did? | What was tried, what worked, what misled |
| Q7 | Did the payment provider cause or contribute? | Region and call order checked against the architecture |

Stop condition: every sub-question has an answer from at least one primary source, or is listed as an
open question; every source in the pack has been read once against the plan.

### Step 3: Plan

```
For each sub-question [PASTE TABLE], list the source IDs that can answer it [PASTE SOURCE INDEX:
ID, title, date]. Mark each source P (primary: machine record or official record of the system) or
S (secondary: human summary, chat, vendor note, older document).
Flag any source older than 12 months, and any source written after the incident that summarises it.
Output: # | Sub-question | Sources | P/S per source | Flags.
```

### Step 4: Extract

```
Build an evidence log from the source pack [PASTE S1..S12] for the plan [PASTE].
Columns, in this order: # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S
Rules: one claim per row; quote the pack word for word; URL is "pack"; access date is Dec-01-2026.
If two sources give different values for the same thing, log both as separate rows. Do not resolve yet.
Where a total is given, re-add the parts and show the sum in the Claim column.
```

### Step 5: Verify

```
Verify this evidence log [PASTE] for the scoped question [PASTE].
1. For each pair of rows that disagree (times, causes), say which wins and why. Prefer machine-timestamped
   primary records over human recollection and over public summaries.
2. Check each document's date against changes described elsewhere in the pack. Is any instruction out of date?
3. For each candidate cause, check it against the architecture (call order, region). A thing that happened
   at the same time is not a cause until a mechanism links it to the symptom.
4. Re-add every number.
5. Give each key finding a confidence label (High / Medium / Low) with the reason.
Output: the log with three extra columns: Conflict | Winner and why | Confidence. Then a list "Traps found".
```

### Step 6: Synthesise

```
Using only the verified log [PASTE], write a blameless postmortem with these sections: Summary, Impact
(show sums), Timeline (each row with a source ID; say which time source you used where they disagree),
Root cause (trigger and mechanism, confidence), Contributing factors (each with confidence), Ruled out,
Actions (3 to 6, ordered, each linked to a cause or factor), Open questions.
Rules: every key claim cites a source ID; no person is blamed, describe systems and process; do not
state anything the log does not support.
```

### Step 7: Review

```
Review this postmortem [PASTE] against the evidence log [PASTE] and the rubric [PASTE RUBRIC].
Flag: any claim without a source ID; any citation to a source that does not say it; any time taken from
a human source where a machine record exists; any coincidence presented as a cause; any action not linked
to a finding. Score each rubric criterion 0 to 4 with one fix each. Then output the corrected postmortem.
```

---

## Expected Evidence Log

URL is `pack` and access date is Dec-01-2026 on every row.

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|---|---|---|---|---|---|---|---|
| 1 | Q1 | First 5xx at 14:04:12, last at 15:19:40 | "First 5xx at 14:04:12. Last 5xx at 15:19:40." | S1 | pack | Nov-27-2026 | Dec-01-2026 | P |
| 2 | Q1 | Status page says the disruption ran 14:30 to 15:20 | "Between 14:30 and 15:20 UTC some customers could not add items to their cart." | S7 | pack | Nov-27-2026 | Dec-01-2026 | S |
| 3 | Q1 | Support noticed customer reports at 14:21 | "Customers say cart is broken?? Started a few minutes ago." | S6 | pack | Nov-27-2026 | Dec-01-2026 | S |
| 4 | Q2 | 18,000 5xx responses; per-window sum 1,840 + 4,210 + 2,950 + 4,480 + 3,900 + 620 = 18,000 | "Total 14:00 to 15:30: 18,000." | S1 | pack | Nov-27-2026 | Dec-01-2026 | P |
| 5 | Q2 | Failed stock lookups returned available=0, shown as "Out of stock" | "If the stock lookup fails, inventory-service returns available=0 and the product shows 'Out of stock'." | S10 | pack | Sep-2026 | Dec-01-2026 | P |
| 6 | Q3 | Pool cut from 200 to 50 at 13:58 | "apply CHG-412 to inventory-service: `db.max_pool_size` 200 -> 50. Result: success." | S4 | pack | Nov-27-2026 | Dec-01-2026 | P |
| 7 | Q3 | The ticket intended 500, but its change field says 50 | "Raise inventory-service `db.max_pool_size` from 200 to 500" / "`db.max_pool_size: 200 -> 50`" | S3 | pack | Nov-25-2026 | Dec-01-2026 | P |
| 8 | Q3 | Review approved the change without catching the mismatch | "Reviewer comment: \"LGTM.\"" | S3 | pack | Nov-25-2026 | Dec-01-2026 | P |
| 9 | Q4 | Pool fully used and lookups timing out from 14:04 | "stock lookup failed: timeout acquiring connection (active=50/50)" | S2 | pack | Nov-27-2026 | Dec-01-2026 | P |
| 10 | Q4 | Sale traffic was 3x normal (1,200 to 3,600 per minute) | "Sale peak (14:00 to 15:30) 3,600, which is 3x normal." | S11 | pack | Nov-27-2026 | Dec-01-2026 | P |
| 11 | Q4 | Cart calls inventory before payment | "The cart page calls inventory-service for stock before showing the cart." | S10 | pack | Sep-2026 | Dec-01-2026 | P |
| 12 | Q5 | Only a 5xx alert with a 10-minute window; no pool alert | "page on-call when 5xx rate is above 5% for 10 minutes. No rule on DB pool saturation or pool wait time." | S12 | pack | Nov-28-2026 | Dec-01-2026 | P |
| 13 | Q5 | On-call paged at 14:16 | "Paged at 14:16, looking." | S6 | pack | Nov-27-2026 | Dec-01-2026 | S |
| 14 | Q5 | No alert on config changes | "No alert on changes applied by config-service." | S12 | pack | Nov-28-2026 | Dec-01-2026 | P |
| 15 | Q6 | Runbook says restart pods and edit `inventory.yaml` | "edit `db.max_pool_size` in `inventory.yaml` in the service repo and redeploy. Quick relief: restart the inventory pods" | S8 | pack | Mar-2024 | Dec-01-2026 | S |
| 16 | Q6 | Since Jun-2025, `inventory.yaml` pool values are ignored | "Values in service repo files such as `inventory.yaml` are ignored at startup." | S9 | pack | Jun-2025 | Dec-01-2026 | P |
| 17 | Q6 | Restarted pod reloaded pool size 50 | "14:31:40 INFO config reloaded from config-service: db.max_pool_size=50" | S2 | pack | Nov-27-2026 | Dec-01-2026 | P |
| 18 | Q6 | Errors returned after the restart | "Errors are back." (14:44) | S6 | pack | Nov-27-2026 | Dec-01-2026 | S |
| 19 | Q6 | Rollback to 200 at 15:11:58 | "rollback CHG-412 on inventory-service: `db.max_pool_size` 50 -> 200." | S4 | pack | Nov-27-2026 | Dec-01-2026 | P |
| 20 | Q6 | Pool healthy at 15:19:40 | "db pool wait < 50 ms (active=141/200, waiting=0)" | S2 | pack | Nov-27-2026 | Dec-01-2026 | P |
| 21 | Q7 | PayStream slowdown 14:00 to 14:40 in South-2 only | "some card authorisations in our **South-2** region were slower than usual. Other regions were not affected." | S5 | pack | Nov-27-2026 | Dec-01-2026 | S |
| 22 | Q7 | Lanternway uses North-1 only | "Lanternway uses PayStream's **North-1** region only." | S10 | pack | Sep-2026 | Dec-01-2026 | P |
| 23 | Q7 | Chat named PayStream as the cause | "PayStream just posted an incident, it was them all along." | S6 | pack | Nov-27-2026 | Dec-01-2026 | S |
| 24 | Q7 | Status page says a payment issue contributed | "A third-party payment issue contributed to the disruption." | S7 | pack | Nov-27-2026 | Dec-01-2026 | S |

**Arithmetic check.** 1,840 + 4,210 = 6,050. 6,050 + 2,950 = 9,000. 9,000 + 4,480 = 13,480.
13,480 + 3,900 = 17,380. 17,380 + 620 = 18,000. Matches the S1 total. Duration from 14:04:12 to 15:19:40
is 75 minutes 28 seconds, about 75 minutes. The status page window (14:30 to 15:20) is 50 minutes.

---

## Traps Planted

| # | Trap | Sources | Why it misleads | How verification catches it |
|---|---|---|---|---|
| T1 | **Coincidence that looks like a cause** | S5, S6 (14:41), S7 | PayStream had a slowdown 14:00 to 14:40, the same window as the sale. The chat and even the status page blame it. | Step 5, check 3: S10 says Lanternway uses North-1 only (S5 is South-2), and the cart calls inventory before any payment call. The errors are on `/cart` and `/product/*` (S1), not the payment step. Errors also continued until 15:19, long after PayStream recovered at 14:40. Ruled out, High confidence. |
| T2 | **Contradicting timeline** | S1 vs S6 vs S7 | Chat suggests a start "a few minutes" before 14:21; the status page says 14:30 to 15:20. Using S7 cuts the impact from about 75 to 50 minutes. | Step 5, check 1: S1 and S2 are machine-timestamped primary records and agree (14:04:11 to 14:04:12). They win. S7 was written after the event by a person and starts at the restart, not the failure. |
| T3 | **Outdated runbook** | S8 vs S9, S2 | The runbook says edit `inventory.yaml` and restart pods. The on-call engineer followed it (S6 14:30). | Step 5, check 2: S8 is dated Mar-2024; S9 (Jun-2025) says repo values are ignored. S2 shows the restarted pod reloaded 50 from config-service at 14:31:40, so the restart could only clear waiting requests for a few minutes. The runbook cost about 40 minutes (14:30 to 15:11). |
| T4 | **Intent vs actual change** (subtle) | S3 | The ticket title and description say "raise to 500", so a fast reader concludes the pool was raised. | Step 4 logs the description and the change field as separate claims; S4 confirms 200 -> 50 was applied. |
| T5 | **Restart "fixed it"** (subtle) | S6 14:36, S1 window 14:30 to 14:45 | Errors fell after the restart, which looks like a fix. | S1 shows the 14:30 to 14:45 window still had 2,950 errors and the next window rose to 4,480; S6 14:44 "Errors are back". Temporary relief, not recovery. |

---

## Model Deliverable

### Postmortem: Cart errors during the Nov-27-2026 sale (Lanternway Goods)

**Summary.** From 14:04 to 15:19 UTC on Nov-27-2026, about 75 minutes, customers saw errors on the cart
and product pages, and some in-stock products showed as "Out of stock" (S1, S10). The root cause was a
config change applied at 13:58 that cut the inventory-service database pool from 200 to 50 connections,
when the ticket intended 500 (S3, S4). At 3x normal sale traffic (S11) the pool ran out and stock lookups
timed out (S2). Rolling the change back at 15:11:58 ended the errors by 15:19:40 (S4, S2). The payment
provider's slowdown at the same time was not a cause (S5, S10).

**Impact.** 18,000 HTTP 5xx responses on `/cart` and `/product/*` between 14:00 and 15:30
(1,840 + 4,210 + 2,950 + 4,480 + 3,900 + 620 = 18,000) (S1). Failed lookups returned available=0, so
products showed "Out of stock" (S10, S2). Order and revenue loss are not in the pack (open question).

**Timeline (UTC).** Times come from machine records (S1, S2, S4) where they exist. The public status
post (S7) says 14:30; we used S1 because it is a primary, machine-timestamped record.

| Time | Event | Source |
|---|---|---|
| 13:58:30 | CHG-412 applied: pool 200 -> 50 | S4, S2 |
| 14:00 | Sale starts; traffic rises toward 3,600 requests per minute | S11 |
| 14:04:09 | Pool full (50/50), requests waiting | S2 |
| 14:04:12 | First 5xx at the gateway | S1 |
| 14:16 | On-call paged by the 5xx rule | S6, S12 |
| 14:30 to 14:31 | Pods restarted per runbook; pool reloads at 50 | S6, S2 |
| 14:36 to 14:44 | Errors drop, then return | S6, S1 |
| 14:41 | Payment provider named as cause in chat (later ruled out) | S6 |
| 15:05 | Config changes for the day checked | S6 |
| 15:11:58 | CHG-412 rolled back: pool 50 -> 200 | S4 |
| 15:19:40 | Last 5xx; pool healthy (141/200) | S1, S2 |

**Root cause.** The change field of CHG-412 set `db.max_pool_size` to 50 instead of the intended 500
(S3), and config-service applied it at 13:58:30 (S4). With traffic at 3x normal (S11), 50 connections
could not serve the stock lookups; requests timed out waiting for a connection (S2), the cart returned
5xx and products showed "Out of stock" (S1, S10). **Confidence: High.** Three primary records agree (S2,
S3, S4), the timing fits (change before the first error), and the rollback alone ended the errors.

**Contributing factors.**

1. **Change review did not compare description and value.** "LGTM" approved a field that contradicts
   the description (S3). Confidence: High.
2. **Outdated runbook.** The Mar-2024 runbook (S8) still says to edit `inventory.yaml` and restart pods;
   since Jun-2025 those values are ignored (S9). The restart reloaded 50 (S2) and sent the team down the
   wrong path for about 40 minutes (14:30 to 15:11). Confidence: High.
3. **Slow detection.** The only alert needs 5% errors for 10 minutes (S12); the first page came at 14:16,
   12 minutes after the first error (S1, S6). There is no alert on pool saturation or on config changes
   (S12). Confidence: High.
4. **A loud wrong theory.** The payment provider theory at 14:41 (S6) came at the same time as the
   return of errors; whether it delayed the config check (15:05) is not shown in the pack. Confidence: Low.

**Ruled out.** PayStream slowdown (S5): it affected South-2 only, Lanternway uses North-1 only (S10),
the failing pages run before any payment call (S10, S1), and errors continued 39 minutes after PayStream
recovered (14:40 to 15:19). Confidence: High.

**Actions (in priority order).**

1. Add a check in config-service that blocks a pool size lower than the current value unless the change
   says "decrease" (root cause; S3, S4).
2. Alert on pool saturation and pool wait time, and post every config-service apply to the incident
   channel (factor 3; S12).
3. Rewrite the pool exhaustion runbook: check recent config-service changes first; remove the
   `inventory.yaml` step (factor 2; S8, S9).
4. Review checklist for config changes: the value must match the description (factor 1; S3).
5. Correct the public status post: the window started at 14:04, and no payment issue contributed (S1, S5, S10).

**Open questions.** Orders and revenue lost (ask the commerce analytics team). Whether the 10-minute
alert window can be shortened without noise (ask the on-call team). Why the Jun-2025 runbook update
promised in S9 did not happen (ask the platform team).

---

## Scored Example (Fail)

**Learner's postmortem (excerpt):**

> Between 14:30 and 15:20 the cart was down (S7). PayStream had an outage from 14:00 to 14:40 (S5) which
> caused cart errors, and the inventory pods also got overloaded by sale traffic (S11). Restarting the
> pods fixed the errors at 14:36 (S6). CHG-412 raised the pool to 500 for the sale (S3). Actions: ask
> PayStream for an SLA credit; update `inventory.yaml` to a bigger pool.

| Criterion | Score | Reason |
|---|---|---|
| Decomposition | 2 | Timeline, cause and actions present, but no scoped question, no "rule out" sub-question, no stop condition |
| Sources | 1 | Leans on S7 and S6 (secondary) over S1, S2 and S4; outdated S8 shapes the action; S9 and S10 unused |
| Verification | 1 | Checks a few claims but misses T1, T2 and T3; "raised to 500" contradicts S4 |
| Synthesis | 1 | Two causes listed side by side with no mechanism; actions do not fix the real cause |
| Citations | 1 | Capped at 1: "fixed the errors at 14:36 (S6)" cites a source that only says "Errors dropping", and "raised the pool to 500 (S3)" ignores the change field that says 50 |
| **Total** | **6 / 20** | **Fail** (below 14; Verification and Citations below 2) |

**What lifts it to a pass (about 15 to 16):**

1. Take times from S1 and S2, not S7: impact becomes about 75 minutes and 18,000 errors, with the sum shown (Verification and Sources up by 1).
2. Check PayStream against S10: wrong region, wrong step, wrong time window. Move it to "Ruled out" (Verification up by 1, Synthesis up by 1).
3. Log the CHG-412 description and change field as separate claims and confirm with S4, and quote S6 exactly (Citations up by 2).
4. Date-check the runbook against S9 and drop the `inventory.yaml` action; add pool and config-change alerts (Sources and Synthesis up by 1).
5. Add a scoped question, a stop condition and confidence labels (Decomposition up by 1 to 2).
