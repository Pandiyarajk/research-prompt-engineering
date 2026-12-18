# Module 7: Chaining Patterns

## Lesson 3: Research Agents and Orchestration (optional, advanced)

---

## 🎯 Lesson Overview

**Time Required:** 50 minutes
**Difficulty:** Advanced (optional track)
**Prerequisites:** Modules 1 to 6, Module 7 Lessons 1 and 2

Some AI tools can do more than answer one prompt. They can run searches, open pages, read files and decide
their next step on their own, and some can run several such tasks at once. This lesson calls a tool used
that way a **research agent**, and running several of them on parts of one question **orchestration**.
Agents can save hours on wide questions. They can also produce a confident, well-formatted answer built on
claims nobody checked. This lesson shows when an agent helps, how to brief one, and how to merge and verify
what several of them return.

This lesson is optional. Every later module and capstone can be done with the manual chain.

---

## 📚 Agents in the Research Chain

An agent is not a new step in the chain. It is a different way of **running** a step, or a stretch of
steps, usually Gather and Extract.

```
┌──────────────────────────────────────────────────────────────────────┐
│  ORCHESTRATION: ONE QUESTION, SEVERAL SUB-RESEARCHERS                │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│              Research brief + plan table (you)                       │
│                          │                                           │
│          ┌───────────────┼───────────────┐                           │
│          ▼               ▼               ▼                           │
│   ┌────────────┐  ┌────────────┐  ┌────────────┐                     │
│   │ Agent A    │  │ Agent B    │  │ Agent C    │   each: one         │
│   │ Q1, Q2     │  │ Q3         │  │ Q4         │   sub-question set, │
│   │ search,    │  │ search,    │  │ read pack  │   same evidence-log │
│   │ extract    │  │ extract    │  │ extract    │   format, own IDs   │
│   └─────┬──────┘  └─────┬──────┘  └─────┬──────┘                     │
│         └───────────────┼───────────────┘                            │
│                         ▼                                            │
│              MERGE (mechanical: combine logs, keep IDs)              │
│                         ▼                                            │
│              VERIFY (cross-check across agents, citation check)      │
│                         ▼                                            │
│              Synthesise ──► Critique loop (Lesson 2) ──► you         │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

You keep the steps that need judgement: scoping, planning, the final verify and the decision. Agents take
the wide, repetitive work.

### When an agent helps

| Helps | Does not help |
|---|---|
| Many sources to search or read (dozens of pages, a folder of documents) | A narrow question with three known sources |
| Sub-questions that are independent of each other | Sub-questions where each depends on the last answer |
| The output can be checked: quotes, URLs, row IDs | The output is a judgement you cannot trace |
| You have a clear handoff format to give it | You do not yet know what you are looking for (scope first) |
| Time matters more than the cost of extra runs | Budget is tight and a manual chain is fast enough |

### When several parallel sub-researchers help

Run several agents at once only when the sub-questions are **independent**: the answer to Q3 does not
change what to search for in Q1. Good splits:

- **By sub-question:** Agent A takes Q1 and Q2, Agent B takes Q3.
- **By source type:** one agent reads official documentation, another reads independent reviews. This
  also gives you independent cross-checks for free.
- **By option:** in a comparison, one agent per option, all using the same criteria.

A poor split is "by page of search results" or any split where agents will find the same sources and
return duplicate claims with different IDs.

### Failure modes

| Failure | What it looks like | Why it happens |
|---|---|---|
| **Confident merging of unverified claims** | The merged report states a claim as fact; it came from one agent and one weak source | The merge step treats all agent output as equally checked |
| **Fabricated or wrong citations** | A URL that does not open, or a page that does not contain the quote | Agents summarise and paraphrase while moving fast |
| **Scope drift** | An agent researched an interesting side topic | The brief did not say what was out of scope |
| **Duplicate evidence counted as agreement** | "Three sources agree"; all three copy one press release | Agents searched the same web and the merge did not check independence |
| **Silent gaps** | A sub-question with no rows, not reported | The agent's format had no "No evidence found" rule |
| **Format drift** | Agent B returns prose; the merge fails or guesses | Each agent got a different or loose output format |
| **Runaway effort** | Many searches, little new evidence | No stop condition or budget in the brief |

The first failure is the most dangerous. A merged report reads as if one careful researcher wrote it, so
the reader assumes everything in it was checked.

---

## 🔑 Rules for Briefing and Merging Agents

| Rule | Why |
|---|---|
| Brief every agent with the research brief, its sub-questions and the exact evidence-log format | Outputs can be merged without guessing |
| Give each agent an ID prefix (A-R1, B-R1) | Merged rows keep their origin |
| State what is out of scope and the stop condition, with a budget | Prevents drift and runaway effort |
| Require exact quotes and a URL or file ID for every row | Citations can be checked after the merge |
| Require "No evidence found" rows | Gaps survive the merge |
| Merge mechanically first; judge later | Merging and verifying are different jobs |
| Verify across agents before synthesis | Agreement between agents is not a cross-check unless the sources are independent |
| A human spot-checks the rows that decide the answer | The cost of a wrong key claim is highest |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt (agent brief)

```
Research everything about whether we should switch our test reports to
format X and write me a report.
```

**What goes wrong:**

- No scope, so the agent may research history, vendors, opinions and unrelated tools.
- No format, so it returns a polished essay with a few links at the end.
- No stop condition, so it runs until some internal limit.
- Nothing marks which claims came from which source, so you cannot verify them.

### ✅ Strong Prompt (agent brief)

```
You are sub-researcher B in a team of three. You only gather and
extract. You do not recommend.

RESEARCH BRIEF (do not change): [PASTE]
Your sub-questions: Q3, Q4. Ignore the others.
Out of scope: [LIST]. Vendor marketing pages may be read but every row
from them is marked "vendor" in the Claim column.

Method:
- Search or read as needed. Prefer primary sources (official docs,
  standards, the project's own repository or changelog).
- Stop when each of your sub-questions has 2 rows from independent
  sources, or after [N] searches, whichever comes first.

Output: one evidence-log table, columns exactly:
# | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S
- Row IDs: B-R1, B-R2, ...
- Quote: exact words from the page. No quote, no row.
- For a sub-question with no evidence: one "No evidence found" row.
Then one line: SEARCHES USED: <n>. STOPPED BECAUSE: <criteria met |
budget used | sources exhausted>.
```

### ✅ Strong Prompt (merge, mechanical)

```
Merge these evidence logs into one. Do not judge, summarise or drop rows.

Logs: [PASTE A, B, C]

1. Keep every row and its original ID (A-R1, B-R3, ...).
2. Add a column "Same source as": if two rows cite the same URL or the
   same original document, list the other row IDs.
3. Add a column "Agents agreeing": for each claim, the IDs of rows from
   other agents that make the same claim, or "none".
4. Keep all "No evidence found" rows.
5. Output the table, then: COVERAGE per sub-question, and a list of
   rows with a missing URL or quote.
```

### ✅ Strong Prompt (verify after merge)

```
Verify the merged log. Today is [DATE].
For each row: run the Verify template checks (recency, contradiction,
cross-check, citation, confidence).
Extra rules for agent output:
- Two rows citing the same source, or sources that copy each other, are
  ONE source for cross-checking. Agreement between agents is not a
  cross-check by itself.
- Any row whose URL or quote cannot be confirmed: confidence Low, and
  put it on the caveat list.
- List the 5 rows that most affect the answer, for a human spot-check.
```

**Why they work:**

- The agent brief limits the agent to gathering, with a format, a scope and a stop condition.
- ID prefixes and "Same source as" let you see where agreement is real and where it is an echo.
- Merge and verify are separate, so the merge cannot quietly promote claims.
- The human spot-check list puts your limited time on the rows that matter.

---

## 🛠️ Worked Example 1 (technical): Three sub-researchers on a test-reporting format

**Scoped question:** "Should the fictional Fabrikam Software QA team move its CI test results from a
custom spreadsheet export to an open, widely supported test-report file format, so results can be shown
in its CI system and a test management tool? Decision this quarter."

The plan splits by source type, so the agents give independent evidence:

| Agent | Sub-questions | Sources |
|---|---|---|
| A | Q1 (which open formats exist), Q2 (which tools read them) | Official docs and specifications |
| B | Q3 (migration effort reported), Q4 (known limitations) | Independent articles, issue trackers |
| C | Q1, Q2, Q4 | The team's own CI system docs and test tool docs (file pack) |

### Merged log (shortened)

| # | Sub-q | Claim | Source | Same source as | Agents agreeing |
|---|---|---|---|---|---|
| A-R2 | Q2 | The CI system reads format F natively | Spec page | none | C-R1 |
| C-R1 | Q2 | The CI system reads format F natively | CI docs (pack) | none | A-R2 |
| B-R4 | Q4 | Format F has no standard field for attachments | Blog post | B-R5 | none |
| B-R5 | Q4 | Format F lacks attachments | Forum answer | B-R4 (forum quotes the blog) | none |
| B-R7 | Q3 | "Migration took two days" | Article | none | none |
| A-R5 | Q1 | No evidence found | n/a | n/a | n/a |

### Verify output (shortened)

```
A-R2 + C-R1: two independent primary sources agree. High.
B-R4 + B-R5: same original source (forum quotes blog). Counts as ONE
  secondary source. Not cross-checked. Medium at best; the spec (A)
  was not searched for attachments. Caveat list.
B-R7: one team's experience, different stack. Low. Caveat list.
A-R5: Q1 partly a gap: agent A did not list alternatives.
SPOT-CHECK (human): A-R2, C-R1, B-R4.
```

The spot-check found that the attachments claim was out of date: the current specification page has an
optional field for attachments. The merged report, written before verify, had said "Format F cannot carry
screenshots" as a plain fact, because two rows "agreed". That is confident merging of unverified claims,
caught by the "same source" column and one human check.

### What went into the memo

The memo said "go", with the attachment question marked resolved (spec, primary) and migration effort
marked Low confidence (one report, different stack), plus a pilot to measure it.

---

## 🛠️ Worked Example 2 (general): Comparing three towns for a family move

**Scoped question:** "For a family with two school-age children, which of three fictional towns
(Harbourton, Ashby, Lakemere) best fits on schools, commute to the city centre and rent, using public
information from the last two years?"

### The split

One agent per town, all with the same criteria and format:

```
You are sub-researcher for [TOWN] only.
Criteria (fixed): school inspection results (official reports only),
commute time to the city centre at 8am (official timetable), median
rent for a 3-bedroom home (official statistics or a named listings
summary, with its date).
Output: evidence-log rows with prefix [TOWN INITIAL]-R. "No evidence
found" for any criterion you cannot source. Stop after [N] searches.
Do not compare with other towns. Do not recommend.
```

### What came back (illustrative)

- Harbourton: all three criteria sourced from official pages.
- Ashby: rent came from one listings site, undated.
- Lakemere: commute "about 35 minutes" with no source; the agent had estimated it from distance.

### Merge and verify

The merge kept all rows. Verify flagged Ashby's rent as Low (undated) and Lakemere's commute as having no
quote, so it was dropped to Low and put on the caveat list. The comparison matrix (Module 6, Lesson 2)
then showed two "Low" cells and one "no evidence" cell.

**What you learned:** splitting by option makes comparisons fair, but each agent's weak spot is different.
The merge must show them all side by side, not average them away. The family checked the Lakemere
timetable themselves in five minutes.

---

## 🌍 Real-World Scenario

**Role:** a grants coordinator at a fictional charity, "Riverside Food Network".

**Context:** The coordinator must find funding programmes the charity could apply to in the next six
months. Her tool can run several search tasks in parallel, so she briefs four sub-researchers, one per
funder type: local government, national government, private foundations and corporate programmes.

### What went wrong first

Her brief said: "Find grants for food charities, with deadlines and amounts." Each agent returned a list.
She asked the tool to merge them into one table and sort by deadline. The table looked complete: 23
programmes, each with an amount and a deadline.

When she started applications, she found:

- Four programmes had closed the year before. The agents had found old pages.
- Two "different" programmes were the same fund, listed by two agents under different names.
- One amount was the fund's total budget, not the maximum grant per charity.
- Three deadlines had no source at all. The merge had kept the value and dropped the empty URL column.

The merged table had made every row look equally reliable.

### The fix: a strict brief, a mechanical merge and a verify step

```
For each programme give one row:
ID | Programme | Funder | Max grant per applicant (quote) | Deadline
(quote) | Eligibility for food charities (quote) | URL | Page date or
"undated" | Access date
Rules: quotes are exact. If the page does not show the deadline for the
next round, write "No current deadline found". Only the funder's own
page counts for amount and deadline.
```

The merge added a "Same funder as" column and dropped nothing. The verify step marked every row with an
undated page or a deadline before today as "Check". Of the 23 rows, 9 were marked "Check" (illustrative).

### Outcome

She called or emailed the funders on the "Check" list, which took an afternoon instead of discovering
problems one application at a time. The final list had 14 open programmes with sourced amounts and
deadlines. The agents saved her the searching; the verify step saved her from trusting it. (Charity,
funders and figures are fictional.)

**What this shows:** a merged table hides its weakest rows. Keep origin, keep quotes, and verify after the
merge, not before.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Using an agent before scoping | Wide, unfocused output | Scope and plan by hand first; brief the agent with them |
| Letting agents recommend | Several conflicting recommendations to reconcile | Agents gather and extract only |
| Different output formats per agent | Merge fails or guesses | One evidence-log format and an ID prefix per agent |
| Treating agent agreement as cross-checking | An echo counted as confirmation | "Same source as" column; independence check in verify |
| Merge step that also judges | Weak rows promoted to facts | Merge mechanically, verify separately |
| No stop condition or budget | Long runs, little new evidence | Criteria-met or N-search stop in every brief |
| No human spot-check | One wrong key claim decides the answer | Verify lists the top rows for a human to open |
| Splitting dependent sub-questions | Agents search for the wrong thing | Run dependent steps in order; parallelise only independent ones |

---

## 📝 Exercises

### Exercise 1: Is an agent worth it?

Take three research questions from your own work. For each, use the "helps / does not help" table to say
whether an agent, parallel sub-researchers, or the manual chain fits best.

**Expected outcome:** one line per question with the choice and the deciding reason.

### Exercise 2: Brief and merge

Write agent briefs for two sub-researchers on one question, split by source type. Run them (or, if your
tool cannot, run each brief by hand in a separate session). Merge with the mechanical merge prompt.

**Expected outcome:** one merged log with ID prefixes, a "Same source as" column and a coverage line.

### Exercise 3: Catch an echo

In your merged log, find any two rows that agree. Open both sources and check whether they are
independent.

**Expected outcome:** for each pair, "independent" or "same origin", with the reason. If you find an
echo, lower the confidence of the claim and say so in one line.

---

## ✅ Key Takeaways

- An agent is a way of running a step, usually Gather and Extract, not a replacement for scoping, verifying
  or deciding.
- Use parallel sub-researchers only for independent sub-questions; split by sub-question, source type or
  option.
- Brief each agent with the research brief, its sub-questions, out-of-scope items, a stop condition and
  the exact evidence-log format with an ID prefix.
- Merge mechanically, then verify. Agreement between agents is a cross-check only when their sources are
  independent.
- The main failure mode is confident merging of unverified claims. A human spot-check of the deciding rows
  is the last guard.

---
**Next:** [Lesson 4: Templates as Pipelines](04-templates-as-pipelines.md)
