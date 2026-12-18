# MCQ Assessment: Module 7, Chaining Patterns

## Section 1: Handoff Formats

Q1. What is a handoff format?
A. The final report given to the reader
B. The structured output of one step that the next step takes as input
C. The file type a tool exports
D. A summary of the whole chain
✅ Answer: B
📌 Concept: Glossary definition; each step's output is the next step's input.

Q2. Why does free text between steps break a research chain?
A. It is too short
B. The AI cannot read paragraphs
C. Guesses can become findings, gaps are hidden and claims lose their IDs
D. Free text is always wrong
✅ Answer: C
📌 Concept: Without structure, losses and promotions of guesses go unnoticed.

Q3. Which three parts does a good handoff format have?
A. Title, summary, conclusion
B. Fixed fields, IDs that persist, explicit gap markers
C. Headings, bullet points, bold text
D. A question, an answer, a score
✅ Answer: B
📌 Concept: Structure, traceability and visible gaps.

Q4. A step receives an evidence log with a missing column. What should its input check do?
A. Guess the missing column and continue
B. Ignore it
C. Output "INPUT CHECK FAILED", list the failures and stop
D. Rewrite the whole log
✅ Answer: C
📌 Concept: Every step checks what it receives before it builds on it.

Q5. Which handoff format is pasted into every later step?
A. The research brief
B. The plan table
C. The verify report
D. The critique fault table
✅ Answer: A
📌 Concept: The brief travels with the chain so no step loses the scoped question.

Q6. Why should row IDs never be renumbered between steps?
A. Renumbering is slow
B. Citations in later steps would point to the wrong rows
C. Tools cannot count
D. It makes tables longer
✅ Answer: B
📌 Concept: Persistent IDs keep citations valid.

## Section 2: Critique and Reflection Loops

Q7. Why does "Review your answer and improve it" often fail?
A. It is too long
B. It checks against nothing and returns a rewrite instead of faults
C. AI tools refuse to review
D. It always deletes the citations
✅ Answer: B
📌 Concept: Critique needs the evidence and a fault-table output.

Q8. What makes a second-reviewer prompt different from self-critique?
A. It runs in a fresh session with only the inputs, not the writer's reasoning
B. It always uses a more expensive tool
C. It rewrites the draft
D. It does not need the evidence log
✅ Answer: A
📌 Concept: A fresh reviewer does not share the writer's blind spots.

Q9. A critique finds a High fault that needs evidence not in the log. What should happen?
A. Reword the sentence until it sounds right
B. Delete the whole draft
C. Mark it NEEDS NEW EVIDENCE, stop revising it and send it back to Gather
D. Run five more critique rounds
✅ Answer: C
📌 Concept: Rewording cannot fix missing evidence ("wrong step" stop rule).

Q10. Round 2 of a critique loop finds only Low (wording) faults. What does this suggest?
A. Run at least three more rounds
B. The loop has done its useful work and should stop
C. The critique prompt is broken
D. The draft must be rewritten from scratch
✅ Answer: B
📌 Concept: Only Low faults is a sign the loop would just repeat.

Q11. Which is NOT one of the stop rules in Lesson 2?
A. Done: no High faults left
B. Budget: maximum number of rounds
C. No progress: score or fault count did not improve
D. The draft sounds confident
✅ Answer: D
📌 Concept: Stop rules are Done, Budget, No progress and Wrong step.

Q12. What happens to faults that remain when the loop stops for a reason other than "Done"?
A. They are dropped
B. They are listed as open issues in the output
C. They are fixed by guessing
D. They are hidden in a footnote
✅ Answer: B
📌 Concept: Unresolved faults stay visible to the reader.

## Section 3: Research Agents and Orchestration (optional track)

Q13. When do several parallel sub-researchers help most?
A. When each sub-question depends on the last answer
B. When the sub-questions are independent and there are many sources
C. When there are only three known sources
D. When you have not yet scoped the question
✅ Answer: B
📌 Concept: Parallelise only independent work.

Q14. Which task should an agent brief usually give a sub-researcher?
A. Gather and extract into the evidence-log format, without recommending
B. Make the final decision
C. Choose the scoped question
D. Merge the other agents' work
✅ Answer: A
📌 Concept: Agents take the wide, repetitive work; judgement stays with you.

Q15. Three agents return the same claim. Why is that not automatically a cross-check?
A. Agents never agree
B. Their sources may be the same, or copy each other
C. Three is too few
D. Cross-checks need a human
✅ Answer: B
📌 Concept: Agreement counts only when sources are independent.

Q16. What is "confident merging of unverified claims"?
A. Merging logs with ID prefixes
B. A merged report that states claims from one weak source as fact because the merge treated all agent output as checked
C. Verifying before merging
D. Asking a human to spot-check rows
✅ Answer: B
📌 Concept: The main failure mode of orchestration.

Q17. Why should the merge step be mechanical, with verify as a separate step?
A. Merging is faster that way
B. A merge that also judges can quietly promote weak rows to facts
C. Tools cannot verify
D. Verify is optional for agent output
✅ Answer: B
📌 Concept: Combining and judging are different jobs.

## Section 4: Templates as Pipelines

Q18. During a pipeline run, what may change?
A. The fixed rules in each prompt
B. Only the placeholders: question, sources, dates
C. The output format of each step
D. Anything the runner likes
✅ Answer: B
📌 Concept: Changing fixed text creates a new prompt version.

Q19. What is a reference run for?
A. To impress the reader
B. To rerun a small fixed case after a prompt change and check that shape and key findings still hold
C. To replace the evidence log
D. To check that every word matches last time
✅ Answer: B
📌 Concept: AI output is not word-for-word repeatable; check shape and key findings.

Q20. Two quarterly runs give different results. Which run-log entry helps most to explain why?
A. The runner's name
B. The prompt versions, tool capabilities and inputs used in each run
C. The length of the final report
D. The time of day
✅ Answer: B
📌 Concept: Versions and inputs separate "new evidence" from "changed prompt".

Q21. Why does a shared team pipeline need an owner (a role)?
A. To run every step personally
B. To approve prompt changes and keep the reference run up to date, so prompts do not drift
C. To sign every report
D. Owners are optional for small teams
✅ Answer: B
📌 Concept: Without an owner, prompts drift into personal variants.
