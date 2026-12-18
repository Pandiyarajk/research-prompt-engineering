# Selected 30 MCQs: Multi-Step Research Prompts

Five questions from each module, for a quick end-of-course check. Full sets are in module1.md to module6.md.

## Module 1: Foundations

Q1. What is a research chain?
A. One long prompt that asks for everything at once
B. A sequence of prompts where each step's output feeds the next
C. A list of websites saved as bookmarks
D. A chat that runs until the AI stops answering
✅ Answer: B
📌 Concept: A research chain splits research into steps, each with one job.

Q2. Why does a research chain help you find errors early?
A. The AI makes fewer mistakes in short prompts
B. You read and check each step's output before it moves on
C. It automatically fact-checks every claim
D. It uses a different model for each step
✅ Answer: B
📌 Concept: Checkpoints between steps catch wrong turns before they spread.

Q3. A tool without web search asks you for "the latest version" of a product. What is the main risk?
A. It will refuse to answer
B. It may give an older version from its training data as "latest"
C. It will always say it does not know
D. It will search anyway
✅ Answer: B
📌 Concept: Without search, answers stop at the training cutoff, often without saying so.

Q4. A tool shows a citation for a claim. What should you still do?
A. Nothing, a citation proves the claim
B. Open the source and find the text that supports the claim
C. Ask the AI if it is sure
D. Delete the citation
✅ Answer: B
📌 Concept: A citation is a pointer, not a proof; tools can cite pages that do not support the claim.

Q5. You accidentally pasted an access token into a chat. What should you do first?
A. Delete the chat and forget it
B. Revoke or rotate the token and tell its owner
C. Ask the AI to forget it
D. Nothing, chats are private
✅ Answer: B
📌 Concept: Treat a pasted secret as exposed and rotate it.

## Module 2: Question Framing

Q6. What is a scoped question?
A. Any question shorter than one sentence
B. The question with audience, purpose and boundaries (time, region, depth) stated
C. A question the AI rewrote for you
D. A question with a yes or no answer
✅ Answer: B
📌 Concept: Scoping states who the answer is for, why, and where its edges are.

Q7. What is the purpose of an ASSUMPTIONS line in the scope handoff?
A. To list the AI's favourite sources
B. To make visible anything the AI filled in that you did not confirm
C. To record the final answer
D. To store passwords
✅ Answer: B
📌 Concept: Silent guesses become visible and can be corrected.

Q8. Which three tests should a decomposition pass?
A. Short, polite, numbered
B. Answerable, independent, complete as a set
C. Technical, general, creative
D. Fast, cheap, popular
✅ Answer: B
📌 Concept: No overlaps, no gaps, and each part can be answered from evidence.

Q9. You decompose a question and get 14 sub-questions. What is the best next step?
A. Research all 14 in one prompt
B. Narrow the scope or group them into branches
C. Delete half at random
D. Add more sub-questions to be safe
✅ Answer: B
📌 Concept: 3 to 7 is a good range; more usually means the scope is too wide.

Q10. Which are the three kinds of stop condition in this course?
A. Criteria met, budget used, sources exhausted
B. Tired, bored, late
C. AI refuses, tool crashes, network fails
D. First result, second result, third result
✅ Answer: A
📌 Concept: All three are valid if chosen in advance and reported honestly.

## Module 3: Research Planning

Q11. What is a research plan in this course?
A. The final answer to the scoped question
B. The ordered list of sub-questions, sources and queries, produced before gathering
C. A summary of the sources after reading them
D. A list of tools the team owns
✅ Answer: B
📌 Concept: The plan comes before gathering and gives the chain its structure.

Q12. Which "Answered when" entry is a usable stop condition?
A. "When done"
B. "When we know enough"
C. "Last release date confirmed for each candidate in a primary source"
D. "After searching thoroughly"
✅ Answer: C
📌 Concept: A stop condition is concrete and checkable.

Q13. What is the purpose of a counter query?
A. To count how many results a search returns
B. To find evidence against the expected answer
C. To repeat the core query with different punctuation
D. To find only official sources
✅ Answer: B
📌 Concept: Without counter queries the chain collects only confirming evidence.

Q14. Why does the course describe search operators by intent ("date filter", "exact phrase") instead of exact syntax?
A. Operators never work
B. Syntax differs between tools; intent stays valid when the tool changes
C. Exact syntax is a security risk
D. The AI cannot read operators
✅ Answer: B
📌 Concept: The course is tool-neutral; the AI can translate intent to the tool's syntax.

Q15. Five news articles report the same finding, all quoting one press release. How many independent sources is that?
A. Five
B. One
C. Six, counting the press release
D. Zero
✅ Answer: B
📌 Concept: Count origins, not copies.

## Module 4: Gathering

Q16. What are the steps of one round in the search loop?
A. Search, summarise, publish
B. Search, read, gap report, check stop condition, then refine or stop
C. Plan, search, synthesise
D. Read, verify, delete
✅ Answer: B
📌 Concept: Gathering is a loop with a review point each round.

Q17. During a loop the AI finds an interesting side topic. What should happen?
A. Search it right away
B. Put it on a parked list and continue with the sub-question
C. Restart the plan around it
D. Delete it
✅ Answer: B
📌 Concept: Park side topics; do not lose them and do not chase them now.

Q18. What does the rule "no quote, no row" prevent?
A. Long logs
B. Invented, blended or overstated claims entering the log
C. Using secondary sources
D. Logging dates
✅ Answer: B
📌 Concept: The quote proves the claim exists in the source.

Q19. Why split "The tool is fast and well maintained" into two rows?
A. To make the log longer
B. Each claim needs its own quote and evidence, and can be verified separately
C. Logs must have an even number of rows
D. Because tables cannot hold long text
✅ Answer: B
📌 Concept: One claim per row.

Q20. How should a long document be chunked?
A. At a fixed character count, wherever it falls
B. By structure (headings, chapters), with each chunk labelled with section and page
C. Randomly, to avoid bias
D. It should never be chunked
✅ Answer: B
📌 Concept: Structural chunks keep tables and sentences intact and traceable.

## Module 5: Verification

Q21. What does a credibility rating in the evidence log describe?
A. Whether the claim is true
B. How much the source should be trusted for the specific claim taken from it
C. How popular the website is
D. How recently the AI was trained
✅ Answer: B
📌 Concept: Credibility is rated per claim, not per website, and is separate from truth.

Q22. A strong source supports only a narrow version of your claim. What is the best fix?
A. Delete the source
B. Narrow the claim so it matches what the source supports
C. Rate the source Low
D. Find a blog that supports the broad claim
✅ Answer: B
📌 Concept: Match the claim to the source; a strong source for a smaller claim keeps a High rating.

Q23. Source A (2023) says a default is 30 seconds; source B (2026) says there is no default. The release notes show the default changed in 2024. What kind of conflict is this?
A. SCOPE
B. TIME
C. WRONG
D. DISPUTE
✅ Answer: B
📌 Concept: One source is older and the fact changed.

Q24. Which fact is in the Fast freshness class?
A. The definition of a unit test
B. The year a historic event happened
C. The current latest version of a software tool
D. A physical constant
✅ Answer: C
📌 Concept: Versions, prices and defaults change over months.

Q25. A source exists and contains the quote, but the claim goes further than the quote. What status is this?
A. Verified
B. Not found
C. Overreach
D. Quote mismatch
✅ Answer: C
📌 Concept: Overreach means the quote supports less than the claim.

## Module 6: Synthesis

Q26. What is the main difference between a summary and a synthesis?
A. A synthesis is longer
B. A summary is organised by source; a synthesis is organised by answer and combines findings into a conclusion
C. A summary uses citations; a synthesis does not
D. There is no difference
✅ Answer: B
📌 Concept: Synthesis answers the scoped question by combining findings.

Q27. For an evidence log of 30 or more rows, what does the lesson suggest?
A. Paste it all and ask for a summary
B. Delete half the rows
C. Group rows into themes first, then synthesise from the themes
D. Use only the first ten rows
✅ Answer: C
📌 Concept: A two-step chain with a theme table as the handoff format.

Q28. Two options score 19 and 18. What should the memo say?
A. The 19 option is the clear winner
B. The decision is close, and name the criterion that would decide it
C. Choose randomly
D. Do more research on everything
✅ Answer: B
📌 Concept: The close decision rule stops small gaps from being shown as clear wins.

Q29. Why is "Medium" alone a weak label?
A. Medium is not allowed
B. It gives no reason and no action to raise it
C. It is too precise
D. Readers ignore Medium
✅ Answer: B
📌 Concept: Every label needs a short reason and, for Medium and Low, what would raise it.

Q30. What are the five criteria of the course rubric?
A. Grammar, length, tone, format, speed
B. Decomposition, sources, verification, synthesis, citations
C. Accuracy, style, cost, time, tools
D. Scope, plan, search, summary, review
✅ Answer: B
📌 Concept: Each criterion is scored 0 to 4, total out of 20.
