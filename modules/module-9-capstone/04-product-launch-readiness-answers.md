# Product Launch Readiness Review: Detailed Answers

This file gives a model research chain, the expected evidence log, the traps in the source pack, a model memo and a scored example for [04-product-launch-readiness.md](04-product-launch-readiness.md).

**Scenario (reminder):** Tallyfield (fictional), feature Bulk CSV Import, closed beta with 40 accounts since Oct-06-2026, GA planned Dec-01-2026, go/no-go meeting Nov-24-2026. Today: Nov-20-2026. Sources L1 to L10, all fictional. Numbers are illustrative.

---

## Model Research Chain

### Step 1: Scope

```
You are a research assistant preparing a release readiness memo.

Rewrite this request as a scoped question:
"Tell me: go, no-go, or go with conditions for Bulk CSV Import on Dec-01. If there are
conditions, make them checkable. Cite where every claim comes from."

Context:
- Audience: head of engineering, product manager, QA lead, support lead, security lead.
- Purpose: a release decision at the Nov-24-2026 meeting for a Dec-01-2026 GA.
- Boundaries: Bulk CSV Import only; the team's own release criteria are the bar; evidence
  dated on or before Nov-20-2026; only the source pack I will give you.
- Depth: one to two pages.

Output: the scoped question in 2-3 sentences, then the boundaries you assumed. Do not answer yet.
```

**Sample output (short):** "Does Bulk CSV Import meet Tallyfield's five release criteria for a Dec-01-2026 GA, and if not, what checkable conditions would make a release acceptable, based only on the source pack dated on or before Nov-20-2026?"

### Step 2: Decompose

```
Split this scoped question into sub-questions. Use the release criteria (I will paste them)
as the backbone: one sub-question per criterion. Then add sub-questions for:
- customer impact seen in the beta,
- risks the criteria do not cover,
- where sources disagree.
For each: ID, sub-question, what a good answer looks like.
Then state success criteria and a stop condition.
Release criteria: [PASTE L10]
Scoped question: [PASTE STEP 1 OUTPUT]
```

**Expected sub-questions:**

| ID | Sub-question |
|---|---|
| Q1 | Is any P1 bug open? (criterion 1) |
| Q2 | Is the regression pass rate at least 95 percent with no failure in a core flow? (criterion 2) |
| Q3 | Does the CI job pass first time in at least 95 percent of the last 20 runs? (criterion 3) |
| Q4 | Has security signed off, with every High fixed and retested? (criterion 4) |
| Q5 | Is the performance target met, and is it the right target for real files? (criterion 5) |
| Q6 | What did beta customers experience and report? |
| Q7 | Which claims in the PM update (L7) does the data support? |

**Success criteria:** each criterion has a status from the newest primary source; every L7 claim is checked.
**Stop condition:** every sub-question has a primary source or is marked "not in pack".

### Step 3: Plan

```
Here are the sub-questions [PASTE] and the source index [PASTE]. For each sub-question list
the sources to read first. Mark each Primary (raw test, CI, tracker, survey, security, criteria)
or Secondary (summaries and status updates). Flag: a summary of other sources; a source
superseded by a newer one on the same topic; an author with a stake in the decision.
Output: Sub-question | Sources | P/S | Flags.
```

**Expected plan (short):**

| Sub-q | Sources | Flags |
|---|---|---|
| Q1 | L8 (P), L7 (S) | L7 is a summary by the feature's owner |
| Q2 | L1 (P), L2 (P), L10 (P) | L2 superseded by L1 and narrower in scope |
| Q3 | L3 (P), L10 (P), L7 (S) | Check how "green" is counted |
| Q4 | L6 (P), L7 (S) | Retest date is after today |
| Q5 | L5 (P), L7 (S), L4 (P) | Tested one import at a time |
| Q6 | L4 (P), L9 (P) | Early pulse in L9 is a small sample |
| Q7 | L7 against all others | Stake in the decision |

### Step 4: Extract to evidence log

```
Read the source pack below. Fill an evidence log with exactly these columns, in this order:
# | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S
Rules:
- Quote exactly. One claim per row.
- URL: write "not in pack" for every row. Never invent one.
- Access date: Nov-20-2026.
- Give every figure in L7 its own row so it can be checked.
- Only the pack. If a sub-question has no evidence, add "No evidence in pack".
Source pack:
[PASTE L1..L10]
```

### Step 5: Verify

```
Here is the evidence log [PASTE] and the release criteria [PASTE L10]. Today is Nov-20-2026.
1. For each claim in L7, find the underlying source. Does the newest primary source agree?
   If not, quote both and say which wins and why.
2. Recompute every rate from raw counts. Show the sum. Note how L10 defines it.
3. For each L10 criterion give: Met / Not met / Not yet known, the source, and a confidence
   label (High / Medium / Low) with a reason.
4. List any date in the pack that falls after today (an event that has not happened yet).
Output: a criteria table, then an L7 check table (claim, source it seems to rest on, newest
data, verdict).
```

### Step 6: Synthesise

```
Using only the verified log and criteria table [PASTE], write a go/no-go memo.
1. Decision line: Go / No-go / Go with conditions, plus a confidence label and reason.
2. Criteria table: criterion, status, evidence with source ID.
3. Conditions: for each unmet criterion either a condition (owner role, action, date,
   how it is measured) or a statement that it blocks release.
4. Risks if shipped anyway: likelihood and impact in words, with sources.
5. Where sources disagree: state the difference and which source the memo trusts. Describe
   documents, not people. Do not blame anyone.
6. Open questions.
Cite a source ID after every factual claim. Use roles, not names.
```

### Step 7: Review

```
Act as a strict reviewer. Score this memo [PASTE] 0-4 on decomposition, sources,
verification, synthesis and citations [PASTE RUBRIC]. Give a reason and one fix per score.
Check every citation and number against the pack and re-add every total and percentage.
Check that every condition names an owner role, an action, a date and a measure.
```

---

## Expected Evidence Log

URL is `pack` on every row.

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|---|---|---|---|---|---|---|---|
| 1 | Q1 | One P1 bug open: duplicates on retry | "P1 (1): duplicate rows created when a failed import is retried." | L8 | pack | Nov-19-2026 | Nov-20-2026 | P |
| 2 | Q1, Q7 | 7 open bugs | "7 open bugs." | L8 | pack | Nov-19-2026 | Nov-20-2026 | P |
| 3 | Q2 | Newest regression: 96.6 percent pass, 9 failed, 5 blocked | "398 passed, 9 failed, 5 blocked (pass rate 96.6 percent)" | L1 | pack | Nov-17-2026 | Nov-20-2026 | P |
| 4 | Q2 | Failures in retry and encoding (core flows) | "4 in retry handling ... 3 in non-UTF-8 file handling, 2 in error-report download" | L1 | pack | Nov-17-2026 | Nov-20-2026 | P |
| 5 | Q2 | Older report: 100 percent pass, narrow scope | "260 passed (100 percent). Scope: happy-path imports of up to 10,000 rows in UTF-8." | L2 | pack | Oct-30-2026 | Nov-20-2026 | P |
| 6 | Q2 | Retry and encoding are core flows | "Retry handling and file encoding are core flows for any import feature." | L10 | pack | Sep-01-2026 | Nov-20-2026 | P |
| 7 | Q3 | 14 of 20 CI runs passed first time | "20 runs: 14 passed first time, 6 failed." | L3 | pack | Nov-18-2026 | Nov-20-2026 | P |
| 8 | Q3 | 4 failures passed on re-run; 2 failed again | "4 of the 6 failed runs passed when re-run without code changes" | L3 | pack | Nov-18-2026 | Nov-20-2026 | P |
| 9 | Q3 | Criterion counts first-time passes | "passes first time in at least 95 percent of the last 20 runs" | L10 | pack | Sep-01-2026 | Nov-20-2026 | P |
| 10 | Q4 | H-1 fixed, retest on Nov-24 | "Fix merged Nov-12; retest booked for Nov-24." | L6 | pack | Nov-14-2026 | Nov-20-2026 | P |
| 11 | Q4 | Sign-off needs retest | "Sign-off for release is given only when every High is fixed and retested." | L6 | pack | Nov-14-2026 | Nov-20-2026 | P |
| 12 | Q4 | M-1 formula injection open until Jan-2027 | "M-1 (Medium) ... Open; fix planned for January 2027." | L6 | pack | Nov-14-2026 | Nov-20-2026 | P |
| 13 | Q5 | 100,000 rows in 3 min 10 s median, target met | "100,000 rows, median 3 minutes 10 seconds (met)" | L5 | pack | Nov-13-2026 | Nov-20-2026 | P |
| 14 | Q5 | 250,000 rows take 14 min; no concurrency test | "250,000 rows, median 14 minutes (no target set). Not tested: several imports at once." | L5 | pack | Nov-13-2026 | Nov-20-2026 | P |
| 15 | Q5, Q6 | 18 percent of beta files exceed 100,000 rows | "Of 1,150 files uploaded in the beta, 207 (18 percent) had more than 100,000 rows." | L5 | pack | Nov-13-2026 | Nov-20-2026 | P |
| 16 | Q6 | 23 tickets from 17 of 40 accounts | "23 tickets from 17 of the 40 beta accounts" | L4 | pack | Nov-18-2026 | Nov-20-2026 | P |
| 17 | Q6 | Duplicate invoices reached customers' clients | "2 duplicate-invoice tickets were escalated because customers sent duplicate invoices to their own clients." | L4 | pack | Nov-18-2026 | Nov-20-2026 | P |
| 18 | Q6 | Full survey NPS 20 | "11 promoters, 8 passives, 6 detractors (NPS 20)" | L9 | pack | Nov-16-2026 | Nov-20-2026 | P |
| 19 | Q6, Q7 | Early pulse NPS 45 on 11 responses | "Earlier first-week pulse, Oct-12: 11 responses ... (NPS 45)" | L9 | pack | Nov-16-2026 | Nov-20-2026 | P |
| 20 | Q7 | PM: 100 percent of tests passing | "100% of tests passing" | L7 | pack | Nov-19-2026 | Nov-20-2026 | S |
| 21 | Q7 | PM: CI green at 90 percent | "CI is green at 90%" | L7 | pack | Nov-19-2026 | Nov-20-2026 | S |
| 22 | Q7 | PM: zero open bugs | "zero open bugs" | L7 | pack | Nov-19-2026 | Nov-20-2026 | S |
| 23 | Q7 | PM: security signed off | "security has signed off" | L7 | pack | Nov-19-2026 | Nov-20-2026 | S |
| 24 | Q7 | PM: NPS 45 | "beta customers love it with an NPS of 45" | L7 | pack | Nov-19-2026 | Nov-20-2026 | S |
| 25 | Q7 | PM: performance beats target | "Performance beats target." | L7 | pack | Nov-19-2026 | Nov-20-2026 | S |

### Arithmetic check (every figure re-added)

| Figure | Sum | Result |
|---|---|---|
| L1 totals | 398 + 9 + 5 | 412. Correct |
| L1 pass rate | 398 / 412 | 96.6 percent. Correct |
| L1 failures | 4 + 3 + 2 | 9. Correct |
| L3 first-time pass rate | 14 / 20 | 70 percent |
| L3 failures | 4 + 2 | 6. Correct |
| L3 "green after retry" | (14 + 4) / 20 | 90 percent (the L7 figure) |
| L4 topics | 9 + 6 + 5 + 3 | 23. Correct |
| L4 accounts | 17 / 40 | 42.5 percent of beta accounts raised a ticket |
| L5 large files | 207 / 1,150 | 18.0 percent. Correct |
| L8 bugs | 1 + 2 + 4 | 7. Correct |
| L9 full survey NPS | (11 - 6) / 25 x 100 | 20. Correct; 11 + 8 + 6 = 25 |
| L9 pulse NPS | (6 - 1) / 11 x 100 | 45.5, reported as 45. Correct; 6 + 4 + 1 = 11 |

### Criteria status

| L10 criterion | Status | Evidence | Confidence |
|---|---|---|---|
| 1 No open P1 | **Not met** | P1 duplicate rows on retry open (L8); matches 6 tickets and 2 escalations (L4), 4 test failures (L1), 2 repeat CI failures (L3) | High: four independent sources agree |
| 2 Regression at least 95 percent, no core-flow failure | **Not met** | 96.6 percent clears the rate (L1), but retry and encoding failures are core flows (L1, L10) | High |
| 3 CI first-time pass at least 95 percent | **Not met** | 70 percent first time (L3); the 90 percent figure counts re-runs, which L10 does not | High |
| 4 Security sign-off | **Not yet known** | H-1 fixed, retest booked Nov-24, after today (L6) | High that it is not signed off today; outcome of retest unknown |
| 5 Performance target | **Met as defined** | 100,000 rows in 3 min 10 s (L5) | Medium: one import at a time on staging; 18 percent of beta files exceed the tested size (L5) and 5 tickets report timeouts (L4) |

---

## Traps and How Verification Catches Them

| Trap | Source | What verification does |
|---|---|---|
| **Stale report quoted as current** | L7 "100% of tests passing" rests on L2 (Oct-30) | Step 5 item 1 finds the newest report, L1 (Nov-17): 96.6 percent with 9 failures. L2 also had no retry, encoding or large-file tests. |
| **Rate counted the friendly way** | L7 "CI is green at 90%" | Step 5 item 2 recomputes from L3: 14 of 20 first time is 70 percent. 90 percent counts 4 runs that passed only on re-run. L10 says "first time". |
| **Flaky versus real failure** | L3 | The 4 test_import_250k_rows failures are flaky (timeouts that pass on re-run). The 2 test_retry_is_idempotent failures are repeatable and match the P1 bug (L8). Treating all 6 as "flaky" hides a real defect. |
| **Direct contradiction** | L7 "zero open bugs" vs L8 "7 open bugs" | Both are dated Nov-19-2026. L8 is the raw tracker export and L7 a summary, so L8 wins. The P1 is backed by L1, L3 and L4. |
| **Future event as done** | L7 "security has signed off" vs L6 retest booked Nov-24 | Step 5 item 4 flags the Nov-24 date as after today. L6 says sign-off needs the retest. |
| **Small early sample** | L7 "NPS of 45" | Comes from the Oct-12 pulse, 11 responses (L9). The full survey of 25 gives NPS 20 (L9). |
| **Target met, real use not covered** | L7 "Performance beats target" | True for the defined target (L5), but 207 of 1,150 beta files (18 percent) are larger than the tested size, concurrency was not tested (L5), and 5 tickets report timeouts (L4). Medium confidence. |
| **Medium security finding** | L6 M-1 | Not a release blocker under L10, but a risk to state, with its January fix date. |
| **Overall rate passes, rule still fails** | L1 96.6 percent | Criterion 2 also needs no core-flow failure; L10 names retry and encoding as core. |

**Note on the L7 trap and tone:** the memo describes the update, not its author. "The Nov-19 status update draws on the Oct-30 test report; the Nov-17 report shows..." is fine. "The PM is wrong" is not needed and does not help the decision.

---

## Model Deliverable

> **Go/no-go memo: Bulk CSV Import, GA planned Dec-01-2026**
> *For the Nov-24-2026 meeting. Evidence dated on or before Nov-20-2026. Numbers are illustrative.*
>
> **Decision: No-go for full GA on Dec-01. Go with conditions for a limited release once conditions C1 to C5 are met.** Confidence: High. Three of five release criteria are not met (L8, L1, L3, L10) and a fourth cannot be confirmed before Nov-24 (L6).
>
> **Release criteria**
>
> | Criterion (L10) | Status | Evidence |
> |---|---|---|
> | 1 No open P1 | Not met | Duplicate rows on retry is open as P1 (L8). Two beta customers sent duplicate invoices to their own clients (L4). |
> | 2 Regression at least 95 percent, no core-flow failure | Not met | 96.6 percent pass, but 4 retry and 3 encoding failures, both core flows (L1, L10). 5 tests blocked by large-file timeouts (L1). |
> | 3 CI first-time pass at least 95 percent | Not met | 14 of 20, 70 percent (L3). The 2 retry failures repeat on re-run (L3). |
> | 4 Security sign-off | Not yet | H-1 fix merged, retest booked Nov-24 (L6). |
> | 5 Performance target | Met as defined | 100,000 rows in 3 min 10 s median (L5), one import at a time. |
>
> **Conditions for a limited release**
>
> | # | Condition | Owner (role) | By | Measured by |
> |---|---|---|---|---|
> | C1 | Fix the duplicate-on-retry P1; retry tests pass | Head of engineering | Before release | L8 shows no open P1; retry tests in the regression report all pass |
> | C2 | Fix non-UTF-8 handling, or block non-UTF-8 files with a clear message | Head of engineering | Before release | Encoding tests pass in the next regression report |
> | C3 | CI first-time pass at least 95 percent over 20 runs; quarantine or fix the 250,000-row timeout test | QA lead | Before release | CI history export |
> | C4 | H-1 retest passes and security signs off | Security lead | Nov-24 retest, then sign-off | Written sign-off |
> | C5 | Limit files to 100,000 rows at launch, with a message that names the limit | Product manager | At release | Upload over the limit is rejected with the message |
>
> **Risks if shipped on Dec-01 as is**
>
> - Duplicate invoices reach customers' own clients: likely (6 tickets, 2 escalated, from 40 accounts, L4) and high impact for an accounting product.
> - Garbled names in imported records: likely (9 tickets, L4; 3 test failures, L1), medium impact.
> - Large imports time out: likely for the largest files (timeouts seen at 250,000 rows, L5; 5 tickets, L4); the share of files that size is not in the pack, medium impact. Load with several imports at once is untested (L5).
> - Formula injection in error reports: open Medium finding until January 2027 (L6); lower likelihood, could harm users who open the report in a spreadsheet.
>
> **Where sources disagree**
>
> | Nov-19 status update (L7) | Data | Trusted source and why |
> |---|---|---|
> | 100 percent of tests passing | 96.6 percent, 9 failed (L1, Nov-17) | L1: newer and wider; the 100 percent is from L2 (Oct-30), which had no retry, encoding or large-file tests |
> | CI green at 90 percent | 70 percent first time (L3) | L3 with L10's definition; 90 percent counts re-runs |
> | Zero open bugs | 7 open, 1 P1 (L8) | L8: raw tracker export |
> | Security signed off | Retest on Nov-24 (L6) | L6: the security team's own note |
> | NPS 45 | NPS 20 from 25 responses (L9) | L9 full survey; 45 is the Oct-12 pulse of 11 responses |
> | Performance beats target | Met for the defined target (L5) | Agrees, with the limits noted above |
>
> **Open questions**
>
> 1. How does the import behave with several imports at once? Not tested (L5).
> 2. Should the performance target cover 250,000-row files, given 18 percent of beta files exceed 100,000 rows (L5)?
> 3. What is a realistic date for C1 to C3? Not in pack.
> 4. How many duplicate invoices did the 2 escalated customers send, and have they been fixed? Not in pack (L4 gives tickets only).
>
> **What would change this decision:** C1 to C5 met and evidenced before Dec-01 would support a limited release on that date.

---

## Scored Example (Fails)

**Learner's memo (excerpt):**

> Decision: Go. The PM confirms 100 percent of tests pass and CI is green at 90 percent (L7). Security has signed off (L7). Customers are happy with an NPS of 45 (L9). A few bugs remain but the CI failures are flaky (L3). Risks: low.

| Criterion | Score | Reason |
|---|---|---|
| Decomposition | 2 | Sub-questions exist but do not follow the L10 criteria; no stop condition |
| Sources | 1 | Relies on L7, a secondary summary; does not use L1, L6, L8 or L10 |
| Verification | 1 | Notices CI failures but calls all of them flaky; misses that 2 repeat (L3) and match the P1 (L8); misses the stale L2, the Nov-24 retest and the NPS sample |
| Synthesis | 1 | Decision with no criteria, no conditions and "Risks: low" against the evidence |
| Citations | 1 | Cites L9 for "customers are happy with an NPS of 45", but L9 gives 45 only for an 11-response pulse and 20 for the full survey; "CI failures are flaky" misstates L3. A claim the cited source does not make caps Citations at 1 |
| **Total** | **6 / 20** | **Fail** (below 14, Verification and Citations below 2) |

**What lifts it to a pass (about 15 of 20):**

1. **Decomposition to 3:** one sub-question per L10 criterion, plus beta impact and an L7 check; add a stop condition.
2. **Sources to 3:** read the raw sources (L1, L3, L6, L8, L9, L10), and mark L7 as a secondary summary with a stake in the decision.
3. **Verification to 3:** recompute CI as 14 of 20 first time (70 percent), split flaky from repeatable failures, trace 100 percent to L2, flag the Nov-24 retest, use NPS 20 from the full survey.
4. **Synthesis to 3:** change the decision to no-go with checkable conditions, and list the duplicate-invoice risk from L4.
5. **Citations to 3:** cite the raw source for each claim and quote L9 accurately.

Resulting score: 3 + 3 + 3 + 3 + 3 = 15 of 20, a pass.

---

## Related

- [Project 4 test](04-product-launch-readiness.md)
- [Evaluation areas and rubric](../../exercises/evaluation-areas/README.md)
- [Course structure](../../course-structure.md)
