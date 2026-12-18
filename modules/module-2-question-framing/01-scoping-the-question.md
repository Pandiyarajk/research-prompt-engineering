# Module 2: Question Framing

## Lesson 1: Scoping the Question

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Beginner
**Prerequisites:** Module 1

A vague question gets a vague answer, however good the tool. Scoping is the first step of the research chain: you state who the answer is for, why they need it, and where its boundaries are. This lesson gives you a simple scoping frame and a prompt that makes the AI ask you the right questions before it answers.

---

## 📚 What Is a Scoped Question?

A **scoped question** is the question with its audience, purpose and boundaries stated. Boundaries are usually time, region and depth.

```
┌──────────────────────────────────────────────────────────────────┐
│  THE SCOPING FRAME                                               │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│   RAW ASK:  "Is remote work more productive?"                    │
│                                                                  │
│   + AUDIENCE   Who will read the answer?                         │
│                -> a team lead deciding on office days            │
│                                                                  │
│   + PURPOSE    What decision or action does it support?          │
│                -> choose 2 or 3 office days for a dev team       │
│                                                                  │
│   + BOUNDARIES                                                   │
│       Time     -> studies from the last 5 years                  │
│       Region   -> comparable labour markets to ours              │
│       Depth    -> one-page summary, not a literature review      │
│                                                                  │
│   + EXCLUSIONS What is out of scope?                             │
│                -> fully remote companies, non-desk jobs          │
│                                                                  │
│   = SCOPED QUESTION                                              │
│     "For a team lead choosing between 2 and 3 office days for    │
│      a software team, what does research from the last 5        │
│      years in comparable labour markets say about hybrid         │
│      schedules and productivity? One page. Excludes fully        │
│      remote firms and non-desk roles."                           │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### The Five Parts

| Part | Question to answer | Why it matters |
|---|---|---|
| Audience | Who reads the answer? | Sets vocabulary, depth and what counts as obvious |
| Purpose | What decision or action does it support? | Tells you which facts matter and which are trivia |
| Time | Which period? | Facts change; old sources may mislead |
| Region | Which country, market or jurisdiction? | Laws, prices and norms differ by place |
| Depth | How much detail and how long? | Stops a quick check turning into a thesis |

Add **exclusions** when there is an obvious neighbouring topic that would pull the research off course.

### Purpose Is the Most Important Part

Two people can ask the same words for different reasons. "What is the cheapest way to host a website?" means something different to:

- a student who wants a free portfolio page, and
- a shop owner who needs payments, uptime and support.

The purpose decides what "cheapest" includes. If you can state only one part of the scope, state the purpose.

### Let the AI Interview You

You do not have to think of every boundary yourself. A clarifying-question prompt makes the AI list what it would need to know. You answer, and it drafts the scoped question.

```
┌────────────────┐   1. raw ask    ┌────────────────┐
│      You       │ ──────────────► │       AI       │
│                │ ◄────────────── │                │
│                │  2. questions   │                │
│                │ ──────────────► │                │
│                │   3. answers    │                │
│                │ ◄────────────── │                │
│                │ 4. draft scoped │                │
│                │    question     │                │
│  5. you edit   │                 │                │
│  and approve   │                 │                │
└────────────────┘                 └────────────────┘
```

Step 5 matters. The AI drafts, you own the final scoped question. It becomes the handoff to the Decompose step in the next lesson.

### Handoff Format for the Scope Step

Agree a fixed shape so the next step can use it:

```
SCOPED QUESTION: <one or two sentences>
AUDIENCE: <who>
PURPOSE: <decision or action>
TIME: <period>
REGION: <place, or "not relevant">
DEPTH: <length and level>
EXCLUSIONS: <list, or "none">
ASSUMPTIONS: <anything the AI assumed that you have not confirmed>
```

The ASSUMPTIONS line is a safety net. It shows you what the AI filled in by itself.

---

## 🔑 Key Points

| Idea | Practical rule |
|---|---|
| Scoped question | State audience, purpose, time, region, depth |
| Purpose first | If you state only one part, state the purpose |
| Exclusions | Name the nearby topic you do not want |
| Clarifying questions | Let the AI ask before it answers |
| You approve | The AI drafts; you edit and own the scope |
| Assumptions line | Makes silent guesses visible |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak: raw ask

```
Research password policies.
```

**What goes wrong:**

- For whom? A home user, a small business, a regulated organisation?
- To do what? Write a policy, audit one, pass an exam?
- Which standard, which country, which year?
- The AI picks its own scope and may base it on guidance that has since been revised.

### ✅ Strong: scoping prompt

```
I want to research password policies. Do not research yet.

Step 1: Ask me up to 6 clarifying questions about audience, purpose,
time period, region, depth and exclusions. Ask only questions whose answer
would change the research.

Step 2: After I answer, write the scoped question in this format:
SCOPED QUESTION:
AUDIENCE:
PURPOSE:
TIME:
REGION:
DEPTH:
EXCLUSIONS:
ASSUMPTIONS: (anything you assumed that I did not confirm)
```

**Why it works:**

- It separates scoping from research.
- It limits the number of questions, so you are not buried.
- "Only questions whose answer would change the research" filters out filler.
- The output is a fixed handoff format with an assumptions line.

---

## 🛠️ Worked Example 1 (technical): Scoping a Flaky Test Investigation

**Situation:** A QA lead at the fictional Northwind Logistics says: "Find out why our tests are flaky." The engineer uses the chain to scope it.

**Prompt 1: ask for clarifying questions**

```
My lead asked: "Find out why our tests are flaky." Do not investigate yet.
Ask me up to 6 clarifying questions whose answers would change how I
research this. Number them.
```

Sample output:

```
1. Which test suite(s): unit, API, UI end-to-end?
2. How do you define flaky: fails then passes on retry with no code change?
3. Over what period, and how many runs do you have data for?
4. Is the goal a root-cause report, a ranked fix list, or a policy
   (for example quarantine rules)?
5. Who reads the result: the lead only, the whole team, management?
6. Are environment issues (test machines, network) in scope or only
   test code?
```

**Engineer's answers:**

```
1. UI end-to-end suite only.
2. Yes: failed, then passed on rerun with the same commit.
3. Last 30 days of CI runs.
4. A ranked list of the top causes with one fix proposal each.
5. The lead and the 4 engineers on the team.
6. Both, but we cannot change the CI hardware this quarter.
```

**Prompt 2: draft the scoped question**

```
Using my answers, write the scoped question in this format:
SCOPED QUESTION / AUDIENCE / PURPOSE / TIME / REGION / DEPTH /
EXCLUSIONS / ASSUMPTIONS
```

Sample output:

```
SCOPED QUESTION: What are the most frequent causes of flaky UI end-to-end
tests in our suite over the last 30 days, and what single fix is proposed
for each?
AUDIENCE: QA lead and 4 engineers (technical)
PURPOSE: Choose which flaky-test fixes to schedule next sprint
TIME: Last 30 days of CI runs
REGION: Not relevant
DEPTH: Ranked top 5 causes, one paragraph and one fix each
EXCLUSIONS: Unit and API suites; CI hardware changes
ASSUMPTIONS: Flaky means fail then pass on rerun of the same commit;
CI history for 30 days is available and complete
```

**Engineer's edit:** changes "top 5" to "top 3 to 5" because there may be fewer real causes, and confirms the assumptions with the lead.

**Result:** a task that could have taken weeks now has a clear audience, a decision it supports, a time window and a size. The Decompose step can start.

---

## 🛠️ Worked Example 2 (general): Scoping a Family Decision About a Used Car

**Situation:** A parent says: "Help me figure out which used car to buy."

**Prompt 1**

```
I want to buy a used car. Do not recommend any car yet. Ask me up to 6
questions whose answers would change which cars I should research.
```

Sample output:

```
1. What is your total budget, including tax and registration?
2. What will it mainly be used for: commuting, family trips, towing?
3. How many seats and how much boot space do you need?
4. Which country or region are you buying in?
5. Any fuel or power preference (petrol, diesel, hybrid, electric)?
6. How long do you plan to keep it?
```

**Answers (illustrative):** budget 12,000 in local currency all-in; school runs and one long trip a month; 5 seats, a pushchair in the boot; buying locally; no diesel; keep 5 years or more.

**Prompt 2**

```
Write the scoped question using the format: SCOPED QUESTION / AUDIENCE /
PURPOSE / TIME / REGION / DEPTH / EXCLUSIONS / ASSUMPTIONS.
```

Sample output:

```
SCOPED QUESTION: Which used 5-seat cars available locally for up to 12,000
all-in fit a family's school runs and monthly long trips, have space for a
pushchair, and have good reliability records for 5+ years of ownership?
AUDIENCE: The parent (non-technical)
PURPOSE: Shortlist 3 models to view and test-drive
TIME: Models from roughly the last 8 to 10 model years
REGION: Local market (buyer's country)
DEPTH: Shortlist of 3 with a short reason each
EXCLUSIONS: Diesel; cars over budget even if negotiable
ASSUMPTIONS: "Last 8 to 10 model years" was inferred from the budget,
not stated by you
```

**Parent's edit:** keeps it, but adds "insurance group must be moderate" to the purpose, because insurance for new drivers in the household is a known cost.

**Result:** instead of a generic list of "best used cars", the research will produce a shortlist that fits this family's budget, use and region.

---

## 🌍 Real-World Scenario: A Business Analyst Is Asked "Why Are Customers Leaving?"

**Role:** product / business analyst

**Context:** A business analyst at the fictional Northwind Meals, a meal-kit subscription company, gets a message from the head of product on Monday: "Churn is up. Find out why customers are leaving and what competitors do about it. Need something for the board pack." The board pack is due in 9 days.

### First try: research the ask as written

```
Why do customers cancel meal-kit subscriptions, and what do competitors
do to keep them?
```

Sample output (abridged):

```
Common reasons include price, lack of variety, too much packaging and
time to cook. Competitors use pause options, discounts and flexible
plans...
```

**What went wrong:**

- It answered a general industry question. The head of product wanted to know about Northwind's customers.
- "Churn is up" had no time frame. Up since when, and by how much?
- "For the board pack" meant one slide and a recommendation, not an essay. The analyst spent two days on a 12-page summary of competitor offers that the board would never read.
- "What competitors do" pulled in large companies whose public information is mostly marketing, which was hard to verify.

### The fix: scope first, with the person who asked

**Prompt 1: clarifying questions**

```
My head of product asked: "Churn is up. Find out why customers are
leaving and what competitors do about it. Need something for the board
pack." Do not research yet. Ask me up to 6 clarifying questions whose
answers would change how I research this. Number them.
```

Sample output:

```
1. What churn measure and period: monthly cancellations, over which months?
2. Which customers: all, new (first 3 months), or long-term?
3. What decision will the board make with this?
4. What internal data exists: cancellation reasons, surveys, support tickets?
5. Is competitor research needed, or only as context?
6. What format and length does the board pack allow?
```

The analyst takes the six questions to a 10-minute call with the head of product. Answers (illustrative):

```
1. Monthly cancellations rose from 6% to 8% over the last 3 months.
2. Mainly customers in their first 3 months.
3. Whether to fund a "skip a week" feature or a first-month discount.
4. Cancellation-reason dropdown, exit survey free text, support tickets.
5. Only: do competitors offer skip-a-week? Yes or no, with a source.
6. One slide plus one page of backup.
```

**Prompt 2: the scoped question**

```
Using these answers, write the scoped question in this format:
SCOPED QUESTION / AUDIENCE / PURPOSE / TIME / REGION / DEPTH /
EXCLUSIONS / ASSUMPTIONS
```

Sample output:

```
SCOPED QUESTION: What are the top reasons customers in their first 3
months cancelled in the last 3 months, and does the evidence favour a
skip-a-week feature or a first-month discount?
AUDIENCE: Board (non-specialist), via head of product
PURPOSE: Choose which of two retention options to fund
TIME: Cancellations in the last 3 months
REGION: Our current delivery area
DEPTH: One slide, one backup page
EXCLUSIONS: Long-term customers; full competitor review (only a yes/no
on skip-a-week for 3 named competitors, from their public pages)
ASSUMPTIONS: Cancellation reasons in the dropdown are filled in for most
cancellations (check the completion rate first)
```

**Outcome:** checking the assumption showed the dropdown was skipped by 45% of cancellers (illustrative), so the analyst added exit-survey text to the sources. The top reason for new customers was "too many boxes when I'm away", which points to skip-a-week. The board pack was one slide, delivered in 5 days.

**Lesson:** a vague ask from a senior person usually hides a specific decision. Ask for the decision, the time window and the format before researching, and test the assumptions the scope depends on.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Skipping scope | Answer is general and long | Run the clarifying-question prompt first |
| Too many clarifying questions | You get 20 questions and give up | Cap at 5 or 6, "only those that change the answer" |
| Accepting AI assumptions silently | Later research rests on a guess | Read the ASSUMPTIONS line and confirm or fix each item |
| No purpose stated | Research collects trivia | Write the decision the answer supports |
| Boundaries too wide | "All countries, all time" | Pick the period and region that match the decision |
| Boundaries too narrow | No sources exist for that slice | Widen one boundary and say why |
| Scope drifts later | New topics creep in during gathering | Keep the scoped question visible; changes are a new version |

---

## 📝 Exercises

### Exercise 1: Fill the frame

Scope this raw ask using the five parts plus exclusions: "Should we use a monorepo?"

**Expected outcome:** Something like: audience is the engineering lead; purpose is to decide repository structure for 3 related services; time is current tooling; region not relevant; depth is a 1-page pros and cons with a recommendation; exclusions are build-system migration costs for unrelated teams.

### Exercise 2: Run the interview

Pick a real question from your own work or life (no private data, see Lesson 1.03). Run the clarifying-question prompt, answer the questions and get the scoped question in the handoff format.

**Expected outcome:** A completed handoff block with an ASSUMPTIONS line you have checked and edited.

### Exercise 3: Find the missing part

Which part of the scope is missing from each?

1. "For our finance team, summarise changes to expense rules, one page."
2. "What do customers in Europe think of subscription pricing in 2026?"
3. "Explain container security for new hires in the platform team."

**Expected outcome:** 1 missing time and region (which rules, which year, which jurisdiction). 2 missing audience and purpose (who will use this and for what decision). 3 missing depth and purpose (onboarding talk or written guide, how long, to achieve what).

---

## ✅ Key Takeaways

- A scoped question states audience, purpose and boundaries (time, region, depth), plus exclusions.
- Purpose is the most important part: it decides which facts matter.
- Ask the AI to interview you with a capped number of clarifying questions.
- The AI drafts the scope; you edit and approve it.
- An ASSUMPTIONS line exposes silent guesses before they spread down the chain.
- The scoped question is the handoff to the Decompose step.

---
**Next:** [Decomposing into Sub-Questions](02-decomposing-into-sub-questions.md)
