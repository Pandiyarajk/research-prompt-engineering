# Module 4: Gathering

## Lesson 1: Iterative Search Loops

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Intermediate
**Prerequisites:** Modules 1 to 3

One search round rarely answers a sub-question. The first results show you what you did not
know to ask. This lesson teaches a **search loop**: search, read, report gaps, refine, and
repeat until the stop condition in your research plan is met. You will learn to make each
round visible so you control the loop, not the AI.

---

## 📚 The Search Loop

```
┌──────────────────────────────────────────────────────────────────────┐
│  ONE SUB-QUESTION, SEVERAL ROUNDS                                    │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│     Plan row (sub-question, queries, sources, "answered when")       │
│                      │                                               │
│                      ▼                                               │
│     ┌──────────► SEARCH  run the query set                           │
│     │                │                                               │
│     │                ▼                                               │
│     │            READ    open the best results, note findings        │
│     │                │                                               │
│     │                ▼                                               │
│     │            GAP REPORT  what is answered, what is missing,      │
│     │                │       what conflicts, what is new             │
│     │                ▼                                               │
│     │            STOP?  check the stop condition                     │
│     │           no │        │ yes                                    │
│     └── REFINE ◄───┘        └──► hand off to Extract (Lesson 4.2)    │
│        (new or revised queries, one change at a time)                │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### Why a loop beats one big search

- **New vocabulary appears.** Round 1 teaches you the terms the sources use. Round 2 uses them.
- **Gaps become visible.** A gap report lists what is still unknown, so round 2 is targeted.
- **Conflicts surface early.** If two sources disagree in round 1, round 2 can look for a third.
- **You keep control.** Each round ends with a report you read. The AI does not wander off for
  twenty searches on a side topic.

### The gap report

The gap report is the handoff format between rounds. It has four parts:

| Part | Question it answers |
|------|---------------------|
| Answered | Which parts of the sub-question now have a sourced finding? |
| Missing | What is still unknown, and why (no results, poor sources, paywall)? |
| Conflicts | Where do sources disagree? |
| Leads | New terms, sources or sub-topics worth a query next round |

### Stop conditions

A stop condition is the rule that says research is enough. You set it in the plan (Module 2
and Lesson 3.1). Common forms:

| Type | Example |
|------|---------|
| Criteria met | "Each candidate has a confirmed last-release date from a primary source" |
| Budget used | "At most 3 rounds or 30 minutes for this sub-question" |
| Sources exhausted | "Two rounds in a row added no new primary source" |
| Saturation | "The last round produced only findings already logged" |

Use at least two together: a criteria rule and a budget rule. Criteria alone can run forever
when evidence does not exist. Budget alone can stop before the important source.

### Who runs the loop

If your AI has web search, it can run the searches. If it does not, you run them and paste
results in. The loop is the same. What matters is that **you** see the gap report and decide
whether to continue.

---

## 🔑 Key Points

| Idea | In one line |
|------|-------------|
| Rounds, not one search | Search, read, report gaps, refine, repeat |
| Gap report | Answered, missing, conflicts, leads, after every round |
| One change per refine | Revise queries one element at a time so you know what helped |
| Two-part stop condition | A criteria rule plus a budget rule |
| Human checkpoint | You read each gap report and say continue or stop |
| Stay on the plan | New side topics go to a "parked" list, not into the loop |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### Weak

```
Keep searching until you find everything about the accessibility
requirements for our public website.
```

**What goes wrong:**

- "Everything" is not a stop condition. The AI either stops after one round or wanders.
- There are no rounds, so you see only the end result, not what was missed.
- No source rule: blog summaries and the regulation itself get equal weight.
- Side topics (design tips, tool reviews) slip in unchecked.

### Strong

```
We are gathering for sub-question 2 of the plan:
"Which accessibility conformance level does the applicable public-sector
rule in our region require for public websites, and from which date?"

Source rule: the deciding source is the official text of the rule or
the regulator's guidance. Secondary sources may be used only to find it.

Run ONE search round now using the query set below. Then stop and
return a gap report with:
- Answered: each finding, with the source title, URL, and whether it
  is primary or secondary
- Missing: what is still unknown and why
- Conflicts: any disagreement between sources
- Leads: new terms or sources to try next round
- Proposed queries for round 2 (at most 3)

Stop condition for this sub-question: the conformance level and the
date are each confirmed in a primary source, OR 3 rounds are done.
Do not start round 2 until I reply "continue".

Query set:
1. core: public sector website accessibility requirement <region>
2. synonym: web accessibility directive conformance level <region>
3. narrow: official regulator guidance, last 3 years
4. counter: accessibility requirement exemptions public websites <region>
```

**Why it works:**

- One round at a time, with a forced pause for review.
- The gap report shows exactly what is still needed.
- The source rule says what counts as deciding evidence.
- A two-part stop condition (criteria or 3 rounds) bounds the effort.
- The counter query looks for exemptions, which often change the answer.

---

## 🛠️ Worked Example 1 (technical): Why Does a Test Fail Only in CI?

**Situation.** An automation engineer has a browser test that passes locally and fails about
one run in five in CI. The scoped question: "What are the documented causes of intermittent
failures for this kind of test in headless CI runs, and which apply to our setup?" This
example focuses on sub-question 1: "What causes are documented by the test tool's maintainers?"

### Round 1

```
Round 1 for sub-question 1. Source rule: deciding sources are the test
tool's official docs and its public issue tracker. Run the query set,
then return the gap report. Do not continue until I say so.
Stop condition: at least 4 distinct documented causes, each with a
primary source, OR 3 rounds.
```

Sample gap report (illustrative):

```
Answered:
- Timing: actions run before elements are ready. Source: official docs,
  page on waiting (primary).
- Viewport size differs between local and headless. Source: official
  docs, configuration page (primary).

Missing:
- Resource limits in CI containers (CPU, memory). Only blog posts found.

Conflicts:
- One blog says headless mode renders fonts differently; the docs do
  not mention it.

Leads:
- Term "auto-waiting" and "actionability checks" used in docs.
- Issue tracker label "flaky".

Proposed round 2 queries:
1. <tool> actionability checks timeout CI
2. <tool> issue tracker label flaky headless
3. <tool> docs CI resources workers
```

### Round 2

The engineer replies:

```
Continue with round 2, but replace query 3 with:
"<tool> docs continuous integration recommended workers"
Park the font-rendering conflict for Module 5 verification.
```

Sample gap report (illustrative):

```
Answered:
- Too many parallel workers on a small CI machine causes timeouts.
  Source: official CI guide (primary).
- Shared test data between parallel tests. Source: issue thread with
  maintainer reply (primary).

Missing: none for the stop condition.
Conflicts: none new.
Leads: maintainer suggests a trace viewer to capture failures.

Stop condition check: 4 documented causes, each with a primary source.
MET.
```

### Hand off

The loop stops after round 2. The four findings, with their sources, go to the evidence log
(Lesson 4.2). The font-rendering conflict and the trace-viewer lead are in a "parked" list,
not lost.

**What the loop did.** Round 1 found the obvious causes and the specialist vocabulary. Round 2
used that vocabulary and found the CI-specific cause, which was the real one for this team.

---

## 🛠️ Worked Example 2 (general): Planning a Trip With a Visa Question

**Situation.** A traveller plans a two-week trip to a country they have not visited and must
know whether they need a visa. Sub-question: "Do holders of my passport need a visa for a
14-day tourist stay, and what is the official application route?"

### Round 1

```
Round 1. Source rule: deciding sources are the destination country's
official government or embassy pages. Travel blogs only as leads.
Stop condition: visa requirement and application route each confirmed
on an official page, OR 3 rounds.
Run the query set and return a gap report. Pause after.
```

Sample gap report (illustrative):

```
Answered:
- Travel blogs say no visa is needed for stays up to 30 days.
  (secondary only; not deciding)

Missing:
- No official page found yet. Results dominated by blogs and agencies.

Conflicts:
- One agency page says an online travel authorisation is required
  since this year; blogs do not mention it.

Leads:
- Term "electronic travel authorisation" (ETA).
- The foreign ministry's own name for the scheme.

Proposed round 2 queries:
1. <country> electronic travel authorisation official
2. <country> ministry of foreign affairs visa exemption list
3. <country> embassy <your country> tourist entry requirements
```

### Round 2

Round 2 finds the official ministry page: visa-free entry for the stay length, but an
electronic travel authorisation is now required, applied for on an official government portal.
The stop condition is met.

### What the traveller avoids

If they had stopped at round 1, they would have trusted blogs written before the new rule.
The conflict in the gap report (the agency page) was the signal to keep looking. They also
note that agencies offering "fast applications" for a fee are secondary and possibly
unnecessary; the official portal is the route.

---

## 🔄 Loop Prompt Template

```
Sub-question <n>: "<text>"
Source rule: <deciding source types>; secondary only as leads.
Stop condition: <criteria> OR <budget>.
Query set: <paste>

Run ONE round. Then return:
- Answered (finding, source title, URL, primary/secondary)
- Missing (and why)
- Conflicts
- Leads
- Proposed queries for the next round (max 3)
- Stop condition check: MET or NOT MET, with the reason
Pause until I reply "continue", "stop" or give changes.
Put side topics in a "Parked" list; do not search them.
```

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| Letting the AI run unlimited rounds | Long output, drifting topic, no review point | One round per prompt, with a pause |
| No gap report | You cannot tell what is still missing | Require answered, missing, conflicts, leads |
| Vague stop condition | "Search until done" never ends or ends early | Criteria plus budget |
| Ignoring conflicts | Contradiction discovered at the final review | List conflicts every round; park them for Module 5 |
| Chasing every lead | Side topics take over | Keep a parked list; revisit only if the plan changes |
| Changing all queries at once | No idea what helped | Revise one or two queries per round |
| Trusting round 1 | Outdated or secondary answers | Require a primary source for "answered" |

---

## 📝 Exercises

### Exercise 1: Write a stop condition

For each sub-question below, write a two-part stop condition (criteria plus budget).

1. "What is the current stable version of an open source database and its release date?"
2. "What do teachers report about the effect of a four-day school week?"

**Expected outcome:** for 1, criteria like "version and date confirmed on the project's
release page" and a budget of 1 to 2 rounds. For 2, criteria like "at least 3 independent
reports or one systematic review" and a budget of 3 rounds, with an expected confidence note
because the evidence may be thin.

### Exercise 2: Run two rounds

Take a sub-question from your plan. Use the loop template for two rounds.

**Expected outcome:** two gap reports. Round 2 queries use at least one term learned in round 1.
The second report states MET or NOT MET with a reason.

### Exercise 3: Spot the drift

In a loop transcript, the AI's round 3 report covers "best practices for UI design" while the
sub-question was about accessibility conformance dates. Write the prompt you would send to
bring it back.

**Expected outcome:** a short prompt that names the sub-question, moves the side topic to the
parked list and restates the stop condition.

---

## ✅ Key Takeaways

- Gathering is a loop: search, read, gap report, refine, repeat.
- The gap report (answered, missing, conflicts, leads) is the handoff between rounds.
- Stop on a two-part stop condition: criteria met, or budget used.
- Run one round per prompt and review each report yourself.
- Park side topics and conflicts; do not lose them, and do not chase them now.

---
**Next:** [Extraction and the Evidence Log](02-extraction-and-evidence-log.md)
