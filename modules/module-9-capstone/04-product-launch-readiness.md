# Module 9: Capstone Projects

## Project 4: Product Launch Readiness Review

---

## Overview

**Time Required:** 3 to 4 hours
**Difficulty:** Advanced
**Prerequisites:** Modules 1 to 8

You run a go/no-go readiness review for a software feature. You work only from the fixed source pack below. Do not use live search. One source is a confident status update that the data does not support. Your memo must rest on the data, not on the most confident voice.

Answers and a scored example: [04-product-launch-readiness-answers.md](04-product-launch-readiness-answers.md).

---

## The Brief

**Scenario:** Tallyfield (a fictional software company) sells a cloud accounting product to small businesses. Its new feature, **Bulk CSV Import**, lets customers upload a spreadsheet of invoices or contacts instead of typing them one by one. The feature has been in a closed beta with 40 customer accounts since Oct-06-2026. General availability (GA, release to all customers) is planned for **Dec-01-2026**.

The head of engineering asks you:

> "The go/no-go meeting is on Nov-24. I have a status update saying we are ready, but I want a memo built on the evidence. Tell me: go, no-go, or go with conditions. If there are conditions, make them checkable. Cite where every claim comes from."

**Audience:** the head of engineering, the product manager, the QA lead, the support lead and the security lead.

**Today's date for this project:** Nov-20-2026.

**Deliverable:** a go/no-go memo of one to two pages with:

1. A decision line: Go, No-go, or Go with conditions, with a confidence label.
2. Each release criterion (from L10) with its status, the evidence and a source ID.
3. Conditions that must be true before release, each one checkable (who, what, by when, how measured).
4. Risks if the team ships anyway, with likelihood and impact in words.
5. Where the sources disagree, and which source the memo trusts and why.
6. Open questions.

Every factual claim cites a source ID from the pack (L1 to L10). Numbers are illustrative.

---

## How to Use This Project

| Part | Chain step | What you write | Suggested time |
|---|---|---|---|
| A | Scope, Decompose | Prompts 1 and 2 | 15 min |
| B | Plan, Extract | Prompts 3 and 4 | 25 min |
| C | Verify | Prompt 5 | 20 min |
| D | Synthesise | Prompt 6 | 20 min |
| E | Review | Prompt 7 | 10 min |

Score the result with the rubric in [the evaluation areas README](../../exercises/evaluation-areas/README.md). Pass: 14 of 20 or more, no criterion at 0, Verification and Citations at 2 or more.

---

## Part A: Scope and Decompose

### A1. Scope (Write)

**Task:** Write a prompt that turns the head of engineering's request into a scoped question. State the audience, the purpose (a release decision on Nov-24 for Dec-01), the boundaries (Bulk CSV Import only, evidence dated on or before Nov-20-2026, the source pack only) and the depth (one to two pages).

```
[Your prompt here]
```

### A2. Decompose (Write)

**Task:** Write a prompt that splits the scoped question into sub-questions. Tell the AI to use the release criteria in L10 as the backbone (one sub-question per criterion), and to add sub-questions for customer impact and for gaps the criteria do not cover. Ask for success criteria and a stop condition.

```
[Your prompt here]
```

---

## Part B: Plan and Extract

### B1. Plan (Write)

**Task:** Write a prompt that maps each sub-question to source IDs, marks each source primary or secondary, gives its date, and flags sources that are summaries of other sources, older than the latest data on the same topic, or written by someone with a stake in the decision.

```
[Your prompt here]
```

### B2. Extract (Write)

**Task:** Write a prompt that fills an evidence log with the course columns, in this order:

`# | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S`

URL is "not in pack" for every row. Access date is today's date. Quotes are exact. Each figure the PM's update (L7) gives must get its own row, so it can be checked.

```
[Your prompt here]
```

---

## Part C: Verify

### C1. Verify (Write)

**Task:** Write a prompt that checks each claim in L7 against the underlying sources, finds the newest source on each topic, recomputes every rate from its raw counts, and gives each criterion a status (Met / Not met / Not yet known) with a confidence label.

```
[Your prompt here]
```

**Short answers:**

1. L7 says "100% of tests passing". Where does that figure come from, and what does the newest test report say?
2. What is the CI pass rate over the last 20 runs, and what figure would you get if you counted a run that passed on retry as green? Which does L10 ask for?
3. L7 gives an NPS of 45. Where does it come from, and what is the NPS from the full beta survey?

---

## Part D: Synthesise

### D1. Synthesise (Write)

**Task:** Write a prompt that produces the memo described in the brief. It must lead with the decision line, list each L10 criterion with status and source, turn every unmet criterion into a checkable condition or a reason for no-go, and say plainly where L7 disagrees with the data, without blaming a person.

```
[Your prompt here]
```

---

## Part E: Review

### E1. Review (Write)

**Task:** Write a critique prompt that scores the memo on the five rubric criteria, checks every citation and number against the pack, and checks that each condition names an owner, a date and a measure.

```
[Your prompt here]
```

---

## Source Pack

All sources are fictional and written for this project. Treat them as the only evidence. Numbers are illustrative.

**L1. QA regression test report, Bulk CSV Import, build 2.14.0-rc3. Published Nov-17-2026.**
> 412 test cases run. 398 passed, 9 failed, 5 blocked (pass rate 96.6 percent). Failures: 4 in retry handling (duplicate rows after a failed upload is retried), 3 in non-UTF-8 file handling, 2 in error-report download. Blocked: 5 tests need the 250,000-row test file, which times out before the test can finish.

**L2. QA regression test report, Bulk CSV Import, build 2.14.0-beta2. Published Oct-30-2026.**
> 260 test cases run. 260 passed (100 percent). Scope: happy-path imports of up to 10,000 rows in UTF-8. Retry, encoding and large-file suites were not yet written.

**L3. CI pipeline history, job "import-e2e", last 20 runs on the main branch, Nov-04-2026 to Nov-18-2026. Exported Nov-18-2026.**
> 20 runs: 14 passed first time, 6 failed. Of the 6 failures, 4 were in test_import_250k_rows (timeout) and 2 in test_retry_is_idempotent. 4 of the 6 failed runs passed when re-run without code changes (all 4 were test_import_250k_rows). The 2 test_retry_is_idempotent failures failed again on re-run.

**L4. Support ticket summary, Bulk CSV Import beta. Published Nov-18-2026.**
> 23 tickets from 17 of the 40 beta accounts, Oct-06 to Nov-17. By topic: 9 file encoding (accented names turned into symbols), 6 duplicate invoices after a retry, 5 import timed out on large files, 3 confusing error messages. 2 duplicate-invoice tickets were escalated because customers sent duplicate invoices to their own clients.

**L5. Performance test summary, Bulk CSV Import. Published Nov-13-2026.**
> Target: 100,000 rows imported in under 5 minutes. Results on the staging environment with one import at a time: 100,000 rows, median 3 minutes 10 seconds (met). 250,000 rows, median 14 minutes (no target set). Not tested: several imports at once. Of 1,150 files uploaded in the beta, 207 (18 percent) had more than 100,000 rows.

**L6. Security review note, Bulk CSV Import. Published Nov-14-2026.**
> H-1 (High): a crafted file name could write outside the upload folder (path traversal). Fix merged Nov-12; retest booked for Nov-24. M-1 (Medium): the downloadable error report can carry spreadsheet formulas from the customer's file (CSV formula injection). Open; fix planned for January 2027. Sign-off for release is given only when every High is fixed and retested.

**L7. Product manager's weekly status update, "Bulk CSV Import: ready for GA". Published Nov-19-2026.**
> We are green across the board for Dec-01. 100% of tests passing, CI is green at 90%, zero open bugs, security has signed off, and beta customers love it with an NPS of 45. Performance beats target. Recommend go.

**L8. Bug tracker export, project "Bulk CSV Import", open issues. Exported Nov-19-2026.**
> 7 open bugs. P1 (1): duplicate rows created when a failed import is retried. P2 (2): non-UTF-8 characters garbled on import; 250,000-row import times out. P3 (4): three error-message wording issues; one layout issue on the import summary page.

**L9. Beta customer survey results. Published Nov-16-2026.**
> Full survey, Nov-02 to Nov-13: 25 of 40 accounts responded. 11 promoters, 8 passives, 6 detractors (NPS 20). Earlier first-week pulse, Oct-12: 11 responses, 6 promoters, 4 passives, 1 detractor (NPS 45). Top request in comments: "fix duplicates before we rely on it".

**L10. Release criteria for new features, engineering handbook. Published Sep-01-2026.**
> A feature may go to GA only when: (1) no P1 bug is open; (2) the regression pass rate is at least 95 percent with no failed test in a core flow; (3) the feature's CI job passes first time in at least 95 percent of the last 20 runs; (4) security has signed off (every High fixed and retested); (5) the agreed performance target is met. Retry handling and file encoding are core flows for any import feature.
