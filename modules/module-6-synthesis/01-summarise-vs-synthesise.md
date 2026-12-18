# Module 6: Synthesis

## Lesson 1: Summarise vs Synthesise

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Advanced
**Prerequisites:** Modules 1 to 5

Ask an AI to "write up the research" and you usually get a list: source A says this, source B says that.
That is a summary. Your reader asked a question and wants an answer. This lesson shows the difference,
and gives a prompt chain that turns a verified evidence log into a **synthesis**: an answer that combines
findings into a conclusion.

---

## 📚 Summary vs Synthesis

A **summary** is organised by **source**. It shortens what each source said.

A **synthesis** is organised by **answer**. It combines findings from several sources to reach a
conclusion none of them states alone, and it shows how the evidence supports it.

```
┌──────────────────────────────────────────────────────────────────────┐
│  SUMMARY                          SYNTHESIS                          │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Source A says X.                 Answer: Y, because X and Z,        │
│  Source B says Z.                 with one exception (W).            │
│  Source C says W.                                                    │
│                                   ┌──────────────┐                   │
│  ┌───┐ ┌───┐ ┌───┐                │  Conclusion  │                   │
│  │ A │ │ B │ │ C │                └──────┬───────┘                   │
│  └───┘ └───┘ └───┘                 ┌─────┼─────┐                     │
│  (side by side, no link)           X     Z     W (exception)         │
│                                    │     │     │                     │
│                                    A     B     C                     │
│                                                                      │
│  Reader asks: "So what?"          Reader can act, and can check      │
│                                   each step back to a source         │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### The four moves of synthesis

| Move | What it does | Phrase you will see |
|---|---|---|
| **Combine** | Joins findings that point the same way | "Three independent sources agree that..." |
| **Connect** | Links findings into a cause, condition or trade-off | "Because X, Y follows, unless Z" |
| **Weigh** | Gives stronger evidence more say | "The official docs outweigh the older blog" |
| **Conclude** | Answers the scoped question directly | "So, for your case: do A, not B" |

A summary does none of these. A synthesis does all four.

---

## 🔑 What a Good Synthesis Contains

| Part | Purpose | Length |
|---|---|---|
| **Bottom line** | The direct answer to the scoped question | 1 to 2 sentences |
| **Key reasons** | The 2 to 4 findings that drive the answer, each with sources | Short bullets |
| **Conditions and exceptions** | When the answer changes | 1 to 3 bullets |
| **Open points** | What is unknown or disputed (from the caveat list) | 1 to 3 bullets |
| **Sources** | IDs from the evidence log, not new citations | Inline |

Put the bottom line first. Busy readers stop after the first paragraph.

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt

```
Summarise the findings in this evidence log.

[evidence log]
```

**What goes wrong:**

- "Summarise" asks for a summary, and you get one: a paragraph per source.
- The scoped question is missing, so the AI does not know what to answer.
- Unverified rows and verified rows get equal space.
- The AI may add facts from memory to make the text flow.

### ✅ Strong Prompt

```
You are writing the answer to a research question. Do not summarise source
by source. Synthesise: combine the findings into one answer.

Scoped question:
<question, audience, purpose, boundaries>

Success criteria (from the research plan):
<criteria>

Rules:
- Use only rows from the evidence log. Cite row IDs like [R3].
- Rows on the caveat list may appear only with a caveat ("one unconfirmed
  source suggests..."). They may not be the main support for the bottom line.
- No facts from your own memory.
- Where findings conflict, say which you weighted more and why (credibility,
  recency, independence).

Structure:
1. Bottom line: answer the question in 1 to 2 sentences.
2. Key reasons: 2 to 4 bullets, each combining findings, with row IDs.
3. Conditions and exceptions: when the answer would change.
4. Open points: what is unknown or disputed.

Then check yourself: list any sentence that is a summary of a single source
rather than part of the answer, and rewrite it.

Evidence log (verified):
[log]
Caveat list:
[rows]
```

**Why it works:**

- It names the task (synthesise) and forbids the default (summarise by source).
- The scoped question and success criteria tell the AI what "answered" means.
- It keeps caveat rows from carrying the conclusion.
- The self-check catches leftover summary sentences.

---

## 🛠️ Worked Example 1 (technical): Should our UI tests use visual comparison?

**Scoped question (from Module 2):** "For a web team of 8 with about 400 UI tests, should we add visual
(screenshot) comparison to catch layout bugs, and if so, where? Decide within one sprint; open-source
options only."

Verified evidence log (shortened, fictional sources):

| ID | Claim | Credibility | Cross-check | Citation |
|---|---|---|---|---|
| R1 | Visual tests catch layout and styling bugs that DOM assertions miss | High | Confirmed | Verified |
| R2 | Screenshots differ across operating systems and browsers due to font rendering | High | Confirmed (own test) | Verified |
| R3 | Running visual tests in a fixed container image makes screenshots stable | Medium | Confirmed | Verified |
| R4 | Teams report most visual diffs are noise in the first month | Medium | Not confirmed | Verified |
| R5 | Masking dynamic regions (dates, ads) cuts false failures | High | Confirmed | Verified |
| R6 | Visual tests on every page double suite time | Low | Not confirmed | Overreach |

Caveat list: R4 (one source), R6 (Low, overreach).

### Step 1: The summary you would get from the weak prompt

```
R1 explains that visual tests catch layout bugs. R2 notes screenshots differ
across platforms. R3 suggests containers. R4 says diffs are often noise.
R5 recommends masking. R6 says suite time doubles.
```

Every sentence is accurate. None of it answers "should we, and where?"

### Step 2: Run the strong prompt

**Sample output:**

```
Bottom line: Yes, add visual comparison, but only for a small set of key
pages at first, run in a fixed container image with dynamic regions masked.

Key reasons:
- Visual checks catch a class of bug our DOM assertions cannot see:
  layout and styling [R1].
- The main cost is noise from rendering differences, which a fixed
  container image and masking largely remove [R2, R3, R5]. Together these
  three findings turn the biggest risk into a setup task.
- Starting small limits the noise we must triage while we tune masks;
  one unconfirmed report suggests early diffs are mostly noise [R4, caveat].

Conditions and exceptions:
- If tests must run on developer machines with different operating
  systems, expect unstable screenshots unless they also use the container
  [R2].

Open points:
- The effect on suite time is unknown. One source claims it doubles, but
  the claim overreaches its quote [R6, caveat]. Measure it in the pilot.

Self-check: no single-source summary sentences found.
```

### Step 3: Check the moves

| Move | Where it appears |
|---|---|
| Combine | R2, R3 and R5 combined into "noise is a setup task" |
| Connect | Because noise comes from rendering, a fixed image fixes it |
| Weigh | R6 not used as support; flagged as overreach |
| Conclude | "Yes, small set of key pages, container, masks" |

### Step 4: Check it against success criteria

The criteria said "decide within one sprint; open-source only". The synthesis gives a decision and a
pilot scope. Ask a follow-up if a criterion is not met:

```
Does the answer meet each success criterion? For any that it does not,
say what is missing.
```

---

## 🛠️ Worked Example 2 (general): Should a small charity move its newsletter from print to email?

**Scoped question:** "For the fictional Greenfield Animal Rescue (about 900 supporters, many over 65),
should the quarterly newsletter move from print to email to save money, without losing donations?"

Verified evidence log (shortened, fictional or illustrative):

| ID | Claim | Credibility | Cross-check |
|---|---|---|---|
| R1 | Print and postage cost the charity a fixed amount per issue (own accounts) | High | Own data |
| R2 | Older supporters are more likely to prefer print (national survey, illustrative) | High | Confirmed |
| R3 | In the charity's own records, most donations arrive within 3 weeks of a print issue | High | Own data |
| R4 | Email newsletters cost very little per issue | High | Confirmed |
| R5 | Mixed approach: email by default, print on request, works for similar charities | Medium | Partly confirmed |

### Step 1: Prompt for synthesis

Use the strong prompt with this question and log. **Sample output:**

```
Bottom line: Do not switch everyone to email. Offer email by default and
keep print for supporters who want it; this saves part of the print cost
without risking the donations that follow each printed issue.

Key reasons:
- The print issue is a donation trigger: most gifts arrive in the 3 weeks
  after it [R3]. A full switch puts that pattern at risk.
- The risk is highest for older supporters, who are more likely to prefer
  print, and they are a large part of this charity's list [R2].
- Email is far cheaper per issue [R4, R1], so every supporter who chooses
  email is a real saving.
- A mixed approach has worked for similar organisations [R5], though the
  evidence is partial.

Conditions:
- If a pilot shows email readers donate at a similar rate, widen the switch.

Open points:
- We do not know how many supporters will choose email. Ask them first.
```

### Step 2: Spot the synthesis

No source says "keep print for those who want it, because print triggers donations and older supporters
prefer it". That conclusion exists only because R2, R3 and R4 were connected. That is synthesis.

---

## 📚 A Two-Step Chain for Long Logs

For a log of 30 rows or more, one prompt tends to drop findings. Split it:

```
Step 1 (group):
Group the evidence log rows into 3 to 6 themes that matter for the scoped
question. For each theme, give one sentence that combines its rows, and the
row IDs. Put rows that fit no theme in "Other".

Step 2 (synthesise):
Using only the theme sentences and their row IDs, write the synthesis in the
4-part structure. Then list any theme you did not use and why.
```

The handoff format between steps is the theme table. Check it before step 2: a wrong grouping leads to a
wrong answer.

---

## 🌍 Real-World Scenario

**Role:** a QA engineer at a fictional payments start-up, "Woodgrove Pay".

**Context:** A senior developer says in standup: "The checkout test is flaky because the test
environment is slow. Just add a retry." The QA engineer has a week of CI logs, three past bug tickets
and two team wiki pages about the test. She wants a synthesis that answers "is the flakiness really the
environment?", not a summary of each document. All counts below are illustrative.

### The first try

```
Summarise these CI logs, tickets and wiki pages about the checkout test.
```

**Sample output (shortened):**

```
The CI logs show the checkout test failed 9 times out of 60 runs. Ticket 1
describes a timeout. Ticket 2 describes a missing confirmation message.
Ticket 3 was closed as "environment issue". The wiki says the test uses a
shared test account.
```

**What went wrong:** each sentence is true, and none answers the question. The summary repeats
"environment issue" from ticket 3, which looks like support for the developer's claim. Nobody connects
the shared test account to the failures.

### The fix: ask for a synthesis against the claim

```
Claim to test: "The checkout test is flaky because the test environment
is slow."
Inputs: 60 CI runs (pasted as a table: run id, time, result, error
message, duration), 3 tickets, 2 wiki pages.
1. Group the 9 failures by error message.
2. For each group, list the evidence for and against "slow
   environment" (for example: duration near the timeout = for; fast
   failure = against).
3. Look for a pattern that links failures to anything else in the inputs
   (time of day, parallel runs, shared data).
4. Give one bottom line: supported, partly supported or not supported,
   with a confidence label and the two strongest pieces of evidence.
Cite run ids and ticket numbers for every point. Do not guess beyond the
inputs.
```

**Sample output (shortened):**

```
Groups:
  A. Timeout after 30 s (3 runs). Durations 29-30 s: FOR slow environment.
  B. "Order already confirmed" (6 runs). Failed in under 4 s: AGAINST.
Pattern: all 6 group B failures happened when another pipeline ran at
the same minute (runs 12, 19, 27, 33, 41, 52). The wiki says both
pipelines use the same shared test account.
Bottom line: partly supported. Slowness explains 3 of 9 failures. The
other 6 match a data clash on the shared account. Confidence: Medium
(timing pattern is strong, but no run shows both pipelines' logs).
```

### Checking the pattern

She opens two of the six runs and the other pipeline's history. Both overlap within a minute. She asks
one follow-up:

```
If the shared account is the cause, what would we expect to see if each
pipeline used its own account? Give a test we can run in one day.
```

The AI proposes running both pipelines in parallel 20 times with separate accounts and counting group
B errors.

### Outcome

- The experiment shows zero group B failures with separate accounts (illustrative result).
- The team adds per-pipeline test accounts instead of a blanket retry, which would have hidden a real
  data clash that could also hit customers who pay twice in quick succession.
- The 3 timeouts get their own ticket with the duration data attached.

**What this shows:** a summary repeats what each document says. A synthesis tests a claim across all of
them and finds the link no single document states.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Asking to "summarise" | One paragraph per source | Ask to synthesise and answer the question |
| Leaving out the scoped question | Generic overview | Paste the question and success criteria |
| Caveat rows carry the answer | Bottom line rests on one weak row | Keep caveat rows to caveats only |
| Memory fills the gaps | Smooth text with new facts and no row IDs | Require row IDs on every claim |
| Hiding the conflicts | Only agreeing findings shown | Require "which I weighted more and why" |
| Bottom line at the end | Reader never reaches it | Bottom line first |
| Too many reasons | Ten bullets, no priority | Two to four key reasons |

---

## 📝 Exercises

### Exercise 1: Summary to synthesis

Take a paragraph of AI output that summarises sources one by one (yours or Worked Example 1, step 1).
Rewrite it as a synthesis with the 4-part structure.

**Expected outcome:** a bottom line in the first sentence, and at least one reason that combines two or
more rows.

### Exercise 2: Run the strong prompt on your log

Use your verified evidence log and caveat list from Module 5.

**Expected outcome:** a synthesis where every claim has a row ID and no caveat row is the main support.
Mark the four moves (combine, connect, weigh, conclude) in the text.

### Exercise 3: Success criteria check

Ask the AI whether the synthesis meets each success criterion from Module 2.

**Expected outcome:** a short list of met and unmet criteria. For unmet ones, note whether the fix is
more research or a better write-up.

---

## ✅ Key Takeaways

- A summary is organised by source. A synthesis is organised by answer.
- Synthesis uses four moves: combine, connect, weigh, conclude.
- Put the bottom line first, then 2 to 4 key reasons, conditions and open points.
- Pass the scoped question, success criteria, evidence log and caveat list in the prompt.
- Every claim carries a row ID; caveat rows never carry the conclusion.
- For long logs, group into themes first, then synthesise.

---
**Next:** [Lesson 2: Comparison Matrices and Decision Memos](02-comparison-matrices-and-decision-memos.md)
