# Module 7: Chaining Patterns

## Lesson 4: Templates as Pipelines

---

## 🎯 Lesson Overview

**Time Required:** 45 minutes
**Difficulty:** Advanced
**Prerequisites:** Modules 1 to 6, Module 7 Lessons 1 and 2 (Lesson 3 optional)

The course templates give you one prompt per step. A **pipeline** is those prompts written down as a
repeatable process: which templates run in which order, what each one hands to the next, where the
checks and the critique loop sit, and which version of each prompt was used. A team can rerun a pipeline
next quarter, compare the results with last time, and know whether a difference comes from new evidence
or from a changed prompt. This lesson turns the templates into such a pipeline and shows a short worked
run.

---

## 📚 From Templates to a Pipeline

```
┌──────────────────────────────────────────────────────────────────────┐
│  A RESEARCH PIPELINE                                                 │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  pipeline/                                                           │
│   ├── README.md        what it answers, how to run, who owns it      │
│   ├── CHANGELOG.md     what changed in which prompt version          │
│   ├── prompts/                                                       │
│   │    ├── 01-scope.v2.md         ┐                                  │
│   │    ├── 02-decompose.v1.md     │ one file per step,               │
│   │    ├── 05-extract.v3.md       │ version in the name,             │
│   │    ├── 06-verify.v2.md        │ handoff format at the end,       │
│   │    ├── 07-synthesise.v1.md    │ input check at the start         │
│   │    └── 08-critique.v2.md      ┘                                  │
│   ├── formats/          brief, plan table, evidence log, verify      │
│   └── runs/                                                          │
│        └── 2026-12-run-01/  inputs, every step output, run log       │
│                                                                      │
│  Run:  brief ─► 02 ─► 03 ─► 05 ─► 06 ─► 07 ─► 08 (loop) ─► 09        │
│        each arrow = a handoff format + an input check                │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

A pipeline has five parts:

| Part | What it holds | Why |
|---|---|---|
| **Prompts** | One file per step, filled from the course templates, with fixed placeholders | Everyone runs the same prompt |
| **Formats** | The handoff formats from Lesson 1, written once | Steps and people agree on columns and IDs |
| **Checks** | The input check for each step and the stop rules from Lesson 2 | Broken handoffs and endless loops are caught |
| **Versions** | A version number per prompt and a changelog | You can tell why two runs differ |
| **Run log** | For each run: date, prompt versions, tool capabilities, inputs, outputs, stop reasons | A run can be checked, repeated or compared |

### Placeholders: what changes per run, what does not

Split every template into **fixed text** (rules, format, checks) and **placeholders** (question, sources,
dates). Only placeholders change between runs. If someone wants to change fixed text, that is a new
prompt version, not an edit during a run.

```
FIXED: "Quote exactly. If you paraphrase, write (paraphrase)..."
PLACEHOLDER: [SOURCES], [ACCESS DATE], [SUB-QUESTIONS]
```

### Versioning prompts

Treat a prompt like any other shared document that affects results:

- **Version in the file name or header** (`06-verify.v2.md`), and in every run log.
- **A changelog line per change:** what changed, why, which run showed the problem.
- **Change one prompt at a time** when you can, so you can see its effect.
- **Rerun a known case after a change.** Keep one small, fixed source pack and its expected outputs (a
  "reference run"). After changing a prompt, run the reference case and compare.
- **Record tool capabilities, not only prompt versions.** The same prompt can behave differently in a
  tool with live search and in one limited to a source pack, or after the tool itself is updated. Write
  down what the tool could do on the run date.

AI output is not fully repeatable, even with the same prompt and inputs. A reference run checks that the
**shape** and the **key findings** hold: the same columns, the same gaps reported, the same conclusion
within the stated confidence. It does not check that every word matches.

### Who owns what

A team pipeline needs a named owner (a role) who approves prompt changes and keeps the reference run up to
date. Without one, prompts drift as each person "fixes" them for their own question.

---

## 🔑 Pipeline Checklist

| Item | Question to ask |
|---|---|
| README | Could a new team member run it from the README alone? |
| Prompt files | Does each step have one file with a version and a handoff format? |
| Input checks | Does each step check what it receives and stop on failure? |
| Critique loop | Is there a critique step with stop rules and a second reviewer for key output? |
| Changelog | Is every change to fixed text recorded with a reason? |
| Reference run | Is there a small fixed case to rerun after changes? |
| Run log | Does every run record date, versions, tool capabilities, inputs, stop reasons? |
| Privacy | Are prompts and run logs free of private data, so they can be shared? |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt (a "pipeline" kept in one person's chat history)

```
Same as last time, but for the new vendor list. Use the prompts we used
in October.
```

**What goes wrong:**

- Nobody knows exactly which prompts were used in October; some were edited during the run.
- "Same as last time" depends on one person's memory and one chat history.
- When this run gives a different answer, you cannot tell whether the evidence or the prompts changed.

### ✅ Strong Prompt (a pipeline step file)

```
# Step 06: Verify   (version v2, Nov-2026)
# Input: evidence log (format: formats/evidence-log.md)
# Output: verify report (format: formats/verify-report.md)
# Changelog: v2 adds "superseded by" check after run 2026-10-run-02
#            missed a newer specification version.

INPUT CHECK
1. Evidence log has the 9 columns in order.
2. Every Sub-q is in the brief; every Source is in the source list.
3. COVERAGE line present.
If any check fails: output "INPUT CHECK FAILED", list failures, stop.

TASK
Verify this evidence log. Today is [DATE].
[... fixed text from the course Verify template ...]
Also: for each source, is there a newer version of the same document in
the source list? If yes, name it under "Superseded by".

OUTPUT
The verify report, then:
CAVEAT LIST: <row IDs>
GAPS: <sub-question IDs>
STEP 06 v2 DONE
```

And the run log entry the person running it fills in:

```
RUN 2026-12-run-01
Question: [scoped question, one line]
Date: Dec-2026        Runner: QA analyst (role)
Tool capabilities: source pack only, no live search, long context
Prompt versions: 01 v2, 02 v1, 03 v1, 05 v3, 06 v2, 07 v1, 08 v2
Inputs: source pack sp-2026-12 (14 documents)
Stop reasons: research = all sub-questions covered;
              critique loop = Done after round 2
Open issues: 1 (see 08 output)
```

**Why it works:**

- The step file says what it takes, what it returns and what changed, so anyone can run it.
- The input check is part of the prompt, not something to remember.
- The run log ties the result to exact prompt versions, tool capabilities and inputs, so two runs can be
  compared honestly.

---

## 🛠️ Worked Example 1 (technical): A quarterly dependency-risk pipeline

**Context:** The fictional Fabrikam Software QA team reviews, each quarter, whether the open-source test
libraries it depends on have new major releases, deprecations or security advisories that affect its test
suites. Until now, one engineer did it in a chat each quarter, and the results were hard to compare.

### Step 1: Write the README

```
# Dependency-risk research pipeline
Answers: For each library on the list, is there a change since last
quarter that needs action by the QA team (upgrade, migration, risk)?
Run: quarterly, first week. Owner: QA automation lead (role).
Inputs: libraries.csv (name, current version), a source pack of each
  library's changelog, release notes and public advisory pages,
  collected on the run date.
Steps: 01 scope (fixed brief, reused) -> 05 extract -> 06 verify ->
  07 synthesise (one row per library) -> 08 critique -> 09 report
Reference run: runs/reference/ (3 libraries, known answers)
Never paste: internal repository URLs, credentials, customer names.
```

Decompose and Plan are skipped after the first run: the brief and sub-questions are the same every
quarter (one set per library), so they are kept as a fixed file. This is a normal pipeline choice, and
the README says so.

### Step 2: Fix the synthesis format

The quarterly output must be comparable, so step 07 returns a fixed table:

| Library | Current | Latest | Change type | Action needed | Rows | Confidence |
|---|---|---|---|---|---|---|
| lib-alpha | 4.2 | 5.0 | Major release, breaking API | Plan migration | R3, R4 | High |
| lib-beta | 2.1 | 2.1 | None | None | R7 | High |
| lib-gamma | 1.8 | 1.9 | Deprecation notice for one function we use | Check usage | R9 | Medium |

(Library names and versions are fictional.)

### Step 3: A prompt change, and the reference run

In run 2 the critique step found that the verify step missed a deprecation listed only in a
"Deprecations" section further down a changelog. The owner changed step 05 (extract) to v3: "read every
section of a changelog, including deprecations and security notes, before extracting".

Before using v3 for real, she ran the reference case:

```
REFERENCE RUN with 05 v3
Expected: lib-ref-1 major, lib-ref-2 none, lib-ref-3 deprecation.
Got:      lib-ref-1 major, lib-ref-2 none, lib-ref-3 deprecation.
Shape: same columns, same gaps. PASS.
```

With v2 the reference run had returned "none" for lib-ref-3, which is the bug the change fixes.

### Step 4: Compare quarters

Because each run log lists prompt versions, the team can read a difference between Q3 and Q4 correctly:
lib-gamma's new deprecation row in Q4 came from the extract change (v3), not necessarily from a new
release. The verify step's publication date column confirmed the deprecation note was already present in
Q3's changelog. The pipeline had missed it then; the run log made that visible.

---

## 🛠️ Worked Example 2 (general): A family's yearly insurance renewal pipeline

**Context:** Each year a household reviews its home and car insurance before renewal. The person who did
it last year has forgotten how. They decide to keep a small pipeline in a shared folder.

### The pipeline folder (shortened)

```
insurance-review/
  README.md     when to run (6 weeks before renewal), what to collect
  prompts/
    scope.v1.md       fixed brief: cover needed, excess limit, budget
    extract.v1.md     from quote documents to an evidence log
    compare.v1.md     comparison matrix (Module 6, Lesson 2)
    critique.v1.md    fault table, stop after 2 rounds
  runs/
    2025/  quotes (no policy numbers), matrix, decision, run log
    2026/
```

The scope file holds the fixed criteria: must-haves (cover level, legal cover), weighted items (price,
excess, claims rating from an independent source). Personal details are never in the prompts. Policy
numbers and addresses stay out of the files.

### The 2026 run (illustrative)

The run log shows the same prompt versions as 2025, so the matrices are directly comparable. The 2026
matrix shows the current insurer's price up by an illustrative 18%, and one competitor with the same cover
for less, but an "excess: not found" cell. The critique step flags the gap as NEEDS NEW EVIDENCE. They ask
the competitor for the excess figure before deciding.

### One change, recorded

They notice last year's compare prompt did not weigh the excess at all. They create `compare.v2.md` with
excess as a weighted criterion and write in the changelog: "v2: excess added as a criterion after 2026
run, because a low price with a high excess looked better than it was."

**What you learned:** a pipeline does not need software. A folder with versioned prompts, a README and a
run log is enough for a household to repeat a decision well and learn from last year.

---

## 🌍 Real-World Scenario

**Role:** a procurement officer at a fictional hospital trust, "Acme Clinic Group".

**Context:** The officer runs supplier research for equipment purchases about once a month. Three
colleagues do the same. Each has a personal set of prompts that started from the same course templates and
has since drifted.

### What went wrong first

Two colleagues researched suppliers for similar items in the same month and reached different conclusions
about the same supplier's delivery reliability. When the head of procurement asked why, nobody could say.
One colleague's synthesis prompt allowed "industry reputation" as evidence; the other's required documented
delivery records. Neither prompt was written down anywhere outside a chat history, and neither person knew
the other's prompt had changed.

### The fix: one shared, versioned pipeline

The team agreed on one pipeline, owned by the senior procurement officer (as a role):

```
procurement-research/
  README.md          scope, steps, owner, what never goes in a prompt
  CHANGELOG.md
  prompts/  01-scope.v1  03-plan.v1  05-extract.v1  06-verify.v1
            07-matrix.v1  08-critique.v1  09-memo.v1
  formats/  brief  plan-table  evidence-log  verify-report  matrix
  reference/ one past purchase with a known good result
  runs/
```

Rules they wrote into the README:

- Evidence of delivery reliability must be a documented record (contract performance report, a reference
  from another buyer in writing). "Reputation" is a caveat, never support.
- Prompt changes go through the owner, get a new version and a changelog line, and must pass the
  reference run.
- Every memo states the pipeline version at the bottom.

### Outcome

The next disagreement was easy to trace: one run used `07-matrix.v1`, the other a newer `v2` that added a
criterion. The head of procurement could see exactly why the results differed and decide which version to
use going forward. After a few months the team retired the personal prompt sets. (Organisation and
process are fictional.)

**What this shows:** when a team shares a task, prompts are shared tools. Unversioned prompts make results
impossible to compare or explain.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Pipeline lives in one chat history | "Same as last time" cannot be repeated | Save each step as a prompt file with a version |
| Editing fixed text during a run | Two runs differ and nobody knows why | Only placeholders change in a run; fixed text changes make a new version |
| No run log | Results cannot be compared over time | Log date, versions, tool capabilities, inputs, stop reasons |
| Changing several prompts at once | You cannot tell which change helped or hurt | One change at a time where possible, then the reference run |
| No reference run | A prompt change breaks a step silently | Keep a small fixed case and rerun it after every change |
| Expecting identical wording each run | False alarms on harmless differences | Compare shape and key findings, not every word |
| No owner | Prompts drift into personal variants | Name an owner role who approves changes |
| Private data in prompt files | Pipeline cannot be shared or reused | Placeholders for anything personal; a "never paste" list in the README |

---

## 📝 Exercises

### Exercise 1: Build a pipeline folder

Take the course templates and create a folder with a README, a changelog, one prompt file per step you
use, and the formats from Lesson 1.

**Expected outcome:** a README that names the question type, the steps in order, the owner role and a
"never paste" list; each prompt file has a version and states its input and output formats.

### Exercise 2: Reference run

Choose a small fixed source pack (3 to 5 documents) and run your pipeline on it. Save the outputs as the
reference.

**Expected outcome:** a `reference/` folder with the inputs, the expected key findings and gaps, and a run
log.

### Exercise 3: Change one prompt

Make one improvement to one prompt. Give it a new version, write the changelog line, and rerun the
reference case.

**Expected outcome:** a changelog entry with the reason, and a short comparison: what stayed the same
(shape, key findings) and what changed.

---

## ✅ Key Takeaways

- A pipeline is the course templates written down as a repeatable process: prompts, formats, checks,
  versions and a run log.
- Only placeholders change during a run. Changing fixed text creates a new prompt version.
- Keep a changelog, change one prompt at a time, and rerun a small reference case after each change.
- Record tool capabilities in the run log; the same prompt can behave differently in a different tool.
- Compare runs by shape and key findings, not exact wording.
- A shared pipeline needs an owner and a "never paste" list.

---
**Next:** [Module 8: Ethics and Responsible Research](../module-8-ethics/README.md)
