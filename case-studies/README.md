# Case Studies: Research Chains End to End

The lessons teach one step at a time. A case study shows the **whole chain** on one realistic
question, from the first vague ask to the final deliverable:

```
Scope -> Decompose -> Plan -> Gather -> Extract (evidence log) -> Verify -> Synthesise -> Review
```

Every case shows each prompt in full, a short sample output, an excerpt of the evidence log,
at least one thing that went wrong (and how verification caught it), the final deliverable,
and a "Try it yourself" variant.

---

## Before you read

- **Everything is fictional.** Organisations, products, libraries, reports and URLs are made up.
  URLs use `example.com`, `example.org` or `example.net`, which are reserved for examples.
- **Numbers are illustrative.** They show how to reason with evidence, not real facts. Do not
  quote them as real figures.
- **Sample outputs are short.** A real AI reply is longer. We cut it to the part that matters
  for the next step.
- **Tools are described by capability** (has web search, reads files, shows citations), never
  by brand. See [Lesson 1.2](../modules/module-1-foundations/02-tool-types-by-capability.md).

---

## The cases

| # | Case | Role | Question | Chain steps highlighted | Time |
|---|------|------|----------|-------------------------|------|
| 1 | [Flaky test root cause](01-qa-flaky-test-root-cause.md) | QA engineer | Why do checkout tests fail on CI one run in five? | Decompose, Extract from logs, Verify (correlation vs cause) | 40 min |
| 2 | [Choosing a library](02-developer-library-choice.md) | Developer | Which job-queue library fits our order service? | Plan, Query design, Verify (recency, vendor claims) | 45 min |
| 3 | [Build vs buy memo](03-manager-build-vs-buy.md) | Engineering manager | Build or buy a feature-flag service? | Scope, Synthesise (decision memo), Review | 45 min |
| 4 | [Market sizing](04-analyst-market-sizing.md) | Business analyst | How big is the market for a cycle-courier app in one region? | Decompose, Cross-check, Confidence and ranges | 50 min |
| 5 | [Literature review](05-student-literature-review.md) | Student | What does research say about spaced practice for adult learners? | Gather, Citation checks, Synthesis (not summary) | 50 min |
| 6 | [Big purchase](06-personal-big-purchase.md) | Household | Electric or hybrid car for our next five years? | Scope, Comparison matrix, Stop conditions | 40 min |

---

## How to use them

1. **Pick a case close to your work.** Read it once from top to bottom to see the flow.
2. **Re-run it with your own tool.** Copy each prompt, replace the bracketed parts with your
   own context, and compare your output to the sample. Differences are normal; focus on the
   handoff format.
3. **Study the "What went wrong" box.** Each case has one real-world failure: a hallucinated
   citation, an outdated source, a vendor claim taken as fact, a correlation read as a cause.
   Ask yourself which step would have caught it in your own work.
4. **Do the "Try it yourself" variant.** It changes one thing (the audience, the boundaries, the
   evidence type) so you practise adapting the chain instead of copying it.
5. **Score your result** with the rubric in
   [Lesson 6.4](../modules/module-6-synthesis/04-evaluating-research-output.md).

### For trainers

- Each case fits one 40 to 50 minute session: 10 minutes reading, 25 minutes re-running the
  chain in pairs, 10 minutes comparing deliverables.
- Pair a technical case (1, 2, 3) with a general one (4, 5, 6) so mixed groups both get
  something familiar.
- The templates used in every case are in
  [templates/research-prompt-templates.md](../templates/research-prompt-templates.md).

---

## Where each step is taught

| Step | Lesson |
|------|--------|
| Scope | [2.1 Scoping the question](../modules/module-2-question-framing/01-scoping-the-question.md) |
| Decompose | [2.2 Decomposing into sub-questions](../modules/module-2-question-framing/02-decomposing-into-sub-questions.md) |
| Stop conditions | [2.3 Success criteria and stop conditions](../modules/module-2-question-framing/03-success-criteria-and-stop-conditions.md) |
| Plan | [3.1 Plan-first prompts](../modules/module-3-research-planning/01-plan-first-prompts.md) |
| Queries | [3.2 Search query design](../modules/module-3-research-planning/02-search-query-design.md) |
| Sources | [3.3 Source strategy](../modules/module-3-research-planning/03-source-strategy.md) |
| Gather | [4.1 Iterative search loops](../modules/module-4-gathering/01-iterative-search-loops.md) |
| Extract | [4.2 Extraction and the evidence log](../modules/module-4-gathering/02-extraction-and-evidence-log.md) |
| Long documents | [4.3 Long documents and context](../modules/module-4-gathering/03-long-documents-and-context.md) |
| Verify | [5.1 to 5.4](../modules/module-5-verification/README.md) |
| Synthesise | [6.1 Summarise vs synthesise](../modules/module-6-synthesis/01-summarise-vs-synthesise.md), [6.2 Matrices and memos](../modules/module-6-synthesis/02-comparison-matrices-and-decision-memos.md) |
| Confidence | [6.3 Confidence and uncertainty](../modules/module-6-synthesis/03-confidence-and-uncertainty.md) |
| Review | [6.4 Evaluating research output](../modules/module-6-synthesis/04-evaluating-research-output.md) |
