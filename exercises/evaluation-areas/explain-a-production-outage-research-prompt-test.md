# Research Prompt Test: Explain a Production Outage

## Overview

This test checks whether you can run a research chain on an incident: find the root cause from mixed evidence and explain it. You work only from the fixed source pack below. Do not use live search.

**Scenario:** Acme Clinic (fictional) runs an online appointment booking site. On Nov-14-2026 the "Confirm booking" step failed for many patients between 09:02 and 09:47 (all times UTC). The engineering manager asks: "What caused the outage, and what should we fix first?" You have logs, a deploy record, a status page post, chat notes and an old runbook.

**Today's date for this test:** Nov-17-2026.

---

## How to Use This Test

| Part | What you write | Suggested time |
|---|---|---|
| A. Scope and decompose | Prompts A1 and A2 | 10 min |
| B. Plan and extract | Prompts B1 and B2 | 15 min |
| C. Verify | Prompt C1 and a short answer | 10 min |
| D. Synthesise and review | Prompts D1 and D2 | 15 min |

Score yourself with the rubric in [README.md](README.md).

---

## Part A: Scope and Decompose

### A1. Scope (Write)

**Task:** Write a prompt that turns the manager's question into a scoped question: audience, purpose (blameless post-incident review), time window, systems in scope.

```
[Your prompt here]
```

### A2. Decompose (Write)

**Task:** Write a prompt that produces 4 to 6 sub-questions (for example timeline, trigger, mechanism, impact, why detection was slow) with success criteria and a stop condition.

```
[Your prompt here]
```

---

## Part B: Plan and Extract

### B1. Plan (Write)

**Task:** Write a prompt that maps sub-questions to source IDs and ranks sources by reliability (machine logs and deploy records over recollection).

```
[Your prompt here]
```

### B2. Extract (Write)

**Task:** Write a prompt that builds a **timeline** evidence log: Time (UTC), Event, Quote, Source ID, Source type. Times must be converted to UTC where needed.

```
[Your prompt here]
```

---

## Part C: Verify

### C1. Verify (Write)

**Task:** Write a prompt that checks the timeline for contradictions and outdated guidance, tests each candidate cause against the timeline ("did the cause happen before the effect?"), and labels confidence.

```
[Your prompt here]
```

**Short answer:** Which candidate cause did you reject, and on what evidence?

---

## Part D: Synthesise and Review

### D1. Synthesise (Write)

**Task:** Write a prompt for a short incident summary: what happened, root cause, contributing factors, impact, top 3 fixes in priority order, confidence. Blameless tone. Cite source IDs.

```
[Your prompt here]
```

### D2. Review (Write)

**Task:** Write a critique prompt that checks the summary against the timeline and the rubric, and flags any claim with no source.

```
[Your prompt here]
```

---

## Source Pack

All sources are fictional and written for this test. Treat them as the only evidence.

**S1. Deploy record, booking-service. Recorded Nov-14-2026.**
> 08:55 UTC: release 5.12.0 deployed to production. Change list: "move database connection settings to shared config; set pool size from config key db.pool.max".

**S2. Application log excerpt, booking-service. Nov-14-2026.**
> 09:02:11 UTC ERROR ConfirmBooking: timeout waiting for database connection (pool max=5, in use=5)
> 09:02:14 UTC ERROR ConfirmBooking: timeout waiting for database connection (pool max=5, in use=5)
> 09:46:50 UTC INFO config reloaded: db.pool.max=50
> 09:47:30 UTC INFO ConfirmBooking: success rate back to normal

**S3. Shared config history. Recorded Nov-14-2026.**
> Key db.pool.max: no value before Nov-14. Default when missing: 5. Value 50 added at 09:46 UTC by on-call engineer.
> Previous release (5.11.x) had pool size 50 written in the service's own settings file.

**S4. Chat notes from the incident channel, written from memory on Nov-15-2026.**
> "I think the problems started around 10 local time, right after the payment provider had a blip." (Author's local time zone: UTC+1.)

**S5. Payment provider public status page (fictional provider). Posted Nov-14-2026.**
> Degraded performance for card payments from 09:20 to 09:31 UTC. Resolved.

**S6. Database server monitoring summary. Nov-14-2026.**
> CPU below 20 percent all morning. Active connections from booking-service: about 5 from 09:00 to 09:46, then about 40.

**S7. Runbook "Booking failures", last updated Jan-2024.**
> If ConfirmBooking fails, first restart the database server. Pool size is set in the service's settings file.

**S8. Customer support summary. Nov-14-2026.**
> 312 tickets about failed bookings between 09:05 and 10:15 UTC (illustrative figure). Some patients retried and booked twice after recovery.
