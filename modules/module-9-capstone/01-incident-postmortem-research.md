# Capstone Project 1: Incident Postmortem Research

**Audience:** Technical (QA engineers, developers, on-call engineers, engineering managers)
**Time:** 2 to 3 hours
**Prerequisites:** Modules 1 to 8
**Answers:** [01-incident-postmortem-research-answers.md](01-incident-postmortem-research-answers.md) (open only after scoring yourself)

---

## The Brief

**Lanternway Goods** (fictional) is an online shop that sells home and outdoor products. On
**Nov-27-2026** it ran its biggest sale of the year, starting at **14:00 UTC**. Soon after the start,
many customers saw an error on the cart page, and some in-stock products showed as "Out of stock".
Service was normal again before 15:30.

The head of engineering writes:

> "I need a blameless postmortem by Friday. What happened, when, why, and what do we fix first? People in
> the incident channel are already saying it was the payment provider. I want the evidence, not the
> loudest theory."

You have a fixed source pack of 12 excerpts: logs, a change ticket, a config audit record, a vendor
status note, chat excerpts, a public status post, runbooks, an architecture note, a traffic export and
the alert rules.

**Today's date for this project:** Dec-01-2026. All times are UTC.

**Rules:**

- Use only the source pack. No live search, no outside knowledge about real products.
- Every key claim in your postmortem cites a source ID (S1 to S12).
- Some sources are wrong, out of date, or point to a cause that is not the cause. Finding them is part
  of the score.

---

## Your Deliverable

A **blameless postmortem** (one to two pages) with these sections:

1. **Summary** (3 to 5 sentences): what customers saw, for how long, and the root cause in one sentence.
2. **Impact**: duration and error counts, with the sums shown.
3. **Timeline**: timestamped events, each with a source ID. Where sources disagree on a time, say which
   one you used and why.
4. **Root cause**: the trigger and the mechanism, with a confidence label.
5. **Contributing factors**: what made it worse or slower to fix, each with a confidence label.
6. **Ruled out**: theories you checked and rejected, with the evidence.
7. **Actions**: 3 to 6 fixes, ordered by priority, each linked to a cause or factor.
8. **Open questions**: what the pack cannot answer and who could answer it.

Plus the four other capstone items from the [module README](README.md#-deliverables): your prompts, the
evidence log, verification notes and your rubric score.

---

## Suggested Chain

You design the prompts. This is the shape the answers file follows; you may change it if you explain why.

| Step | What it produces (handoff format) |
|---|---|
| 1. Scope | Scoped question: audience, purpose (blameless review), time window, systems in scope |
| 2. Decompose | 5 to 7 sub-questions (for example timeline, impact, trigger, mechanism, slow detection, slow recovery, theories to rule out), success criteria, stop condition |
| 3. Plan | Sub-question to source ID map, each source marked P or S and dated |
| 4. Extract | Evidence log with the course columns |
| 5. Verify | Log plus Conflict, Winner, Confidence columns; a list of traps found |
| 6. Synthesise | The postmortem |
| 7. Review | Critique against the evidence log and the rubric, with fixes applied |

---

## Source Pack

All sources are fictional and written for this project. Hostnames and numbers are illustrative.

**S1. Edge gateway error summary, exported Nov-27-2026 16:00. Primary.**
> HTTP 5xx responses on `/cart` and `/product/*`, per 15-minute window:
>
> | Window (UTC) | 5xx count |
> |---|---|
> | 13:45 to 14:00 | 0 |
> | 14:00 to 14:15 | 1,840 |
> | 14:15 to 14:30 | 4,210 |
> | 14:30 to 14:45 | 2,950 |
> | 14:45 to 15:00 | 4,480 |
> | 15:00 to 15:15 | 3,900 |
> | 15:15 to 15:30 | 620 |
> | 15:30 to 15:45 | 0 |
>
> Total 14:00 to 15:30: 18,000. First 5xx at 14:04:12. Last 5xx at 15:19:40.

**S2. inventory-service application log excerpt, Nov-27-2026. Primary.**
> ```
> 13:58:31 INFO  config reloaded from config-service: db.max_pool_size=50 (was 200)
> 14:04:09 WARN  db pool wait > 2000 ms (active=50/50, waiting=37)
> 14:04:11 ERROR stock lookup failed: timeout acquiring connection (active=50/50)
> 14:04:11 WARN  stock lookup failed, returning available=0 for sku=LW-20931
> 14:31:02 INFO  pod restarted (manual)
> 14:31:40 INFO  config reloaded from config-service: db.max_pool_size=50
> 14:38:55 ERROR stock lookup failed: timeout acquiring connection (active=50/50)
> 15:12:06 INFO  config reloaded from config-service: db.max_pool_size=200 (was 50)
> 15:19:40 INFO  db pool wait < 50 ms (active=141/200, waiting=0)
> ```

**S3. Change ticket CHG-412, "Raise inventory DB pool for sale day". Created Nov-25-2026. Primary.**
> Description: "Sale traffic is expected at about 3x normal. Raise inventory-service `db.max_pool_size`
> from 200 to 500 before the sale starts."
> Change field: `db.max_pool_size: 200 -> 50`
> Approved by: platform lead, Nov-26-2026. Scheduled apply: Nov-27-2026 13:58 by config-service.
> Reviewer comment: "LGTM."

**S4. config-service audit record, Nov-27-2026. Primary.**
> 13:58:30 apply CHG-412 to inventory-service: `db.max_pool_size` 200 -> 50. Result: success.
> 15:11:58 rollback CHG-412 on inventory-service: `db.max_pool_size` 50 -> 200. Requested by on-call
> engineer. Result: success.

**S5. PayStream (fictional payment provider) status page note. Posted Nov-27-2026 14:52. Secondary for Lanternway.**
> "Resolved: Between 14:00 and 14:40 UTC some card authorisations in our **South-2** region were slower
> than usual. Other regions were not affected."

**S6. Incident channel chat excerpt, Nov-27-2026. Secondary.**
> 14:21 support lead: "Customers say cart is broken?? Started a few minutes ago."
> 14:24 on-call engineer: "Paged at 14:16, looking. Inventory pods look busy."
> 14:30 on-call engineer: "Following the runbook, restarting inventory pods."
> 14:36 on-call engineer: "Errors dropping after restart."
> 14:41 developer: "PayStream just posted an incident, it was them all along."
> 14:44 on-call engineer: "Errors are back."
> 15:05 platform lead: "Checking config changes from today."
> 15:11 platform lead: "CHG-412 set the pool to 50, not 500. Rolling back now."
> 15:22 on-call engineer: "Error rate zero for 2 minutes."

**S7. Lanternway public status page post. Posted Nov-27-2026 15:40. Secondary.**
> "Between 14:30 and 15:20 UTC some customers could not add items to their cart. A third-party payment
> issue contributed to the disruption. Orders placed during this time are safe."

**S8. Runbook "Inventory DB pool exhaustion", version 2. Last updated Mar-2024. Secondary.**
> "Symptom: stock lookups time out. Cause: pool too small. Fix: edit `db.max_pool_size` in
> `inventory.yaml` in the service repo and redeploy. Quick relief: restart the inventory pods, which
> clears stuck connections."

**S9. Platform team announcement, "Pool settings move to config-service". Jun-2025. Primary.**
> "From Jun-30-2025, database pool settings for all services come only from config-service. Values in
> service repo files such as `inventory.yaml` are ignored at startup. Runbooks will be updated."

**S10. Architecture note, "Checkout path". Updated Sep-2026. Primary.**
> "The cart page calls inventory-service for stock before showing the cart. If the stock lookup fails,
> inventory-service returns available=0 and the product shows 'Out of stock'. Payments are called only
> on the payment step, after the cart. Lanternway uses PayStream's **North-1** region only."

**S11. Traffic dashboard export, Nov-27-2026. Primary.**
> Requests per minute to inventory-service: normal Friday average 1,200. Sale peak (14:00 to 15:30)
> 3,600, which is 3x normal. Each stock lookup holds a DB connection for about 40 ms at normal load; in the Oct-2026 sale load
> test the hold time rose to about 2 to 3 seconds at peak, because of lock waits on stock rows.

**S12. Alert rules for inventory-service, exported Nov-28-2026. Primary.**
> Rule A: page on-call when 5xx rate is above 5% for 10 minutes.
> No rule on DB pool saturation or pool wait time.
> No alert on changes applied by config-service.
