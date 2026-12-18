# Case Study 2: Choosing a Library for a Service

**Role:** Developer
**Time:** 45 minutes
**Chain steps highlighted:** Plan, Query design, Verify (recency, vendor claims)
**Evidence type:** live web search with citations, plus a small benchmark of our own

> Everything here is fictional. "Northwind Logistics", "Relay", "Quay" and "Tasklet" are made
> up. URLs use example.com. Numbers are illustrative.

---

## The situation

Sam is a backend developer at Northwind Logistics (fictional). The order service sends a
confirmation email, updates stock and calls a shipping partner after every order. Today it
does this inside the web request, and slow partners make checkout slow. The team wants a
**background job queue**. Three open-source libraries are on the table: **Relay**, **Quay** and
**Tasklet**. Sam's lead asks:

> "Which job queue should we use? Pick one by Friday."

Sam's tool **has web search and shows citations**. That is useful, and dangerous: the web is
full of old blog posts and vendor marketing. This case is about keeping both under control.

---

## Step 1: Scope

```
You are a research assistant helping a backend developer.
Rewrite this question as a scoped question: "Which job queue should we use?"

Context:
- Audience: backend team lead and two developers
- Purpose: choose one library to adopt this quarter for the order service
- Boundaries: language = our service's language; we already run a Redis-compatible store
  and a Postgres database; load = about 50 jobs per second at peak (our own estimate);
  time = sources from the last 18 months; depth = one-page comparison plus a recommendation
- Must-haves: retries with backoff, delayed jobs, survives a worker crash without losing jobs
- Out of scope: hosted queue services, rewriting the service
- Evidence: live search allowed; vendor pages count as the vendor's claim, not fact

Output: 1. scoped question  2. assumptions. Do not answer yet.
```

**Sample output**

```
1. Which of Relay, Quay and Tasklet best meets our must-haves (retries with backoff, delayed
   jobs, no job loss on worker crash) at about 50 jobs/second on infrastructure we already run,
   judged on sources from the last 18 months, for a one-page team recommendation?
2. Assumptions:
   - "No job loss" means at-least-once delivery; duplicates are acceptable if jobs are idempotent.
   - All three support our language (to verify).
   - Maintenance health matters as much as features for a multi-year choice.
```

Assumption 1 is a design decision hiding in a research question. Sam confirms it with the lead
before going on: yes, duplicate emails are acceptable if rare, lost orders are not.

---

## Step 2: Decompose

```
Split this scoped question into 6 sub-questions. [PASTE SCOPE]
For each: ID, sub-question, what a good answer looks like.
Then success criteria and a stop condition.
```

**Sample output**

| ID | Sub-question | Good answer looks like |
|----|--------------|------------------------|
| Q1 | Does each library support our language and our existing store? | Yes/no per library, from its own docs |
| Q2 | How does each handle retries, backoff and delayed jobs? | Feature and config name, from docs |
| Q3 | What happens to a running job when a worker crashes? | The documented delivery guarantee |
| Q4 | Can each handle about 50 jobs/second on modest hardware? | Independent benchmark, or our own test |
| Q5 | How healthy is each project (releases, maintainers, open issues)? | Dates and counts from the repository |
| Q6 | What problems do real users report? | Recurring issues with links |

- **Success criteria:** every cell of a 3 x 6 matrix filled with a primary source, or marked unknown.
- **Stop condition:** matrix filled, or 25 searches used, or Friday noon.

---

## Step 3: Plan

```
Create a research plan before gathering anything.
Sub-questions: [PASTE TABLE]
Tool capabilities: web search with citations, can open URLs.

For each sub-question: sources to use first (Primary/Secondary), queries, order of work.
Primary = the project's own docs, changelog and repository. Secondary = blogs, forums, comparisons.
Flag sources older than 18 months and sources written by a project's sponsor company.
Output: table | Sub-question | Sources | P/S | Queries | Notes |
```

**Sample output (excerpt)**

| Sub-question | Sources | P/S | Queries | Notes |
|---|---|---|---|---|
| Q3 | Each project's docs on "acknowledgement" or "visibility timeout" | P | `"Relay" job lost worker crash`, `Quay "at-least-once"` | Docs wording varies: search for synonyms |
| Q4 | Independent benchmarks; else our own | S, then P | `Tasklet benchmark jobs per second 2026` | Vendor benchmarks flagged |
| Q5 | Repository release page | P | (open directly) | Count releases in last 12 months |
| Q6 | Issue trackers, forums | S | `Quay problems`, `Relay "memory leak"` | Look for disagreement on purpose |

Notes: Quay is sponsored by a company that sells a hosted version. Its blog is a vendor source.

---

## Step 4: Gather (query design)

Sam uses the Query template for Q3, the hardest sub-question
([Lesson 3.2](../modules/module-3-research-planning/02-search-query-design.md)).

```
Write search queries for this sub-question: "What happens to a running job when a worker
crashes, for Relay, Quay and Tasklet?"
Context: [SCOPED QUESTION]
Give 5 queries: broad, exact terms, primary-source aimed, date range (2025-2026), disagreement.
For each: expected result and failure sign.
```

**Sample output**

| # | Query | Expected result | Failure sign |
|---|-------|-----------------|--------------|
| 1 | Relay worker crash job lost | Docs page on reliability | Only tutorials |
| 2 | "visibility timeout" Tasklet | Config reference | No hits: different term used |
| 3 | site:docs.quay.example.com acknowledgement | Official guarantee | Marketing page only |
| 4 | Quay at-least-once 2025..2026 | Recent discussion | Posts before 2025 |
| 5 | Relay "lost jobs" issue | Bug reports | None (good, or poor query) |

Sam runs the searches in loops ([Lesson 4.1](../modules/module-4-gathering/01-iterative-search-loops.md)):
after each round, he asks which cells of the matrix are still empty and searches only for those.

---

## Step 5: Extract to the evidence log

```
Read the pages below and fill an evidence log.
Sub-questions: Q1-Q6. Access date: 2026-12-02.
Columns: # | Sub-q | Claim | Quote (exact words) | Source | URL | Publication date | Access date | P/S
Rules: quote exactly; one claim per row; only these pages; "No evidence found" where none.
```

**Evidence log (excerpt)**

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|-------|-------|-------|--------|-----|------------------|-------------|-----|
| 1 | Q3 | Relay re-queues jobs whose worker stops heartbeating | "Jobs held by a worker that misses 3 heartbeats are returned to the queue." | Relay docs, Reliability | relay.example.org/docs/reliability | 2026-06-10 | 2026-12-02 | P |
| 2 | Q3 | Tasklet removes a job when it is fetched by default | "By default, jobs are acknowledged on fetch. Enable late_ack for at-least-once." | Tasklet docs, Config | tasklet.example.net/config | 2026-03-02 | 2026-12-02 | P |
| 3 | Q4 | Quay handles 10,000 jobs/second | "Quay processes over 10,000 jobs per second." | Quay company blog | quay.example.com/blog/fast | 2026-05-15 | 2026-12-02 | S |
| 4 | Q5 | Relay had 9 releases in the last 12 months | "v3.4.0 ... v3.12.1" (release list) | Relay repository | relay.example.org/releases | 2026-11-20 | 2026-12-02 | P |
| 5 | Q5 | Tasklet last release 14 months ago | "v1.9.0 released 2025-10-01" | Tasklet repository | tasklet.example.net/releases | 2025-10-01 | 2026-12-02 | P |
| 6 | Q6 | Users report Quay memory growth with delayed jobs | "Memory climbs steadily when many delayed jobs are scheduled" | Quay issue #2231 | quay.example.com/issues/2231 | 2026-08-30 | 2026-12-02 | S |
| 7 | Q2 | Relay supports exponential backoff | "retry: { attempts, backoff: 'exponential' }" | Relay docs, Retries | relay.example.org/docs/retries | 2026-06-10 | 2026-12-02 | P |

---

## Step 6: Verify

```
Verify this evidence log. Today is 2026-12-02.
For each row: recency (older than 18 months or superseded?), contradiction, cross-check,
citation check (quote the matching words from the page), confidence label.
List marketing claims separately. List claims you could not check.
```

**Sample output (excerpt)**

```
Row 2: Citation check passed. Note: this is a default, not a limit. Tasklet meets the
must-have only with late_ack enabled. Confidence: High.
Row 3: Marketing claim (company blog, no test setup given). Not cross-checked. Confidence: Low.
Do not use for Q4.
Row 5: Not outdated as a source, but the fact it records is a risk signal for Q5.
Row 6: Issue open, 14 comments, maintainer reply "investigating". Status unresolved. Medium.
```

### What went wrong, and how verification caught it

In the first gather loop, the tool returned a well-written comparison article, "Relay vs Quay vs
Tasklet", and the AI drafted this row:

> "Tasklet supports delayed jobs natively since v2.0."

The citation check failed in two ways. First, the article was dated **2024-02** (older than the
18-month boundary). Second, opening the Tasklet release page showed the latest version is
**1.9.0**: there is no v2.0. The article described a planned roadmap item as if it had shipped,
and the AI copied it. The row was removed and replaced:

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|-------|-------|-------|--------|-----|------------------|-------------|-----|
| 8 | Q2 | Tasklet has no built-in delayed jobs; docs suggest a scheduler add-on | "Delayed execution is not built in. See the tasklet-scheduler extension." | Tasklet docs, FAQ | tasklet.example.net/faq | 2026-03-02 | 2026-12-02 | P |

Lesson: a secondary source can be confident and wrong. The project's own release list is the
primary source for "what exists today" ([Lesson 5.3](../modules/module-5-verification/03-recency-and-dates.md)).

### Filling Q4 with our own evidence

No independent benchmark was found, and the vendor claim (row 3) was set aside. Sam ran a small
test: 50 jobs/second for 30 minutes per library on one staging worker, then killed the worker
mid-run. He logged the results as primary evidence with "pack" as the URL. Illustrative
results: all three kept up with the load; after the kill, Relay lost 0 jobs, Quay lost 0,
Tasklet lost 37 with default settings and 0 with `late_ack` on.

---

## Step 7: Synthesise

```
Using only the verified evidence log, answer the scoped question.
Write: answer; a comparison matrix (rows = libraries, columns = Q1-Q6, each cell with row IDs);
trade-offs and risks; confidence; open questions.
Leave out Low confidence claims or label them. Do not summarise each source in turn.
```

**Sample matrix**

| | Language + store (Q1) | Retries, delay (Q2) | Crash safety (Q3) | 50 jobs/s (Q4) | Health (Q5) | User issues (Q6) |
|---|---|---|---|---|---|---|
| Relay | Yes [r9] | Both built in [r7] | Re-queues [r1, test] | Yes [test] | 9 releases/yr [r4] | None major found |
| Quay | Yes [r10] | Both built in [r11] | Re-queues [r12, test] | Yes [test] | 6 releases/yr [r13] | Memory with delays, open [r6] |
| Tasklet | Yes [r14] | Retries; delay needs add-on [r8] | Only with late_ack [r2, test] | Yes [test] | Last release 14 months ago [r5] | Not searched further |

## Step 8: Review

```
Act as the team lead who must live with this choice for three years. Critique the memo:
unsupported claims, missing risks, and anything that would change the recommendation.
```

The review asked one hard question: "Relay looks best on paper. Who maintains it?" Sam added a
row on maintainers (two active, one company sponsor) and an exit plan: keep job code behind one
interface so a later switch is a contained change.

---

## Final deliverable

> **Recommendation: adopt Relay for the order service.**
>
> Relay meets all three must-haves out of the box: exponential retries and delayed jobs [r7],
> and re-queueing jobs from crashed workers [r1], confirmed by our own kill test (0 lost,
> illustrative). It is actively released [r4].
>
> **Quay** is a close second, but delayed jobs are central to our use (shipping retries) and an
> open issue reports memory growth with many delayed jobs [r6].
>
> **Tasklet** needs an add-on for delays [r8], loses jobs by default on a crash [r2], and has
> not released in 14 months [r5].
>
> **Discarded evidence:** a vendor speed claim [r3] and a 2024 article describing an unreleased
> Tasklet version.
>
> **Confidence:** Medium-High. Our load test was short and on one worker.
> **Would change the answer:** Quay fixing issue #2231, or Relay losing its active maintainers.

---

## Lessons from this case

| Moment | Lesson |
|--------|--------|
| "No job loss" needed a definition | A scope assumption can be a design decision ([2.1](../modules/module-2-question-framing/01-scoping-the-question.md)) |
| Docs used different words for the same idea | Query for synonyms ([3.2](../modules/module-3-research-planning/02-search-query-design.md)) |
| Vendor blog speed claim | Marketing is a claim, not evidence ([5.1](../modules/module-5-verification/01-source-credibility.md)) |
| Article described an unreleased version | Check "what exists" at the primary source ([5.4](../modules/module-5-verification/04-hallucination-and-citation-checks.md)) |
| No independent benchmark | Your own small test is primary evidence |

---

## Try it yourself

**Variant:** change one boundary. The service must run **without** a Redis-compatible store
(Postgres only). Re-run from Step 1.

**Expected outcome:**
- Q1 becomes the deciding sub-question and may remove options.
- New queries target "Postgres-backed" queues.
- The matrix gains a column on database load, and the recommendation may change.

---
**Previous case:** [Flaky test root cause](01-qa-flaky-test-root-cause.md) | **Next case:** [Build vs buy memo](03-manager-build-vs-buy.md)
