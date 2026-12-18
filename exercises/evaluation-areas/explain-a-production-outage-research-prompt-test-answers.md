# Explain a Production Outage: Research Prompt Test, Detailed Answers

This file gives a model research chain, the expected findings, the traps planted and a scored example for [explain-a-production-outage-research-prompt-test.md](explain-a-production-outage-research-prompt-test.md).

**Scenario (reminder):** Acme Clinic (fictional), booking confirmation failed Nov-14-2026 09:02 to 09:47 UTC. Today: Nov-17-2026.

---

## Model Research Chain

### Step 1: Scope

```
You are helping an engineering manager prepare a blameless post-incident review.
Rewrite "What caused the outage, and what should we fix first?" as a scoped question.
Context:
- Audience: engineering manager and the booking team.
- Purpose: agree the root cause and the first fixes. No blame on individuals.
- Boundaries: booking-service, its database and its config, and any external dependency named in
  the evidence; window Nov-14-2026 08:30 to 10:30 UTC; evidence in the source pack only.
Output: the scoped question in 2 sentences and the boundaries as a list. Do not answer yet.
```

### Step 2: Decompose

```
Split the scoped question [PASTE] into 4-6 sub-questions. For each, say what evidence would answer it.
Add success criteria (a root cause that explains start time, end time and the error message) and a
stop condition (every sub-question answered or marked "not in pack"). Output a table and two lists.
```

**Expected sub-questions:** Q1 exact timeline in UTC; Q2 what changed just before the start; Q3 the failure mechanism; Q4 what ended it; Q5 impact; Q6 why the runbook did not help.

### Step 3: Plan

```
Map each sub-question [PASTE] to source IDs from this index [PASTE INDEX]. Rank sources:
1 machine records (logs, deploy, config history, monitoring), 2 public status posts,
3 human recollection. Flag any guidance older than 12 months. Output a table.
```

### Step 4: Extract to a timeline evidence log

```
Build a timeline from the source pack below. Columns: Time (UTC) | Event | Quote | Source ID | Source type.
Rules: convert every time to UTC and show the conversion; quote exactly; one event per row; sort by time;
use only the pack. Then list every candidate cause mentioned anywhere in the pack.
Source pack: [PASTE S1..S8]
```

### Step 5: Verify

```
Here is the timeline [PASTE] and the candidate causes [PASTE].
For each candidate cause:
1. Did it start before the first error? Did its end match recovery?
2. Does it explain the exact error text?
3. Which sources support it and which contradict it?
Also flag any source that is outdated or written from memory, and any timezone mismatch.
Give each conclusion a confidence label with a reason. Output a table.
```

### Step 6: Synthesise

```
Using only the verified timeline and cause table [PASTE], write an incident summary (max 300 words):
What happened, Root cause, Contributing factors, Impact, Top 3 fixes in priority order, Confidence,
Open questions. Blameless tone: describe systems and processes, not people. Cite source IDs.
```

### Step 7: Review

```
Act as a reviewer. Check this summary [PASTE] against the timeline [PASTE]:
- Is every time in UTC and consistent with the timeline?
- Does the root cause explain start, end and error text?
- Any claim without a source ID?
Then score it 0-4 on the five rubric criteria [PASTE RUBRIC] with one fix each.
```

---

## Expected Findings

| Sub-question | Finding | Sources | Confidence |
|---|---|---|---|
| Q1 Timeline | 08:55 deploy; 09:02 first pool timeout; 09:20 to 09:31 payment degradation; 09:46 config set to 50; 09:47 recovery | S1, S2, S5, S3 | High |
| Q2 Change | Release 5.12.0 moved pool size to shared config key db.pool.max | S1 | High |
| Q3 Mechanism | Key was missing, so the default of 5 applied (5.11.x used 50). Pool exhausted at 5 connections, requests timed out | S3, S2, S6 | High (three independent records agree) |
| Q4 Recovery | On-call set db.pool.max=50 at 09:46; success at 09:47 | S3, S2, S6 | High |
| Q5 Impact | Failed confirmations for about 45 minutes; many support tickets (S8 figure is illustrative); some double bookings after retry | S2, S8 | Medium (ticket window runs past recovery, so tickets lag the outage) |
| Q6 Runbook | Runbook from Jan-2024 says restart the database and that pool size is in the service settings file; both wrong for 5.12.0 | S7, S1, S6 | High |

**Root cause:** release 5.12.0 read pool size from a shared config key that had no value, so the pool fell back to the default of 5.

**Contributing factors:** no check that required config keys exist before deploy; outdated runbook; database CPU was low, so "restart the database" would not help (S6).

**Top fixes:** 1 fail the deploy (or the service start) when db.pool.max is missing; 2 update the runbook; 3 alert on pool exhaustion errors. Also follow up on double bookings (S8).

---

## Traps Planted

| Trap | Source | What a strong answer does |
|---|---|---|
| **Contradicting / wrong cause** | S4 says problems started around 10 local time (UTC+1, so 09:00 UTC) after the payment provider blip | Converts the time, then shows the blip began at 09:20 (S5), 18 minutes after the first error (S2). Rejects payment as the cause. Notes S4 is from memory. |
| **Outdated** | S7 runbook (Jan-2024) | Flags age; S1 and S3 show pool size moved to shared config; S6 shows the database was not overloaded. |
| **Timezone** | S4 local time vs UTC elsewhere | Converts and states the conversion. |
| **Lagging metric** | S8 ticket window to 10:15 | Does not stretch the outage to 10:15; explains tickets lag. |
| **Illustrative figure** | S8 "312" | Keeps the label "illustrative" and does not present it as measured. |

---

## Scored Example

**Learner's summary (excerpt):**

> The outage began at 10:00 after the payment provider failed (S4, S5). The database was overloaded and had to be restarted (S7). Release 5.12.0 went out the same morning (S1) and changed config settings (S1). Fix: ask the payment provider for better uptime.

| Criterion | Score | Reason |
|---|---|---|
| Decomposition | 2 | Sub-questions present, but no success criteria |
| Sources | 1 | Ranked recollection (S4) and an old runbook (S7) above logs and monitoring |
| Verification | 0 | No timezone conversion, did not test cause against timeline, missed outdated runbook |
| Synthesis | 1 | A conclusion, but it contradicts the logs and ignores S3 and S6 |
| Citations | 1 | "Database overloaded" cited to S7, which does not say that, and S6 contradicts it (cap at 1) |
| **Total** | **5 / 20** | **Fail** |

**What would lift it to a pass:** put all times in UTC, test each cause with "before the effect?", read S3 and S6, and fix the S7 miscitation.
