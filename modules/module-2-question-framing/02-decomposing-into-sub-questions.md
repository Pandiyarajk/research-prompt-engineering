# Module 2: Question Framing

## Lesson 2: Decomposing into Sub-Questions

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Beginner
**Prerequisites:** Module 1, Lesson 2.01

A scoped question is still too big to research in one go. Decomposing splits it into sub-questions: small parts that can each be answered from evidence. This lesson gives you three tests for a good sub-question, a way to order them, and a handoff format that the planning step in Module 3 can use directly.

---

## 📚 What Is a Sub-Question?

A **sub-question** is one answerable part of the scoped question. When all the sub-questions are answered, you have what you need to answer the scoped question.

```
┌──────────────────────────────────────────────────────────────────┐
│  DECOMPOSITION TREE                                              │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│              SCOPED QUESTION                                     │
│   "Should our team move CI from tool X to tool Y this quarter?"  │
│                          │                                       │
│        ┌─────────────────┼─────────────────┬──────────────┐      │
│        ▼                 ▼                 ▼              ▼      │
│   SQ1 Facts        SQ2 Facts         SQ3 Facts      SQ4 Judgement│
│   What features    What would the    How long did   Given 1-3,   │
│   do we use in X?  move cost?        similar moves  is it worth  │
│                                      take others?   it now?      │
│        │                                                         │
│   ┌────┴────┐                                                    │
│   ▼         ▼                                                    │
│  SQ1a      SQ1b                                                  │
│  Which     Which                                                 │
│  have no   need a                                                │
│  equivalent workaround?                                          │
│  in Y?                                                           │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### Three Tests for a Good Sub-Question

| Test | Question to ask | Fails when |
|---|---|---|
| Answerable | Could evidence answer this? Do I know what kind of source? | It is an opinion, or so broad no source covers it |
| Independent | Can it be researched on its own? | It repeats or overlaps another sub-question |
| Complete (as a set) | If every sub-question is answered, can I answer the scoped question? | A part of the decision has no sub-question |

The "independent" and "complete" tests together are sometimes called **no overlaps, no gaps**.

### Fact Questions and Judgement Questions

Most decompositions end with one **judgement** sub-question that combines the others: "Given the answers, which option fits best?" Keep it last and keep it separate. Fact sub-questions are answered by gathering evidence. The judgement sub-question is answered by synthesis (Module 6). Mixing them makes the AI give opinions where you wanted facts.

### Ordering and Dependencies

Some sub-questions depend on others. You cannot estimate migration cost before you know which features you use. Mark dependencies so the plan runs them in the right order.

```
SQ1 ──► SQ2 ──┐
              ├──► SQ4 (judgement)
SQ3 ──────────┘

SQ1 and SQ3 can run in parallel. SQ2 waits for SQ1. SQ4 waits for all.
```

### How Many Sub-Questions?

For most everyday research, **3 to 7** sub-questions is a good range. Fewer than 3 usually means the decomposition is too shallow. More than 7 usually means some are too small or the scope is too wide. If you get 12, go back to Lesson 2.01 and narrow the scope, or group them into branches.

### Common Decomposition Patterns

| Pattern | Use when | Sub-question shape |
|---|---|---|
| Options x criteria | Choosing between options | "How does option A perform on criterion 1?" |
| Before / change / after | Assessing an update or migration | "What is true now? What changes? What is the impact?" |
| Cause tree | Investigating a problem | "Is it cause A? What evidence would show it?" |
| Who / what / when / where | Understanding an event or policy | One sub-question per dimension |
| Stakeholder view | A decision affecting several groups | "What does group X need or lose?" |

### Handoff Format for the Decompose Step

```
| ID  | Sub-question | Type (fact/judgement) | Depends on | Likely source type |
|-----|--------------|-----------------------|------------|--------------------|
| SQ1 | ...          | fact                  | none       | official docs      |
```

"Likely source type" is a first guess (official docs, standards body, peer-reviewed study, vendor pricing page, government site). Module 3 refines it into a research plan.

---

## 🔑 Key Points

| Idea | Practical rule |
|---|---|
| Sub-question | One answerable part of the scoped question |
| Three tests | Answerable, independent, complete as a set |
| Fact vs judgement | Facts first; one judgement sub-question last |
| Dependencies | Mark them; run independent ones in parallel |
| Size | Usually 3 to 7 sub-questions |
| Handoff | Table with ID, type, dependencies, likely source type |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak: decompose with no rules

```
Break down this question: Should we adopt a four-day work week?
```

**What goes wrong:**

- The input is a raw ask, not a scoped question, so the parts drift.
- You get a mix of facts, opinions and actions ("Survey employees", "Is it fair?").
- Overlaps and gaps are likely.
- The output is a loose list with no dependencies or source hints.

### ✅ Strong: decompose against a scoped question with tests

```
Scoped question:
"For the leadership of a 40-person fictional design agency, Acme Studio,
deciding whether to run a 6-month four-day-week pilot next year, what does
published evidence from the last 5 years say about effects on output,
client service and staff retention in small professional-services firms?"

Decompose it into 4 to 6 sub-questions.
Rules:
- Each must be answerable from evidence; say what kind of source would
  answer it.
- No two may overlap.
- Together they must cover output, client service, retention and pilot
  design.
- Put any judgement sub-question last.

Output as a table:
| ID | Sub-question | Type (fact/judgement) | Depends on | Likely source type |

Then list any part of the scoped question NOT covered.
```

**Why it works:**

- It starts from the scoped question, so the parts share a purpose.
- It states the three tests as rules.
- It asks for a gap check at the end.
- The table is a handoff format ready for planning.

---

## 🛠️ Worked Example 1 (technical): Decomposing an API Rate-Limit Question

**Situation:** A developer at the fictional Northwind Logistics has this scoped question from the previous step:

```
SCOPED QUESTION: Will our nightly sync job stay within a public mapping
API's rate limits after we double the number of delivery routes next
quarter, and if not, what are our options?
AUDIENCE: Backend team
PURPOSE: Decide whether to change the sync design before the route increase
TIME: Current published limits and pricing
DEPTH: One page with a recommendation
EXCLUSIONS: Switching to a different mapping provider
```

**Prompt**

```
Decompose the scoped question above into 4 to 6 sub-questions.
Rules: each answerable from evidence with a source type; no overlaps;
together they cover current usage, limits, projected usage and options;
judgement last.
Table: | ID | Sub-question | Type | Depends on | Likely source type |
Then list any gaps.
```

**Sample output (illustrative)**

```
| ID  | Sub-question                                             | Type      | Depends on | Likely source type          |
|-----|----------------------------------------------------------|-----------|------------|-----------------------------|
| SQ1 | How many API calls does the nightly job make now, and    | fact      | none       | our own job logs and metrics|
|     | at what peak rate per minute?                            |           |            |                             |
| SQ2 | What are the provider's published rate limits and quotas | fact      | none       | provider's official docs    |
|     | for our plan?                                            |           |            |                             |
| SQ3 | How will calls scale when routes double: linearly or     | fact      | SQ1        | our code and a test run     |
|     | not?                                                     |           |            |                             |
| SQ4 | What options reduce or spread calls (batching, caching,  | fact      | SQ2        | provider docs, our design   |
|     | scheduling, higher plan) and what does each cost?        |           |            |                             |
| SQ5 | Given SQ1-SQ4, should we change the design before the    | judgement | SQ1-SQ4    | synthesis                   |
|     | increase, and which option?                              |           |            |                             |

Gaps: none against the stated scope. Note that SQ1 and SQ3 use internal
data; keep that data out of any external tool unless approved (Lesson 1.03).
```

**Developer's check against the three tests**

- Answerable: yes, each names a source.
- Independent: SQ3 depends on SQ1 but asks something different (scaling, not current usage). No overlap.
- Complete: current usage, limits, projection, options, decision are all covered.

**Order:** SQ1 and SQ2 in parallel, then SQ3 and SQ4, then SQ5.

---

## 🛠️ Worked Example 2 (general): Decomposing a Study Abroad Decision

**Situation:** A student has scoped this question:

```
SCOPED QUESTION: Is a one-semester exchange in another country next
academic year affordable and worthwhile for a second-year engineering
student, given a fixed savings budget and the need to keep credits on track?
AUDIENCE: The student and their family
PURPOSE: Decide whether to apply before the application deadline
TIME: Next academic year
DEPTH: A short comparison of two partner universities and a yes/no
```

**Prompt**

```
Decompose this into 4 to 6 sub-questions using the "options x criteria"
pattern. Options: the two partner universities. Criteria: total cost,
credit transfer, course availability, application requirements.
Rules: answerable from evidence, no overlaps, judgement last.
Table: | ID | Sub-question | Type | Depends on | Likely source type |
```

**Sample output (illustrative)**

```
| ID  | Sub-question                                          | Type      | Depends on | Likely source type             |
|-----|-------------------------------------------------------|-----------|------------|--------------------------------|
| SQ1 | What is the total cost for one semester at each       | fact      | none       | university and housing pages,  |
|     | university (tuition, housing, travel, insurance)?     |           |            | official cost-of-living guides |
| SQ2 | Which courses at each will my home university accept  | fact      | none       | home university exchange office|
|     | for credit?                                           |           |            | and approved course lists      |
| SQ3 | Are those courses offered in the semester I would go? | fact      | SQ2        | partner course catalogues      |
| SQ4 | What are the application requirements and deadlines   | fact      | none       | exchange office, partner pages |
|     | (grades, language tests)?                             |           |            |                                |
| SQ5 | Given SQ1-SQ4, should I apply, and to which?          | judgement | SQ1-SQ4    | synthesis                      |
```

**Student's check:** is anything missing? The student realises scholarships could change SQ1. They add:

```
| SQ1b | Which scholarships or grants could reduce the cost, and am I eligible? | fact | none | exchange office, funding bodies |
```

That is the "complete" test at work: one gap found and fixed before any searching started.

---

## 🌍 Real-World Scenario: Parents Compare Two Secondary Schools

**Role:** personal decision (choosing a school)

**Context:** Two parents must rank secondary schools for their 10-year-old by the application deadline in 5 weeks. There are two realistic options: the fictional Contoso Academy (closer, larger) and Northwind High School (further, smaller). Their scoped question is ready:

```
SCOPED QUESTION: Which of Contoso Academy and Northwind High School should
we rank first for our child, who loves science and is shy in large groups,
given a 45-minute limit on the daily journey?
AUDIENCE: The two parents and the child
PURPOSE: Rank the two schools on the application form
TIME: Current published information and this year's admissions rules
DEPTH: A one-page comparison and a ranking with reasons
```

### First try: a decomposition that looked fine

```
Break this into sub-questions.
```

Sample output:

```
1. Which school is better?
2. What are the exam results like?
3. What do other parents say?
4. What is the school culture like?
5. Which school is best for science?
```

**What went wrong:**

- Q1 and Q5 are judgements, mixed in with facts and asked first.
- Q2 and Q5 overlap (science results are part of exam results).
- "What do other parents say?" points at forum posts that are hard to check and easy to over-weight.
- Nothing covered the journey limit or the admission rules, which could rule a school out before anything else matters. The parents spent an evening reading reviews of a school their child might not have been eligible for.

### The fix: decompose with rules and a check

```
Decompose the scoped question above into 5 to 7 sub-questions using the
"options x criteria" pattern. Options: the two schools. Criteria: chance
of admission, journey time, science provision, class and school size,
support for shy or anxious pupils.
Rules: each answerable from evidence with a source type; no overlaps;
eligibility questions first; judgement last.
Table: | ID | Sub-question | Type | Depends on | Likely source type |
Then list any gaps against the scoped question.
```

Sample output (illustrative):

```
| ID  | Sub-question                                          | Type      | Depends on | Likely source type                 |
|-----|-------------------------------------------------------|-----------|------------|------------------------------------|
| SQ1 | What are each school's admission criteria, and how    | fact      | none       | local authority admissions booklet,|
|     | many places went to children at our distance last yr? |           |            | school admissions policy           |
| SQ2 | What is the door-to-door journey time at 8 am?        | fact      | none       | timed trial run, transport timetable|
| SQ3 | What science teaching and clubs does each offer       | fact      | none       | school prospectus, curriculum pages|
|     | in the first 3 years?                                 |           |            |                                    |
| SQ4 | What are the school size and typical class sizes?     | fact      | none       | school website, official statistics|
| SQ5 | What pastoral support exists for pupils moving up     | fact      | none       | school policy pages, open evening  |
|     | who are shy or anxious?                               |           |            | questions                          |
| SQ6 | Given SQ1-SQ5, which school should we rank first?     | judgement | SQ1-SQ5    | synthesis, with the child's view   |

Gaps: the scoped question mentions the child's preference; consider asking
the child after open evenings as input to SQ6.
```

**Parents' check against the three tests:**

- Answerable: yes; SQ2 needs a real trial trip, not a map estimate, because the bus at 8 am is slower.
- Independent: SQ3 (provision) and the old "exam results" question are separate on purpose; results tell you about past cohorts, provision tells you what their child will get.
- Complete: SQ1 and SQ2 come first because a "no" there ends the comparison for that school.

**Outcome:** SQ1 showed (illustrative) that last year Northwind High's furthest admitted pupil lived closer than the family does, so ranking it first carried a real risk of getting neither. The parents ranked Contoso Academy first and Northwind second, asked Contoso about smaller tutor groups at the open evening (SQ5), and their child felt included in the decision.

**Lesson:** a decomposition that skips the "can we even do this?" questions wastes the most time. Put eligibility and hard limits first, keep facts apart from judgement, and name a checkable source for each sub-question.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Decomposing a raw ask | Sub-questions pull in different directions | Scope first (Lesson 2.01) |
| Opinion sub-questions | "Is X good?" with no source type | Rewrite as facts: "What do benchmarks show about X?" |
| Overlaps | Same evidence gathered twice | Merge or sharpen the wording |
| Gaps | Final answer misses a part of the decision | Ask the AI to list what is not covered |
| Judgement mixed in early | Opinions drive the fact gathering | One judgement sub-question, last |
| Too many sub-questions | 12+ items, research never ends | Narrow the scope or group into branches |
| No dependencies marked | Work done in the wrong order | Add a "Depends on" column |

---

## 📝 Exercises

### Exercise 1: Apply the three tests

Check this decomposition of "Which note-taking app should our team use?" against the three tests:

```
1. What are the best note-taking apps?
2. Which apps do people like?
3. Which apps support sharing?
4. Which apps support team sharing and permissions?
```

**Expected outcome:** 1 and 2 are not answerable as written (no criteria, opinion). 3 and 4 overlap. Gaps: cost, security and data location, and export are missing. There is no judgement sub-question.

### Exercise 2: Pick a pattern

Choose a decomposition pattern for each scoped question and write the first two sub-questions.

1. Why did our mobile app's crash rate rise after the last release?
2. How will a new local recycling rule affect our office?

**Expected outcome:** 1 cause tree ("Did crashes rise on a specific OS version?", "Do crash reports point to code changed in the release?"). 2 before / change / after ("What do we recycle now and how?", "What exactly does the new rule change, and from when?").

### Exercise 3: Decompose your own scoped question

Take the scoped question you produced in Lesson 2.01, Exercise 2. Decompose it with the strong prompt from this lesson and produce the handoff table.

**Expected outcome:** 3 to 7 sub-questions, each with a type, dependencies and likely source type, plus a gap list that you have reviewed.

---

## ✅ Key Takeaways

- A sub-question is one answerable part of the scoped question.
- Test each one: answerable, independent, and together complete.
- Keep facts and judgement separate; one judgement sub-question goes last.
- Mark dependencies so independent sub-questions can run in parallel.
- Aim for 3 to 7 sub-questions; more usually means the scope is too wide.
- The handoff table feeds the research plan in Module 3.

---
**Next:** [Success Criteria and Stop Conditions](03-success-criteria-and-stop-conditions.md)
