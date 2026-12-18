# Case Study 1: Finding the Root Cause of a Flaky Test

**Role:** QA engineer
**Time:** 40 minutes
**Chain steps highlighted:** Decompose, Extract from logs, Verify (correlation vs cause)
**Evidence type:** source pack (CI logs, test code, release notes), no live search

> Everything here is fictional. "Lumen Shop" is a made-up web app. Numbers are illustrative.

---

## The situation

Priya is a QA engineer on Lumen Shop, a fictional online store. The end-to-end test
`checkout > applies discount code` fails on CI roughly one run in five and passes on every
laptop. The team has started to re-run failed jobs by habit. Her lead asks:

> "Can you find out why checkout is flaky and tell us what to fix?"

This is a research question, not a coding task: the answer must come from evidence (logs,
history, docs), not from a guess. Priya uses a tool that **reads files** she attaches and has a
long context, but she gives it **no live search**, because the evidence is all internal.

Before she starts, she removes anything private from the material
([Lesson 1.3](../modules/module-1-foundations/03-what-never-goes-into-a-prompt.md)): tokens in
environment dumps, real customer emails in fixtures, and internal hostnames in the logs
(replaced with `app.example.com`).

---

## Step 1: Scope

```
You are a research assistant helping a QA engineer.
Rewrite this question as a scoped question: "Why is checkout flaky?"

Context:
- Audience: QA lead and two developers on the checkout team
- Purpose: decide which fix to make first, this sprint
- Boundaries: time = last 30 days of CI runs; region = the CI pipeline only (not local runs);
  depth = one-page root-cause note
- Out of scope: other flaky tests, rewriting the test framework
- Evidence: SOURCE PACK ONLY (files I attach). Do not use outside knowledge as evidence.

Output (handoff format):
1. Scoped question in 2-3 sentences
2. Assumptions you made, as a list
Do not answer the question yet.
```

**Sample output**

```
1. Scoped question: Over the last 30 days of CI runs, what causes the end-to-end test
   "checkout > applies discount code" to fail intermittently, and which single change would
   remove most failures? The answer is a one-page note for the QA lead and checkout developers.
2. Assumptions:
   - "Flaky" means the same commit both passes and fails.
   - Local runs are only a comparison point, not evidence of the CI cause.
   - The attached files are complete for the 30-day window.
```

The third assumption matters. Priya checks it: the pack has 30 days of CI summaries but full
logs for only 12 failed runs. She tells the AI so in the next prompt.

---

## Step 2: Decompose

```
Split this scoped question into 5 sub-questions.

Scoped question: [PASTE SCOPE OUTPUT]
Note: full logs exist for only 12 failed runs; summaries exist for all 140 runs.

For each sub-question give: ID (Q1..Qn), the sub-question, and what a good answer looks like.
Sub-questions must not overlap and together must cover the scoped question.

Then state success criteria and a stop condition.
Output: table | ID | Sub-question | Good answer looks like |, then two short lists.
```

**Sample output**

| ID | Sub-question | Good answer looks like |
|----|--------------|------------------------|
| Q1 | How often does the test fail, and is the rate changing? | Fail rate per week from the run summaries |
| Q2 | At which step and with which error does it fail? | Error messages grouped, with counts, from the 12 full logs |
| Q3 | What differs between failing and passing runs? | Factors (runner, parallelism, time, data) compared across both groups |
| Q4 | What changed around the time failures started? | Commits, dependency or config changes with dates |
| Q5 | Which candidate cause explains the evidence best, and what test would confirm it? | One ranked cause with a confirming experiment |

- **Success criteria:** every failure group in Q2 is explained by one cause or marked unexplained.
- **Stop condition:** all 12 full logs read and one cause confirmed by an experiment, or the
  sprint's two-day budget used.

---

## Step 3: Plan

```
Create a research plan before gathering anything.

Sub-questions: [PASTE DECOMPOSE TABLE]
Available sources (pack index):
- S1 ci-summary-30d.csv (run id, date, runner, result, duration)
- S2 logs/run-0412 ... run-0519 (12 full failed-run logs)
- S3 checkout.spec.ts (the test)
- S4 git-log-checkout-30d.txt
- S5 release notes of the fictional UI library "Petal UI" 4.2 (vendor doc)
- S6 team wiki page "Known flaky tests" (last edited 8 months ago)

For each sub-question list sources (Primary/Secondary) and order of work.
Flag sources older than 6 months and sources with a commercial interest.
Output: table | Sub-question | Sources | Primary/Secondary | Notes |
```

**Sample output (excerpt)**

| Sub-question | Sources | P/S | Notes |
|---|---|---|---|
| Q1 | S1 | P | Count by week |
| Q2 | S2 | P | Read logs one at a time (context) |
| Q3 | S1, S2 | P | Compare runner, worker count, time of day |
| Q4 | S4, S5 | P, P | S5 is a vendor doc: describes its own change |
| Q5 | all | | After Verify |

Flags: S6 is 8 months old and predates the failures. Treat as background only.

---

## Step 4: Gather

With a source pack, "gather" means reading each file in a controlled order. The 12 logs are long,
so Priya feeds them **one or two at a time** with the same extraction prompt
([Lesson 4.3](../modules/module-4-gathering/03-long-documents-and-context.md)), then merges the
partial logs. She also asks the AI to compute the weekly fail rate from S1.

```
From S1 only, give the fail rate of "checkout > applies discount code" per ISO week, and the
fail rate per runner type. Show the counts, not only percentages. Do not estimate missing weeks.
```

**Sample output**

```
Week 44: 2/34 failed   Week 45: 7/36   Week 46: 8/35   Week 47: 9/35
Runner "small" (2 vCPU): 23/88 failed. Runner "large" (8 vCPU): 3/52 failed.
```

---

## Step 5: Extract to the evidence log

```
Read the sources below and fill an evidence log.
Sub-questions: Q1-Q5 as above.
Sources: S2 run-0412 and run-0418 (attached), S4, S5.
Access date: 2026-12-10

Columns: # | Sub-q | Claim | Quote (exact words) | Source | URL (or "pack") | Publication date | Access date | P/S
Rules: quote exactly; one claim per row; use only the sources given; if none, write "No evidence found".
```

**Evidence log (excerpt, merged after all logs)**

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|-------|-------|-------|--------|-----|------------------|-------------|-----|
| 1 | Q1 | Fail rate rose from week 45 | "Week 44: 2/34 ... Week 45: 7/36" | S1 ci-summary | pack | 2026-12-08 | 2026-12-10 | P |
| 2 | Q2 | 10 of 12 failures time out waiting for the discount total | "Timed out 5000ms waiting for locator('[data-test=total]') to have text '$45.00'" | S2 run-0412 (and 9 others) | pack | 2026-11-05 | 2026-12-10 | P |
| 3 | Q2 | 2 of 12 failures are a network error to the payment sandbox | "ECONNRESET sandbox.example.com" | S2 run-0466, run-0501 | pack | 2026-11-19 | 2026-12-10 | P |
| 4 | Q3 | Failures cluster on small runners | "Runner small: 23/88 failed" | S1 | pack | 2026-12-08 | 2026-12-10 | P |
| 5 | Q4 | Petal UI upgraded to 4.2 in week 45 | "chore: bump petal-ui 4.1.3 -> 4.2.0" | S4 git log | pack | 2026-11-03 | 2026-12-10 | P |
| 6 | Q4 | Petal UI 4.2 animates number changes | "Number fields now animate between values over 600ms by default." | S5 release notes | example.com/petal-ui/4.2 | 2026-10-28 | 2026-12-10 | P |
| 7 | Q3 | Test asserts text right after clicking Apply | "await apply.click(); await expect(total).toHaveText('$45.00')" | S3 spec | pack | 2026-09-14 | 2026-12-10 | P |

Two error groups appear in Q2. That is a useful early finding: there may be **two causes**, not one.

---

## Step 6: Verify

```
Verify this evidence log. Today is 2026-12-10.
Evidence log: [PASTE]

For each row: recency, contradiction, cross-check, citation check (quote the matching words),
confidence label with reason.
Then: for every causal statement, say whether the evidence shows cause or only correlation,
and propose one experiment that would separate them.
Output: the log plus | Outdated? | Contradiction | Cross-check | Confidence |, then the cause list.
```

**Sample output (excerpt)**

```
Row 4 (small runners): Correlation only. Small runners also run 4 parallel workers vs 2 on
large runners (S1 column "workers"). Either factor could cause the slowdown. Confidence: Medium.
Row 5 + 6 (Petal UI 4.2 animation): Timing matches row 1. Mechanism plausible: the total
reaches "$45.00" only after 600ms of animation; on a slow runner the 5000ms wait should still
be enough, so animation alone does not explain timeouts. Confidence: Low as sole cause.
Experiment: run 50 times on small runners with animation disabled, 50 with it enabled.
```

### What went wrong, and how verification caught it

The first draft of the synthesis (Priya ran it early, out of curiosity) said:

> "Root cause: small CI runners are too slow. Fix: move the job to large runners."

The Verify step rejected that sentence. Row 4 is a **correlation**: the same runners also run
more parallel workers, and the log rows did not show slowness on its own. Reading the 12 logs
again with this question in mind, the AI quoted a line Priya had skipped:

> "Total text was '$44.99' ... '$45.00' expected"

The animation in Petal UI 4.2 counts the number up and, under CPU load, a rounding step lands
on `$44.99` and **stays there** until the next repaint. A cross-check in the vendor's issue
tracker (S7, added to the pack) confirmed it:

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|-------|-------|-------|--------|-----|------------------|-------------|-----|
| 8 | Q5 | Known rounding bug in animated numbers under load, fixed in 4.2.2 | "Animated values may settle one step early when frames are dropped. Fixed in 4.2.2." | S7 Petal UI issue #1180 | example.com/petal-ui/issues/1180 | 2026-11-21 | 2026-12-11 | P |

The experiment then confirmed it (illustrative counts): animation disabled, 0/50 failures;
enabled, 11/50 on small runners. Moving to large runners would have hidden the bug, not fixed it.

---

## Step 7: Synthesise

```
Using only the verified evidence log, answer the scoped question.
Write: answer (2-3 sentences); findings grouped by sub-question with row IDs; trade-offs;
confidence; open questions. Cite a row ID after every factual claim. Separate the two failure
groups. Do not summarise each source in turn.
```

## Step 8: Review

```
Act as a sceptical senior developer. Critique this root-cause note:
- Is any claim not backed by a row ID?
- Is any correlation presented as a cause?
- Is there a simpler explanation not ruled out?
- Would the proposed fix remove the failures, or hide them?
List problems by severity, then suggest edits.
```

The reviewer flagged one gap: the two network failures (row 3) were "explained" by a sentence
with no row ID. Priya changed it to "unexplained, 2 of 12, tracked separately".

---

## Final deliverable

> **Root-cause note: `checkout > applies discount code` (CI, Nov 1 to Dec 8)**
>
> **Answer.** 10 of 12 inspected failures come from a rounding bug in the animated total of
> Petal UI 4.2.0, which shows `$44.99` instead of `$45.00` when frames are dropped under CPU load
> (rows 2, 6, 8). Failures started the week of the upgrade (rows 1, 5). The fix is to upgrade to
> Petal UI 4.2.2, which the vendor says fixes it (row 8), and to disable animations in test builds.
>
> **Why not "move to large runners".** Small runners fail more (row 4), but that only makes the
> bug more likely; it does not remove it. Experiment: 0/50 failures with animation off (illustrative).
>
> **Unexplained.** 2 of 12 failures are network resets to the payment sandbox (row 3). Tracked
> as a separate item.
>
> **Confidence:** High for the main cause (primary sources, vendor fix note, experiment).
> Low for the network failures (two samples).
>
> **Would change the answer:** failures continuing after the 4.2.2 upgrade with animation off.

---

## Lessons from this case

| Moment | Lesson |
|--------|--------|
| Assumption "pack is complete" was false | Check scope assumptions before decomposing ([2.1](../modules/module-2-question-framing/01-scoping-the-question.md)) |
| Two error groups in Q2 | Let the evidence split the question ([2.2](../modules/module-2-question-framing/02-decomposing-into-sub-questions.md)) |
| "Slow runners" looked like the cause | Ask Verify to separate correlation from cause ([5.2](../modules/module-5-verification/02-cross-checking-and-contradictions.md)) |
| Logs read one at a time | Long documents need chunking ([4.3](../modules/module-4-gathering/03-long-documents-and-context.md)) |

---

## Try it yourself

**Variant:** the same test, but the audience is a **product manager** who must decide whether to
delay a release. Change only the Scope step:

```
- Audience: product manager, non-technical
- Purpose: decide whether the flaky test blocks the Friday release
- Depth: five bullet points, no stack traces
```

Run the chain again on a flaky test from your own project (or invent a pack of three logs).

**Expected outcome:**
- Sub-questions shift toward risk: "Does the flake hide a real customer bug?"
- The deliverable answers "block or ship" with a confidence label.
- At least one finding is labelled correlation, not cause.

---
**Next case:** [Choosing a library](02-developer-library-choice.md)
