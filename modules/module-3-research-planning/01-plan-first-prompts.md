# Module 3: Research Planning

## Lesson 1: Plan-First Prompts

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Intermediate
**Prerequisites:** Module 1 and Module 2

Most people ask an AI a research question and get an answer straight away. That answer is a guess
dressed as a conclusion. In this lesson you learn to ask for a **research plan** first: the
ordered sub-questions, the queries and the sources, produced before any gathering. You review
the plan, fix it, and only then let the chain continue.

---

## 📚 Why Plan Before You Gather

A research plan is the ordered list of sub-questions, sources and queries, produced before
gathering. It is the third step of the research chain.

```
┌──────────────────────────────────────────────────────────────────────┐
│  ANSWER-FIRST vs PLAN-FIRST                                          │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ANSWER-FIRST                                                        │
│    Question ─────────────────────────────► Answer                    │
│    (the AI picks scope, sources and depth silently; you cannot       │
│     see what it skipped)                                             │
│                                                                      │
│  PLAN-FIRST                                                          │
│    Scoped question ──► Plan ──► You review ──► Gather ──► ...        │
│                         │          │                                 │
│                         │          └── cheap to fix here             │
│                         └── sub-questions, queries, sources,         │
│                             stop condition, handoff format           │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

Three reasons the plan step pays off:

1. **It exposes assumptions.** If the AI plans to answer "Which framework is faster?" using only
   vendor blog posts, you see that before it happens.
2. **It is cheap to change.** Rewriting a plan takes a minute. Redoing an hour of gathering
   because the scope was wrong takes an hour.
3. **It gives the chain a spine.** Every later step (gather, extract, verify, synthesise) refers
   back to the plan's sub-question numbers. Without them, findings float free.

### What a good plan contains

A plan is not a paragraph of intentions. It is a structured handoff format that the next step
can read. At minimum:

| Part | What it holds | Why it matters |
|------|---------------|----------------|
| Scoped question | Restated in one sentence, with audience, purpose and boundaries | Catches drift from what you asked |
| Sub-questions | Numbered, each answerable on its own | Gives every finding a home |
| Order and dependencies | Which sub-question needs another answered first | Stops wasted searches |
| Queries | Two to four per sub-question | Makes gathering repeatable |
| Source types | Primary or secondary, and which kind | Sets the evidence bar (Lesson 3) |
| Stop condition | When each sub-question counts as answered | Stops endless searching |
| Open assumptions | Anything the AI guessed about your intent | Lets you correct it |

### The plan is a draft for you to edit

Treat the plan as the AI's proposal, not a decision. Your job at this step is review. A two
minute check catches most problems:

- Does the restated question match what you meant?
- Is any sub-question missing, or out of scope?
- Is any sub-question really two questions?
- Are the source types strong enough for the decision you will make?
- Is the stop condition concrete (a count, a criterion, a budget) and not "until done"?

---

## 🔑 Key Points

| Idea | In one line |
|------|-------------|
| Plan before gather | Ask for the plan as its own step, with "do not answer yet" |
| Structured output | Request a table or numbered list so the next step can parse it |
| Assumptions surfaced | Ask the AI to list what it assumed about your intent |
| Human review | You approve or edit the plan before any searching |
| Stop condition per sub-question | Each sub-question says what "answered" means |
| Plan is versioned | When you change it, keep the old version and note why |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### Weak

```
Research whether our team should move from manual regression testing to
automated end-to-end tests and tell me what to do.
```

**What goes wrong:**

- The AI answers at once, mixing general opinion with half-remembered figures.
- You cannot tell which parts came from sources and which were filled in.
- Scope is unknown: which kind of application, team size, budget, timeline?
- There is no way to check coverage. Did it consider maintenance cost? Flaky tests? Skills?

### Strong

```
I am preparing a research chain. Do NOT answer the question yet.

Scoped question:
"For a team of 6 manual testers maintaining a web application with a
2-week release cycle, what are the costs, benefits and risks of moving
regression testing to automated end-to-end tests over the next 12 months?"
Audience: the QA lead and one engineering manager.
Purpose: decide whether to run a 3-month pilot.

Produce a research plan as a Markdown table with these columns:
#, Sub-question, Depends on, Queries (2-4), Source types (primary/secondary
and kind), "Answered when" (stop condition).

After the table:
- List every assumption you made about my situation.
- List any sub-question you considered and left out, with the reason.
- Flag any sub-question where reliable public evidence is likely thin.

Keep it to at most 7 sub-questions.
```

**Why it works:**

- "Do NOT answer yet" separates the plan step from the gather step.
- The scoped question from Module 2 is pasted in, so the plan inherits audience and boundaries.
- A fixed table is a handoff format the gather step can read row by row.
- "Assumptions" and "left out" make the AI's silent choices visible.
- The cap of 7 sub-questions keeps the plan reviewable.

---

## 🛠️ Worked Example 1 (technical): Choosing a Test Runner for a New Service

**Situation.** A developer at a fictional company, Northwind Logistics, is starting a new
backend service in Python, a shipment-tracking API. They need to pick a unit test runner and
want evidence, not opinion. The two obvious candidates are pytest and the built-in unittest
module, but the plan should confirm that, not assume it.

### Step 1: Paste the scoped question and ask for the plan

```
Do NOT answer yet. Produce a research plan.

Scoped question: "For a new backend service with about 2,000 unit tests
expected within a year, run in CI on every pull request, which actively
maintained open source test runner offers the best mix of speed, parallel
execution, readable failure output and plugin support?"
Audience: the developer and their tech lead.
Boundaries: open source runners only; maintained in the last 12 months;
no paid add-ons.

Return a table: #, Sub-question, Depends on, Queries, Source types,
Answered when. Then list assumptions and exclusions.
```

### Step 2: Sample output (shortened, illustrative)

```
| # | Sub-question                                 | Depends on | Queries                                                        | Source types                                | Answered when                              |
|---|----------------------------------------------|------------|----------------------------------------------------------------|---------------------------------------------|--------------------------------------------|
| 1 | Which Python runners are actively maintained? | -          | "pytest release notes", "unittest documentation"              | Primary: project repos, release pages       | Candidates listed with last release date   |
| 2 | How does each run tests in parallel?         | 1          | "pytest-xdist documentation", "unittest parallel run"          | Primary: official docs, plugin docs         | Mechanism described for each candidate     |
| 3 | How fast is each on ~2,000 tests?            | 1          | "pytest-xdist benchmark", "pytest vs unittest run time"        | Primary: our own trial; secondary: blogs    | Own trial timings for the top 2            |
| 4 | How readable is failure output?              | 1          | "pytest assertion rewriting", "unittest failure message"       | Primary: docs, own trial                    | One sample failure per candidate           |
| 5 | Which CI reports and plugins exist?          | 1          | "pytest junitxml", "unittest xml report CI"                    | Primary: docs, plugin index                 | Report format confirmed per candidate      |

Assumptions:
- The service is new, so migration cost from an old runner is out of scope.
- CI can store test reports in a standard XML or JSON format.
Left out:
- Mutation testing support (outside the stated criteria).
Thin evidence:
- Sub-question 3: public benchmarks are rare and often run by a runner's
  own authors. Plan an own trial.
```

### Step 3: Review and edit

The developer reads the plan and makes two changes:

```
Edits to the plan:
1. Sub-question 3: own trial is the primary source. Public benchmarks are
   secondary and must state the versions used, or they are excluded.
2. Add sub-question 6: "How does each handle test isolation and shared
   fixtures?" Depends on 1. Source: official docs.
Keep everything else. Return the revised table only.
```

### Step 4: Hand off

The revised table is saved as `plan-v2.md`. The gather step (Module 4) will take one row at a
time. Every finding later logged will carry its sub-question number, so the final memo can
show which criterion each finding supports.

**What the plan saved.** Without it, the AI would likely have answered from popularity and
blog posts. The plan made it visible that speed claims needed an own trial, and the review
added a criterion the developer cared about.

---

## 🛠️ Worked Example 2 (general): Choosing an Evening Course

**Situation.** A working adult wants to pick a part-time data analysis course. They have about
6 hours a week and a fixed budget.

### Step 1: Ask for the plan

```
Do NOT recommend a course yet. Build a research plan.

Scoped question: "Which part-time data analysis course, online or in my
city, fits 6 hours a week for up to 6 months, costs no more than my
budget, and is recognised by employers in my region?"
Audience: me. Purpose: enrol in one course next month.

Return a numbered list of sub-questions, each with: the queries you would
run, the source types, and what counts as answered. Then list your
assumptions about me.
```

### Step 2: Sample output (shortened, illustrative)

```
1. What courses match the format and time limit?
   Queries: "part-time data analysis course 6 months", "data analysis
   certificate evening"
   Sources: primary (course provider pages)
   Answered when: shortlist of 5-8 courses with hours per week stated.

2. What does each cost in total, including exam fees?
   Depends on 1. Sources: primary (provider fee pages).
   Answered when: total cost found for every shortlisted course.

3. Which are recognised by employers in my region?
   Depends on 1. Sources: primary (job postings that name the
   certificate); secondary (articles, forum discussions).
   Answered when: each course has evidence of being named in at least
   3 job postings, or is marked "no evidence".

4. What do recent learners report about workload?
   Sources: secondary (reviews, forums). Answered when: 3+ recent
   reviews per finalist.

Assumptions:
- You have no prior programming experience.
- "Recognised" means named in job postings, not formal accreditation.
```

### Step 3: Review

The learner spots a wrong assumption: they already know spreadsheets and some basic
programming. They correct it, and the plan adds a sub-question about whether each course lets
students skip the introductory unit. The stop condition for sub-question 3 stays: it is
concrete and checkable.

**What the plan saved.** The learner could see that "recognised by employers" had a test
(job postings), not a vibe. Without the plan, the AI would have picked a well-known course and
written a confident paragraph about it.

---

## 🔄 A Reusable Plan-First Template

Keep this in a notes file and fill in the brackets each time.

```
Do NOT answer the question yet. Produce a research plan only.

Scoped question: [paste from Module 2]
Audience: [who reads the result]
Purpose: [what decision or action it supports]
Boundaries: [time window, region, depth, exclusions]
Sub-questions I already have: [paste, or "none, propose them"]

Output format:
1. One-sentence restatement of the scoped question.
2. A table: #, Sub-question, Depends on, Queries (2-4), Source types,
   Answered when.
3. Assumptions you made about my intent or situation.
4. Sub-questions you considered and left out, and why.
5. Sub-questions where evidence is likely thin or biased.

Limits: at most [N] sub-questions.
```

### When to skip the plan step

Not every question needs a plan. Skip it when:

- The answer is one fact you can check in one primary source (a release date, a definition).
- You already have the source in hand and only need extraction.
- The cost of being wrong is low and you will not act on the answer.

For anything that leads to a decision, a recommendation or a document other people read, plan
first.

---

## 🌍 Real-World Scenario

**Role:** engineering manager
**Organisation:** Acme Clinic's patient-portal team (fictional), 9 developers and 2 testers

### Context

Pull requests on the team wait a long time for review. The manager's own director has asked:
"Should we set a review time target, like first review within one working day?" The manager has
one week to bring a recommendation to the next team retrospective. Numbers in this scenario are
illustrative.

### First try (answer-first)

```
Should my team adopt a target of first code review within one working
day? Give me a recommendation.
```

**What went wrong.** The AI wrote four confident paragraphs: targets "improve flow", "most
high-performing teams" use them, and the manager should "start with 24 hours". There was no
source for "most high-performing teams". It never asked about the team's actual wait times,
time zones or on-call duty, and it ignored the risk the manager cared about most: rushed,
shallow reviews. The manager could not take this to a retrospective, because the first
question from the team would be "says who?".

### The fix (plan-first)

```
Do NOT recommend anything yet. Produce a research plan only.

Scoped question: "For a team of 9 developers and 2 testers across two
time zones, what are the benefits, costs and risks of a target of
first code review within one working day, and how could we trial it
for 4 weeks?"
Audience: the team, at the next retrospective.
Purpose: decide whether to run a 4-week trial.
Boundaries: our own data plus public evidence from the last 5 years.

Table: #, Sub-question, Depends on, Queries, Source types, Answered when.
Then: assumptions about my team, sub-questions left out, and where
public evidence is likely thin. At most 6 sub-questions.
```

Sample plan (shortened, illustrative):

```
| # | Sub-question                                      | Depends on | Source types                          | Answered when                          |
|---|---------------------------------------------------|------------|---------------------------------------|----------------------------------------|
| 1 | What is our current time to first review?         | -          | Primary: our repository's PR data     | Median and 90th percentile, last 3 mo  |
| 2 | What public research links review speed to        | -          | Primary: peer-reviewed studies;       | 2+ studies summarised with method      |
|   | delivery or quality?                              |            | secondary: industry reports           |                                        |
| 3 | What risks of speed targets are documented?       | -          | Secondary: engineering blogs, talks   | 3+ distinct risks, each with a source  |
| 4 | How do time zones affect a 1-day target?          | 1          | Primary: our PR data by author zone   | Wait time split by zone                |
| 5 | What should a 4-week trial measure?               | 1, 3       | Derived from 1-4                      | 3 metrics with a baseline each         |

Assumptions: reviews are done by developers only; the team uses
pull requests for every change.
Thin evidence: sub-question 3, mostly opinion pieces.
```

### Review and second version

The manager spots two problems in a two-minute review:

```
Edits:
1. Wrong assumption: the 2 testers also review test code. Include them
   in sub-questions 1 and 4.
2. Add sub-question 6: "Does review depth drop when speed rises?"
   Primary: our data (comments per PR, reverted PRs) before and during
   the trial. Answered when: both numbers have a baseline.
Return the revised table only.
```

### Outcome

The gathering step that followed was short, because the plan said where to look. Sub-question
1 alone changed the conversation: the median wait was under a day, but PRs from the second time
zone waited much longer (illustrative). The retrospective agreed a 4-week trial with three
metrics and a depth check, instead of a blanket rule. When a developer asked "says who?", the
manager could point to the plan row and its source for each point.

**Lesson for you.** The answer-first reply was not wrong so much as unanchored. The plan made
the team's own data a primary source, which no general answer could have done.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| Forgetting "do not answer yet" | The plan arrives with a conclusion attached, and you anchor on it | State it at the top of the prompt, and ask for the plan only |
| Free-text plan | A paragraph you cannot hand to the next step | Ask for a table with fixed columns |
| Too many sub-questions | 15 rows nobody reviews | Cap the count; merge or drop low-value rows |
| No stop condition | Gathering never ends, or ends at random | Add an "Answered when" column with a count or criterion |
| Accepting the plan unread | Wrong scope discovered after gathering | Run the two-minute review checklist every time |
| Not keeping versions | You cannot explain why the scope changed | Save plan-v1, plan-v2 with a one-line reason |
| Plan ignores the scoped question | The restatement drifts (wider region, longer period) | Compare the restatement word by word with your Module 2 question |

---

## 📝 Exercises

### Exercise 1: Plan your own question

Take the scoped question you wrote in Module 2. Use the reusable template to ask for a plan.

**Expected outcome:** a table of 4 to 7 sub-questions, each with queries, source types and a
concrete "answered when". At least one assumption listed by the AI that you correct.

### Exercise 2: Find the flaws

Here is a plan an AI produced for "Should our small clinic switch appointment reminders from
phone calls to text messages?" (fictional clinic: Acme Clinic).

```
1. What is the best reminder system? Sources: any. Answered when: done.
2. Do patients like texts? Sources: blogs.
3. Cost of texts, privacy rules for texts, and staff training needs.
```

List at least four problems and rewrite the plan.

**Expected outcome:** you note that sub-question 1 restates the whole question, "Answered
when: done" is not a stop condition, blogs are a weak source for patient preference,
sub-question 3 holds three questions, and no dependencies or queries are given. Your rewrite
has 4 to 6 sub-questions with all columns filled.

### Exercise 3: Compare with and without

Ask the same scoped question twice in fresh chats: once answer-first, once plan-first. After the
plan-first run, let the AI gather and answer using its own plan.

**Expected outcome:** a short note listing what the plan-first answer covered that the
answer-first one did not, and any claim in the answer-first output you could not trace to a
source.

---

## ✅ Key Takeaways

- A research plan is produced **before** gathering, as its own step, with "do not answer yet".
- Ask for a structured handoff format: numbered sub-questions, queries, source types, stop
  conditions.
- Make the AI list its assumptions and exclusions, then correct them.
- Your review of the plan is the cheapest quality check in the whole research chain.
- Every later finding should point back to a sub-question number in the plan.

---
**Next:** [Search Query Design](02-search-query-design.md)
