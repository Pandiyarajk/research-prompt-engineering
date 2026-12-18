# MCQ Assessment: Module 1, Foundations

## Section 1: Research Chains

Q1. What is a research chain?
A. One long prompt that asks for everything at once
B. A sequence of prompts where each step's output feeds the next
C. A list of websites saved as bookmarks
D. A chat that runs until the AI stops answering
✅ Answer: B
📌 Concept: A research chain splits research into steps, each with one job.

Q2. Which is the main weakness of asking a single prompt for research?
A. It is always too short
B. It hides assumptions and leaves no trail of sources
C. AI tools refuse single prompts
D. It cannot produce a table
✅ Answer: B
📌 Concept: A single prompt fills gaps silently and blends sources, memory and guesses.

Q3. What is a handoff format?
A. The file type you upload to the AI
B. The structured output of one step that the next step takes as input
C. A summary written at the very end
D. The font used in the final report
✅ Answer: B
📌 Concept: Agreeing the output shape is what lets steps connect reliably.

Q4. For which task is a single prompt usually enough?
A. Deciding whether to upgrade a major library version
B. Comparing three insurance plans for a family
C. Explaining what HTTP status 404 means
D. Recommending a vendor to your manager
✅ Answer: C
📌 Concept: Stable, low-stakes facts do not need a full chain.

Q5. Why does a research chain help you find errors early?
A. The AI makes fewer mistakes in short prompts
B. You read and check each step's output before it moves on
C. It automatically fact-checks every claim
D. It uses a different model for each step
✅ Answer: B
📌 Concept: Checkpoints between steps catch wrong turns before they spread.

Q6. A strong first prompt for a research task should usually...
A. Ask for the final recommendation straight away
B. Say "do not answer yet" and ask the AI for clarifying questions
C. Include every document you have
D. Ask the AI to be confident
✅ Answer: B
📌 Concept: The first step is scoping, not answering.

Q7. Which step order matches this course's research chain?
A. Gather, Scope, Synthesise, Verify
B. Scope, Decompose, Plan, Gather, Extract, Verify, Synthesise, Review
C. Plan, Scope, Review, Gather
D. Synthesise, Gather, Verify, Scope
✅ Answer: B
📌 Concept: The chain moves from framing the question to checking the final answer.

## Section 2: Tool Types by Capability

Q8. What are the four capabilities this course uses to describe an AI tool?
A. Price, brand, speed, colour scheme
B. Web search, file reading, context length, citations
C. Language, voice, image, video
D. Plugins, themes, accounts, storage
✅ Answer: B
📌 Concept: Describe tools by what they can do, not by brand.

Q9. A tool without web search asks you for "the latest version" of a product. What is the main risk?
A. It will refuse to answer
B. It may give an older version from its training data as "latest"
C. It will always say it does not know
D. It will search anyway
✅ Answer: B
📌 Concept: Without search, answers stop at the training cutoff, often without saying so.

Q10. What is a source pack?
A. A zip file of the AI's training data
B. A fixed set of excerpts given to the AI instead of live search
C. A browser extension for citations
D. A list of search engine results
✅ Answer: B
📌 Concept: A source pack gives you control over which sources the AI uses.

Q11. Which is a sign that a conversation has exceeded the tool's context length?
A. The AI answers faster
B. The AI forgets instructions you gave early in the conversation
C. The AI adds more citations
D. The AI asks for a file upload
✅ Answer: B
📌 Concept: Older content can be dropped silently when context runs out.

Q12. Which citation style lets you check each claim most easily?
A. No citations
B. A list of links at the end
C. An inline source marker next to each claim
D. A note saying "based on various sources"
✅ Answer: C
📌 Concept: Inline per-claim citations show which source supports which sentence.

Q13. A tool shows a citation for a claim. What should you still do?
A. Nothing, a citation proves the claim
B. Open the source and find the text that supports the claim
C. Ask the AI if it is sure
D. Delete the citation
✅ Answer: B
📌 Concept: A citation is a pointer, not a proof; tools can cite pages that do not support the claim.

Q14. Which chain steps can a tool without search or file reading still do well?
A. Gather and Verify
B. Scope and Decompose
C. Extract only
D. None
✅ Answer: B
📌 Concept: Framing steps need reasoning, not fresh facts.

Q15. How do you test whether a tool really read a long document?
A. Ask for a summary of the first page
B. Ask a question whose answer is only in the last section
C. Ask how many pages it has
D. Upload it twice
✅ Answer: B
📌 Concept: The far-end test reveals reading or context limits.

## Section 3: What Never Goes into a Prompt

Q16. Which item must never be pasted into a prompt, in any tool?
A. A paragraph from a public government report
B. An API key or password
C. The text of an open-source licence
D. A generic error code
✅ Answer: B
📌 Concept: Secrets never go into a prompt; a pasted secret is a leaked secret.

Q17. You accidentally pasted an access token into a chat. What should you do first?
A. Delete the chat and forget it
B. Revoke or rotate the token and tell its owner
C. Ask the AI to forget it
D. Nothing, chats are private
✅ Answer: B
📌 Concept: Treat a pasted secret as exposed and rotate it.

Q18. Why does redaction rarely reduce the quality of research answers?
A. AI tools ignore names anyway
B. Research questions are about patterns, not identities
C. Redacted text is shorter
D. Placeholders are cheaper
✅ Answer: B
📌 Concept: Removing identity keeps the structure the AI needs.

Q19. Which is the best way to handle internal hostnames in a log you want help with?
A. Paste them as they are
B. Replace each with a consistent placeholder such as [HOST_1]
C. Delete the whole log line
D. Replace each occurrence with a random name every time
✅ Answer: B
📌 Concept: Consistent placeholders keep meaning without exposing infrastructure.

Q20. What should happen to the table that maps placeholders back to real values?
A. Paste it into the next prompt so the AI understands
B. Keep it on your side only
C. Publish it with the report
D. Ask the AI to store it
✅ Answer: B
📌 Concept: Sharing the mapping undoes the redaction.

Q21. A colleague told you about a health issue in private. You want advice on a work conversation with them. What is the right approach?
A. Include the health details so the advice is accurate
B. Describe the situation without names or the private details
C. Ask the colleague's manager to write the prompt
D. Avoid using AI for any workplace topic
✅ Answer: B
📌 Concept: Describe roles and situations, not other people's private information.
