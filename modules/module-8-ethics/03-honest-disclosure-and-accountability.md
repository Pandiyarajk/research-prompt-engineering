# Module 8: Ethics and Responsible Research

## Lesson 3: Honest Disclosure and Accountability

---

## 🎯 Lesson Overview

**Time Required:** 45 minutes
**Difficulty:** Intermediate
**Prerequisites:** Modules 1 to 6, Lessons 8.1 and 8.2

A finished answer looks the same whether a person spent two days on it or an AI wrote it in a minute.
Readers cannot tell how much was checked, how sure you are, or what is missing, unless you tell them.
This lesson shows how to write a short disclosure note, how to show confidence and gaps to the reader,
and why a named human must stay accountable for every conclusion.

---

## 📚 What Readers Need to Know

Disclosure is not a confession. It is information the reader needs to use your work well. A reader who
knows a finding is Low confidence will treat it as a lead. A reader who does not know will treat it as a
fact.

A good disclosure answers four questions:

```
┌──────────────────────────────────────────────────────────────────────┐
│  THE DISCLOSURE NOTE: FOUR QUESTIONS                                 │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  1. WHAT DID THE AI DO?                                              │
│     Search, summarise, extract, draft, check wording, translate.     │
│                                                                      │
│  2. WHAT DID A HUMAN CHECK?                                          │
│     Sources opened, quotes compared, numbers re-calculated,          │
│     conclusions reviewed.                                            │
│                                                                      │
│  3. HOW SURE ARE WE, AND WHAT IS MISSING?                            │
│     Confidence labels from Module 6; gaps from the diversity         │
│     check in Lesson 8.1; questions not answered.                     │
│                                                                      │
│  4. WHO IS ACCOUNTABLE?                                              │
│     A named person (or role) who stands behind the conclusion        │
│     and answers questions about it.                                  │
│                                                                      │
│   Four short answers  ──►  3 to 6 lines at the end (or top) of       │
│                             the document                             │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### 1. What the AI did

Be specific and plain. "AI was used" tells the reader almost nothing. "An AI assistant searched for
sources, summarised 9 of them and drafted section 3, which I then rewrote" tells them where to look
harder.

### 2. What a human checked

This is the part readers care about most. Say what you actually did, not what you meant to do. If you
opened 6 of 9 sources, say 6. An honest "partly checked" is worth more than a vague "reviewed".

### 3. Confidence and gaps

In Module 6 you attached a **confidence label** (High, Medium or Low, with the reason) to each finding.
Show those labels to the reader for the findings that matter. Then list the gaps: questions you could
not answer, voices missing from the source set (Lesson 8.1), and anything that depends on a date.

### 4. Accountability

An AI cannot be accountable. It cannot answer follow-up questions next month, correct a mistake after a
decision, or take responsibility when something goes wrong. A person can. Every piece of research that
leads to a decision has a named owner who:

- has read the final answer in full,
- agrees with the conclusion or has stated their disagreement,
- can explain how it was reached, and
- will correct it if it turns out to be wrong.

### Policies vary: follow yours

Workplaces, clients, publishers, schools and universities set their own rules on AI use. Some ask for a
disclosure statement. Some restrict which tools may be used or for which tasks. Some forbid AI use in
certain work, such as assessed coursework. This course cannot tell you what your rules are, and they
change. **Find your policy and follow it.** Where it asks for more than this lesson, do what it asks.
Where there is no policy, the four questions above are a sensible default, and asking your manager or
teacher is better than guessing.

---

## 🔑 Key Points: Disclosure Levels

Not every piece of work needs the same note. Match it to the stakes.

| Stakes | Example | Disclosure |
|---|---|---|
| Low | A quick answer to a colleague's question in chat | One line: "AI-assisted, I checked the two links" |
| Medium | A team wiki page, a short internal report | 3 to 4 lines: AI tasks, human checks, main gaps, owner |
| High | A decision memo, a published article, a client deliverable, assessed coursework | Full note: all four questions, confidence per key finding, plus whatever your policy requires |

Two rules apply at every level:

| Rule | Why |
|---|---|
| Never overstate checking | "Fully verified" when it was not is worse than no note at all |
| Never hide a Low confidence finding inside confident wording | The reader cannot see the label you removed |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt

```
Write a disclosure statement for my report saying AI was used responsibly.
```

**What goes wrong:**

- The AI does not know what was done, so it writes generic, reassuring text.
- "Used responsibly" and "carefully reviewed" claim checks that may not have happened.
- No confidence or gaps are mentioned, because the prompt did not supply them.
- No owner is named.

### ✅ Strong Prompt

```
Help me write an honest disclosure note for a research report. Use ONLY the
facts I list below. Do not add any check, reviewer or claim of accuracy
that is not in my list. Plain language, no marketing tone.

What the AI did: [list the steps, e.g. searched, summarised sources 1-9,
drafted section 3]
What I checked myself: [list exactly, e.g. opened sources 1-6, compared all
quotes, re-did the cost calculation; did NOT open sources 7-9]
Key findings with confidence labels: [paste from Module 6]
Gaps: [paste diversity-check gaps and unanswered questions]
Owner: [name or role]
Policy requirements: [paste the relevant lines from your policy, or "none
found"]

Output: a note of 4 to 8 lines, then a list of any requirement in the
policy that my facts do not yet meet.
```

**Why it works:**

- The AI only formats facts you supplied, so it cannot invent checks.
- It forbids reassuring language that overstates the work.
- Confidence and gaps come from your own earlier steps, not from the AI's impression.
- It compares your note with your policy and tells you what is missing.

---

## 🛠️ Worked Example 1 (technical): An incident root-cause summary

**Context:** A site reliability engineer at the fictional "Litware Cloud" writes the root-cause summary
for a 40-minute service outage (illustrative). An AI tool helped read logs (with secrets and internal
addresses removed first, as in Lesson 1.3) and drafted a timeline.

### Step 1: List the facts for the note

| Item | Fact |
|---|---|
| AI did | Grouped 2,000 log lines by error type; drafted the timeline; suggested 3 possible causes |
| Human checked | Timeline against the monitoring graphs (all 12 events); reproduced cause 1 in a test environment; did not test causes 2 and 3 |
| Findings | Cause: an expired certificate on an internal service (High: reproduced). Contributing: alert went to an unused channel (Medium: one log line, confirmed with on-call) |
| Gaps | Why the renewal job failed is not yet known; causes 2 and 3 not ruled out by test |
| Owner | Service reliability lead for the platform team |
| Policy | Team template asks for "tools used" and "open questions" |

### Step 2: Run the strong prompt

**Sample output:**

```
How this summary was made
- An AI assistant grouped the error logs, drafted the event timeline and
  suggested three possible causes.
- An engineer checked all 12 timeline events against the monitoring graphs
  and reproduced the main cause in a test environment. The other two
  suggested causes were reviewed but not tested.
- Confidence: root cause (expired certificate) High, reproduced.
  Alert routing as a contributing factor Medium, based on one log line
  and the on-call engineer's account.
- Open questions: why the certificate renewal job failed; causes 2 and 3
  are not ruled out by testing.
- Owner: Service reliability lead, platform team.

Policy check: your template asks for "tools used". The note says "an AI
assistant"; add the tool category if your template wants more detail.
```

### Step 3: Human review of the note itself

The engineer reads the note against the facts table. One phrase is fine, one needs a fix: the draft said
"reviewed but not tested" for causes 2 and 3, and in fact cause 3 was not reviewed at all. She changes it
to "Cause 2 was reviewed; cause 3 was not reviewed or tested."

**What this shows:** even when you give the AI only facts, check its summary of them. Small upgrades
("reviewed") are the most common slip.

---

## 🛠️ Worked Example 2 (general): A volunteer group's grant recommendation

**Context:** A volunteer at a fictional community sports club researches which of three small grants to
apply for. The committee will vote on her recommendation.

### Step 1: Separate what is known from what is guessed

```
Here is my recommendation draft and my evidence log. For each statement in
the draft, label it:
FACT-CHECKED (I confirmed it in the funder's own guidance),
FROM-SOURCE (in a source, not confirmed),
MY JUDGEMENT (my opinion), or
UNSUPPORTED (nothing in the log).
Do not change the draft.
```

**Sample output (shortened):**

| Statement | Label |
|---|---|
| Grant A closes on 31 January | FACT-CHECKED |
| Grant B funds equipment only | FROM-SOURCE (a forum post) |
| Grant C is "easy to win" | UNSUPPORTED |
| We should apply for A first | MY JUDGEMENT |

### Step 2: Fix the draft before disclosing

She removes "easy to win" because nothing supports it. She checks Grant B's terms on the funder's page;
they say equipment and coaching, so she corrects the draft.

### Step 3: Write a short note for the committee

```
How I prepared this: I used an AI assistant to find the three grants and
summarise their guidance. I read each funder's own guidance page myself
and checked the deadlines and what each grant pays for. I could not find
past success rates for any of them, so I cannot say which is easiest to
win. The recommendation to apply for A first is my judgement. Questions
to me, as the volunteer who prepared it.
```

**Outcome:** the committee knows what is checked, what is opinion and what is unknown. They vote with
that in view, and they know who to ask.

---

## 🌍 Real-World Scenario

**Role:** a product manager at a fictional software company, "Adatum Health Apps".

**Context:** The product manager must recommend to the leadership team whether to add a medication
reminder feature for older users. She uses an AI research chain over three days: scope, gather, verify,
synthesise. The memo goes to leadership on Monday. All figures are illustrative.

### The first try

Her draft memo ended with:

```
Recommendation: build the feature. Research shows strong demand among
older users and clear health benefits.
```

There was no disclosure. The memo did not say an AI drafted most of the synthesis.

**What went wrong:** in the review meeting, a director asked, "Which research shows clear health
benefits?" The product manager looked back at her evidence log. The "clear health benefits" line came
from the AI's synthesis draft. The log had one small study with a Medium confidence label and a note
"short follow-up, self-reported". The diversity check (Lesson 8.1) had also flagged "no source from
users over 80, or from carers". None of that reached the memo. The AI's wording had turned Medium into
"clear", and she had not caught it.

### The fix: label, disclose, own

**Prompt 1: compare the memo with the log**

```
Here is my memo and my evidence log with confidence labels. For every
claim in the memo, find the log row it rests on and its confidence label.
Flag any claim whose wording is stronger than its label (for example
"clear" or "proven" on a Medium or Low row), and any claim with no row.
```

**Sample output (shortened):**

```
- "strong demand among older users": rows 3, 4 (survey of app users,
  Medium; vendor survey, Low). Wording stronger than labels.
- "clear health benefits": row 7 (small study, Medium). Wording stronger
  than label.
- No claim is unsupported.
```

**Prompt 2: rewrite the conclusion with the labels visible** (she writes it, the AI only checks it).

**Prompt 3: the disclosure note** (the strong prompt from this lesson, with her real checks listed).

### The revised memo ending

```
Recommendation: build a small version of the feature and test it with
older users and carers before a full build.

Confidence: Demand: Medium (one user survey; one vendor survey, Low).
Health benefit: Medium to Low (one small study, short follow-up,
self-reported). Gaps: no evidence from users over 80 or from carers.

How this was prepared: an AI assistant helped search, extract and draft
the synthesis. I read all 11 sources, re-checked every quote, and
rewrote the conclusion against the confidence labels. Our company's AI
use guidance was followed (disclosure in internal decision documents).

Owner: Product manager, reminders team.
```

### Outcome

- Leadership approved the smaller test instead of a full build.
- A director thanked her for the confidence line, and asked for the same format in future memos.
- When a later user study showed weaker results, nobody was surprised: the memo had said Medium to Low.

**What this shows:** the research was fine. The memo was not, because the AI's wording grew stronger
than the evidence and no one disclosed it. Labels, a disclosure note and a named owner fixed that.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| No disclosure at all | Readers assume a human did and checked everything | Add the four-question note, sized to the stakes |
| Vague disclosure | "AI tools were used" | Say which steps the AI did and which you checked |
| Overstated checking | "Fully verified" when 6 of 9 sources were opened | State exactly what was checked |
| Confidence lost in the wording | Medium findings written as "clear" or "proven" | Compare memo wording with log labels before sending |
| Gaps left out | Missing voices only in your private notes | Copy the diversity-check gaps into the final answer |
| "The AI said so" as accountability | Nobody can answer follow-up questions | Name a human owner who has read and stands behind it |
| Assuming one policy fits all | Using a school rule at work, or none at all | Find and follow the policy that applies to this work |

---

## 📝 Exercises

### Exercise 1: Write a disclosure note

Take your latest research output. Fill the facts table (AI did, human checked, findings with labels,
gaps, owner, policy) and run the strong prompt.

**Expected outcome:** a 4 to 8 line note. Then read it against your facts table and correct at least one
word if the AI upgraded anything (for example "reviewed" for "skimmed"). If nothing needed correcting,
say why you are confident.

### Exercise 2: Catch wording that outruns the evidence

Run the "compare the memo with the log" prompt from the scenario on one of your own conclusions.

**Expected outcome:** a list of claims with their labels, and every claim whose wording was stronger than
its label rewritten. Words like "clearly", "proven" and "shows" on Medium or Low rows should disappear.

### Exercise 3: Find your policy

Find the AI use policy that applies to your work or study. Write down, in your own words, three things it
requires or forbids.

**Expected outcome:** three short lines, with where you found the policy. If there is none, write who you
asked and what they said, and note that you will use the four-question note as your default.

---

## ✅ Key Takeaways

- Tell readers what the AI did and what a human checked, plainly and exactly.
- Show confidence labels and gaps for the findings that matter; never let wording outrun the evidence.
- Size the disclosure to the stakes, but never overstate the checking.
- An AI cannot be accountable. A named person reads, owns and answers for every conclusion.
- Policies on AI use differ between workplaces, clients and schools. Find yours and follow it.

---
**Next:** [Module 9: Capstone Projects](../module-9-capstone/README.md)
