# MCQ Assessment: Module 5, Verification

## Section 1: Source Credibility

Q1. What does a credibility rating in the evidence log describe?
A. Whether the claim is true
B. How much the source should be trusted for the specific claim taken from it
C. How popular the website is
D. How recently the AI was trained
✅ Answer: B
📌 Concept: Credibility is rated per claim, not per website, and is separate from truth.

Q2. Which of these is a primary source for "version 3.4 added a retry setting"?
A. A blog post explaining the feature
B. A forum answer with many upvotes
C. The project's release notes for version 3.4
D. A news article about the project
✅ Answer: C
📌 Concept: A primary source is the origin of the claim.

Q3. In the five credibility questions, what does HOW ask?
A. How long the article is
B. How the author knows: first-hand or second-hand
C. How many people shared it
D. How the page is formatted
✅ Answer: B
📌 Concept: First-hand knowledge usually makes a source stronger for that claim.

Q4. An AI rates a URL it was not given the text of. What should the strong prompt make it do?
A. Rate it from the domain name
B. Rate it Medium by default
C. Say "NOT READ" and not rate it
D. Guess the content from the title
✅ Answer: C
📌 Concept: Ratings must be based only on text the AI actually read.

Q5. A strong source supports only a narrow version of your claim. What is the best fix?
A. Delete the source
B. Narrow the claim so it matches what the source supports
C. Rate the source Low
D. Find a blog that supports the broad claim
✅ Answer: B
📌 Concept: Match the claim to the source; a strong source for a smaller claim keeps a High rating.

## Section 2: Cross-Checking and Contradictions

Q6. Three news sites repeat the same press release. How many independent sources do you have?
A. Three
B. Four
C. One
D. None
✅ Answer: C
📌 Concept: Copies of one source are not independent cross-checks.

Q7. Why should a fact-checking prompt forbid the AI's own memory as a source?
A. Memory is always out of date
B. Memory may be where the error came from, and it cannot be traced
C. Memory is slower than search
D. Memory has no access to dates
✅ Answer: B
📌 Concept: A cross-check needs a traceable, independent source.

Q8. In contradiction triage, what should you check first?
A. Whether it is a genuine dispute
B. Whether the sources describe a different scope
C. Which source is longer
D. Which source the AI prefers
✅ Answer: B
📌 Concept: Check scope, then time, then wrong, then dispute; most conflicts are scope or time.

Q9. Source A (2023) says a default is 30 seconds; source B (2026) says there is no default. The release notes show the default changed in 2024. What kind of conflict is this?
A. SCOPE
B. TIME
C. WRONG
D. DISPUTE
✅ Answer: B
📌 Concept: One source is older and the fact changed.

Q10. For a technical claim about a library's behaviour, what is often the strongest cross-check?
A. A second tutorial blog
B. Asking the AI again
C. A small test you run yourself on the installed version
D. A higher-ranked search result
✅ Answer: C
📌 Concept: A direct test is independent first-hand evidence.

Q11. Two credible sources with the same scope and time still disagree. What should you do?
A. Pick the one you prefer and drop the other
B. Average them
C. Record both positions and their basis, and state the dispute in the synthesis
D. Ask the AI to decide
✅ Answer: C
📌 Concept: Genuine disputes are recorded, not hidden.

## Section 3: Recency and Dates

Q12. Why should a recency prompt state today's date?
A. To make the output shorter
B. So the AI can judge how old a fact is, instead of assuming it is still at its training cutoff
C. Because the AI cannot read dates in sources
D. To speed up search
✅ Answer: B
📌 Concept: Models may not know where their knowledge stops or what today is.

Q13. Which fact is in the Fast freshness class?
A. The definition of a unit test
B. The year a historic event happened
C. The current latest version of a software tool
D. A physical constant
✅ Answer: C
📌 Concept: Versions, prices and defaults change over months.

Q14. A 2026 article describes a rule that was set in 2021. Which date is the fact date?
A. 2026
B. 2021, or whenever the article says the rule applied
C. The access date
D. The AI's training cutoff
✅ Answer: B
📌 Concept: Fact date ("as of") is separate from publication date.

Q15. Which is the best way to write a software fact?
A. "The default timeout is none."
B. "As of version 2.0 and later, the default timeout is none; before 2.0 it was 30 seconds."
C. "The default timeout is probably none."
D. "Most people say the default timeout is none."
✅ Answer: B
📌 Concept: Versioned facts state the version range.

Q16. A source from early 2025 says support "ends in April 2026". Today is December 2026. What is the risk?
A. None, the date is correct
B. A past deadline is still written as a future event
C. The source is too short
D. The source is a primary source
✅ Answer: B
📌 Concept: Rewrite past deadlines in past tense; they change the answer.

## Section 4: Hallucination and Citation Checks

Q17. A source exists and contains the quote, but the claim goes further than the quote. What status is this?
A. Verified
B. Not found
C. Overreach
D. Quote mismatch
✅ Answer: C
📌 Concept: Overreach means the quote supports less than the claim.

Q18. Why is "include 5 academic citations" a weak instruction?
A. Five is too few
B. The quota pressures the model to invent citations if it cannot find enough real ones
C. Academic sources are never useful
D. Citations make the answer too long
✅ Answer: B
📌 Concept: Ask for real sources with exact quotes; fewer is fine.

Q19. What is the correct order of the four-step citation check?
A. Details, supports, quote, exists
B. Exists, quote, supports, details
C. Quote, exists, details, supports
D. Supports, exists, quote, details
✅ Answer: B
📌 Concept: Confirm the source exists before checking the quote, its support and the details.

Q20. Which detail in an AI answer from memory has the highest hallucination risk?
A. A common definition
B. A widely known historic date
C. An exact quote from a speech on a rare local topic
D. A general description of a well-known concept
✅ Answer: C
📌 Concept: Precise details on rare topics, from memory, are the highest risk.

Q21. What is the caveat list at the end of Module 5 used for?
A. To delete weak rows
B. To list rows that must not support a conclusion without a caveat, feeding confidence labels in Module 6
C. To list sources to cite first
D. To store the AI's opinions
✅ Answer: B
📌 Concept: The caveat list carries verification results into synthesis.
