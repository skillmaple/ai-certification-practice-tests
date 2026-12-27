# Claude Certified Architect – Foundations (CCAR-F): practice questions

Anthropic's exam guide says this certification is for solution architects who design and implement production applications with Claude. It tests foundational knowledge of Claude Code, the Claude Agent SDK, the Claude API and Model Context Protocol (MCP) through scenario-based questions about architecture, configuration and trade-offs. Anthropic currently offers the exam only to people at organisations in the Claude Partner Network.

18 original practice questions, written against Anthropic's published exam guide. They are not real exam questions. Facts last checked on 2026-12-22. [Official exam page](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification). [Take this set in the browser](https://skillmaple.com/practice-exams/claude-certified-architect-foundations).

## About the exam

|  |  | Source |
| --- | --- | --- |
| Questions | 60 scenario-based multiple-choice questions. The exam presents 4 scenarios drawn from a bank of 6. | [link](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) |
| Time allowed | 120 minutes | [link](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) |
| Fee | US$125, charged for each attempt. The exam guide says the fee shown at checkout reflects any partner-tier discount (as of December 2026) | [link](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) |
| Passing score | Scaled score of 720 on a scale of 100 to 1,000 | [link](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) |
| Delivery | Delivered by Pearson VUE, with a choice of online proctoring (OnVUE) or a Pearson test centre | [link](https://anthropic-partners.skilljar.com/page/faq-certifications) |
| Languages | English and Japanese | [link](https://anthropic-partners.skilljar.com/page/faq-certifications) |
| Valid for | 12 months from the date the credential is awarded. On-time renewal is a free, non-proctored assessment on the Anthropic Partner Academy. A lapsed credential means retaking the full exam. | [link](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) |
| Prerequisites | No earlier certification is required. Candidates must work at an organisation in the Claude Partner Network and register with a company email address on a domain in the partner record. They must be 18 or older and hold government-issued ID. | [link](https://anthropic-partners.skilljar.com/page/certification-eligibility) |
| Recommended experience | The exam guide describes the typical candidate as having 6+ months of practical experience building with the Claude API, the Agent SDK, Claude Code and MCP. | [link](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) |
| Retakes | Wait 14 days after the first failed attempt, 30 days after the second and 90 days after the third. Up to four attempts in any rolling twelve-month period. | [link](https://anthropic-partners.skilljar.com/page/faq-certifications) |

## Domains

| Domain | Weight |
| --- | --- |
| Agentic Architecture & Orchestration | 27% |
| Tool Design & MCP Integration | 18% |
| Claude Code Configuration & Workflows | 20% |
| Prompt Engineering & Structured Output | 20% |
| Context Management & Reliability | 15% |

Source: https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification

## What we could not confirm

- https://academy.claude.com/help is a JavaScript application and returned no readable text to an automated fetch, so nothing on that page was confirmed. Certification facts came from the Anthropic Partner Academy pages (anthropic-partners.skilljar.com), the exam guide PDF linked from them, and Pearson VUE's Anthropic page.
- The exam guide gives the fee as US$125 and says the checkout fee reflects any partner-tier discount. The size of the discount and local-currency prices are not published on the pages read.
- The exam guide names the Task tool as the way to spawn subagents and says allowedTools must include "Task". Claude Code's current documentation says the Task tool was renamed to Agent in version 2.1.63, with Task kept as an alias, and Agent SDK examples now list "Agent". No question in this set depends on the tool name.
- The 18 questions follow the published weights by largest remainder: 5, 3, 4, 3 and 3. Domains 3 and 4 are both 20%, so the extra question between them could sit in either. It was given to Claude Code Configuration & Workflows.
- Anthropic's announcement article (claude.com/resources/articles/four-role-based-claude-certifications) describes four certifications. The Partner Academy FAQ read on 22 December 2026 lists five (it adds Claude Certified Developer – Professional). The article gives no exam code, fee, duration or domain list.
- Questions q5, q17 and q18 rest on the exam guide's task statements alone. Anthropic's product documentation was not found to state these design recommendations in the same terms. For q13 and q16 the documentation supports the principle (permission to report missing information; summaries may not preserve early specifics) but the exact remedies (nullable schema fields, a "case facts" block) come from the exam guide.
- Exam facts and domains were re-read on 22 December 2026 from the certification page and exam guide version 1.2 (effective December 2026). The guide is a versioned PDF whose address changes, so sources cite the certification page that links to it. Version 1.2 lists the item format as scenario-based multiple-choice only.

## Questions

### 1. Agentic Architecture & Orchestration

A team writes its own agent loop on the Claude API. The loop stops as soon as a response contains any text. In testing, the agent often stops half way through a task, because Claude writes a short sentence before it asks for a tool. Which change fixes the loop?

- **A.** Stop the loop only when the response text contains a phrase such as "task complete"
- **B.** Continue while stop_reason is "tool_use" and stop when it is "end_turn"
- **C.** Keep the current check, but allow a fixed number of extra iterations before the loop gives up
- **D.** Stop the loop only when the response text is longer than a set number of characters

<details>
<summary>Show the answer</summary>

**B.** Anthropic's stop reason documentation says "tool_use" means Claude is calling a tool, so the application runs it and returns the result, while "end_turn" means Claude finished its response. The exam guide lists the tempting alternatives as anti-patterns: parsing natural language for a completion phrase, using an iteration cap as the main stopping rule, and treating assistant text as a sign that the work is done.

Sources: [Stop reasons and fallback](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 2. Agentic Architecture & Orchestration

A coordinator agent built with the Claude Agent SDK collects web search results over several turns. It then starts a separately defined synthesis subagent (not a fork of the conversation) with the prompt "Write a report from the findings above". The report comes back generic and cites nothing the coordinator found. What is the most likely cause?

- **A.** The synthesis subagent was given a smaller model than the coordinator uses
- **B.** The synthesis subagent has no web search tool, so it cannot see earlier searches
- **C.** The coordinator has to resume the subagent with the session ID of the search step
- **D.** The subagent starts with a fresh context, so the findings must be written into its prompt

<details>
<summary>Show the answer</summary>

**D.** The Agent SDK documentation says a subagent runs in its own conversation, which starts fresh unless it is a fork. It receives its own system prompt and the prompt string from the call that starts it, not the parent's conversation history. "The findings above" therefore points at nothing. The fix is to put the findings in the prompt. Giving the subagent a search tool would only make it repeat research the coordinator has already done.

Sources: [Subagents in the SDK](https://code.claude.com/docs/en/agent-sdk/subagents) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 3. Agentic Architecture & Orchestration

A support agent uses tools from three MCP servers. One returns dates as Unix timestamps, one as ISO 8601 strings and one as plain text such as "3 March 2026". The agent sometimes compares them wrongly. The team cannot change the servers. Which approach gives the most dependable fix?

- **A.** Add a PostToolUse hook that rewrites each tool result into one format before Claude reads it
- **B.** Add a paragraph to the system prompt that explains how to read each of the three formats
- **C.** Add a PreToolUse hook that changes the tool input so that every server returns one format
- **D.** Add a few examples to the system prompt that show correct comparisons across the formats

<details>
<summary>Show the answer</summary>

**A.** The Agent SDK hooks documentation says a PostToolUse hook fires after a tool returns and can replace the tool's output before Claude sees it. That makes the clean-up run in code every time. A PreToolUse hook acts on the request before the tool runs, so it cannot reshape a result the server controls. The prompt-based options leave the conversion to the model, which the exam guide describes as probabilistic compliance.

Sources: [Intercept and control agent behavior with hooks](https://code.claude.com/docs/en/agent-sdk/hooks) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 4. Agentic Architecture & Orchestration

An agent has spent a long session analysing a legacy codebase. The team now wants to compare two refactoring strategies. Each must start from the same analysis, and the two lines of work must not mix. Which session approach fits?

- **A.** Resume the analysis session and ask the agent to try one strategy and then the other
- **B.** Start two new sessions with empty history and describe one strategy in each
- **C.** Fork the analysis session once for each strategy and work in the two forks
- **D.** Continue the most recent session in the directory and describe both strategies

<details>
<summary>Show the answer</summary>

**C.** The Agent SDK sessions documentation says a fork creates a new session that starts with a copy of the original's history, gets its own session ID and leaves the original unchanged. Two forks give two independent branches from one baseline. Resuming the single session puts both strategies in one history, so they do mix. The same page warns that a fork branches the conversation, not the files on disk.

Sources: [Work with sessions](https://code.claude.com/docs/en/agent-sdk/sessions) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 5. Agentic Architecture & Orchestration

A developer asks an agent to "add good test coverage" to a large legacy codebase that nobody on the team knows well. Which way of breaking the work down fits this task best?

- **A.** Map the code first, pick high-impact areas, then follow a prioritised plan that adapts
- **B.** Run a fixed pipeline that writes tests for every file in alphabetical order, one file at a time
- **C.** Send one request that asks for a full test suite for the whole codebase in a single response
- **D.** Start one subagent per folder at once, each with the same instruction to write tests for its folder

<details>
<summary>Show the answer</summary>

**A.** The exam guide separates fixed sequential pipelines (prompt chaining), which suit predictable multi-step work, from adaptive decomposition for open-ended tasks. For this exact kind of task it describes mapping the structure, finding high-impact areas and then making a prioritised plan that adapts as dependencies are discovered. A fixed file-by-file pipeline looks orderly, but it cannot react to what the agent learns and spends effort on low-value files.

Sources: [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 6. Tool Design & MCP Integration

An extraction service gives Claude three tools, one for invoices, one for receipts and one for purchase orders. The document type is not known in advance. In some requests Claude answers in plain text and calls no tool, which breaks the parser. Which tool_choice setting fits?

- **A.** "auto", so that Claude decides whether a tool call is needed for each document
- **B.** A forced choice that names the invoice tool, so that a tool is called on every request
- **C.** "none", with the three schemas pasted into the system prompt as output formats
- **D.** "any", so that Claude must call one of the three tools and picks which one

<details>
<summary>Show the answer</summary>

**D.** Anthropic's tool documentation lists the options: with "auto" Claude decides whether to call a tool, with "any" Claude must call one of the tools and picks which, with a named tool Claude must call that tool, and with "none" it cannot call tools. "any" removes the plain-text replies and still lets Claude match the tool to the document. Naming the invoice tool would force receipts and purchase orders into the wrong schema.

Sources: [Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 7. Tool Design & MCP Integration

A team wants every developer who clones the repository to get the same GitHub MCP server in Claude Code. Each developer has a personal access token, and no token may be committed. Which setup meets both needs?

- **A.** Ask each developer to add the server at user scope, which stores it in their own ~/.claude.json
- **B.** Describe the server and its start command in the project's CLAUDE.md so that Claude can launch it
- **C.** Commit a .mcp.json at the project root that reads the token through a ${GITHUB_TOKEN} reference
- **D.** Commit a .mcp.json at the project root that holds one shared token for the whole team

<details>
<summary>Show the answer</summary>

**C.** Claude Code's MCP documentation says project-scoped servers live in a .mcp.json file at the project root, which is checked into version control so the team gets the same servers. It also says .mcp.json supports ${VAR} expansion so that teams can share configuration while keeping sensitive values such as API keys out of the file. User scope keeps a server private to one account, so it does not share anything.

Sources: [Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 8. Tool Design & MCP Integration

A custom MCP tool named lookup_order catches a backend timeout and returns an empty list as a normal result. The agent then tells customers they have no orders. Which change to the tool is the best fix?

- **A.** Return the empty list more quickly, so that the agent has time to call the tool a second time
- **B.** Return an error result (isError) that reports the timeout and says a retry may work
- **C.** Return a longer plain result that repeats the empty list and adds the text "please double check"
- **D.** Return the last cached order list for any customer, so that the result is never empty

<details>
<summary>Show the answer</summary>

**B.** The Agent SDK custom tools documentation says a tool can return isError: true to signal a failed call, with a message that tells Claude what failed and what to try. The exam guide adds that an access failure must be distinguished from a valid empty result, and that error details such as whether a retry can help let the agent recover. A timeout reported as an empty success gives the agent a false fact.

Sources: [Give Claude custom tools](https://code.claude.com/docs/en/agent-sdk/custom-tools) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 9. Claude Code Configuration & Workflows

A tech lead's Claude Code sessions follow the team's naming conventions. A new joiner clones the same repository and Claude Code ignores those conventions. The lead wrote them in ~/.claude/CLAUDE.md. What should the team do?

- **A.** Move the conventions into the project's CLAUDE.md and commit it to the repository
- **B.** Ask the new joiner to run /compact so that the conventions are loaded again
- **C.** Move the conventions into a CLAUDE.local.md file at the root of the project
- **D.** Ask the new joiner to start Claude Code from the lead's home directory path

<details>
<summary>Show the answer</summary>

**A.** Claude Code's memory documentation says ~/.claude/CLAUDE.md holds user instructions that are shared with "only you", across all your projects. Project instructions in ./CLAUDE.md or ./.claude/CLAUDE.md are shared with team members through source control. The conventions never left the lead's machine. CLAUDE.local.md is the tempting wrong answer: it sits in the project, but the documentation describes it as personal and says to add it to .gitignore.

Sources: [How Claude remembers your project](https://code.claude.com/docs/en/memory) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 10. Claude Code Configuration & Workflows

A project skill, /audit-deps, prints several hundred lines of dependency analysis. After each run the main Claude Code conversation is full of that output. Which SKILL.md frontmatter setting addresses this?

- **A.** allowed-tools, with a list of the tools the audit needs
- **B.** argument-hint, with a hint such as [package-name]
- **C.** context: fork, so that the skill runs in a subagent
- **D.** disable-model-invocation: true, so that only people start it

<details>
<summary>Show the answer</summary>

**C.** Claude Code's skills documentation says to add context: fork when a skill should run in isolation: Claude Code starts a subagent, gives it the skill content as its prompt, and the result comes back to the conversation when it completes. The other fields do different jobs. allowed-tools pre-approves tools while the skill runs, argument-hint shows expected arguments during autocomplete, and disable-model-invocation stops Claude from starting the skill itself.

Sources: [Extend Claude with skills](https://code.claude.com/docs/en/skills) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 11. Claude Code Configuration & Workflows

A CI job runs Claude Code to review each pull request. A script must then read the findings and post each one as an inline comment on the right file and line. Which invocation gives the script output it can rely on?

- **A.** Run claude -p and ask in the prompt for JSON only, then parse the text that comes back
- **B.** Run claude interactively in the job and send its terminal output through a pipe to the script
- **C.** Run claude -p with --output-format text and pull out the findings with regular expressions
- **D.** Run claude -p with --output-format json and --json-schema, then read structured_output

<details>
<summary>Show the answer</summary>

**D.** Claude Code's documentation for programmatic use says that -p runs it non-interactively, and that --output-format json with --json-schema returns output conforming to the schema in the structured_output field. It also advises checking that the field is present before using it. Asking for "JSON only" in the prompt is the tempting shortcut, but nothing then checks the reply against a schema, so one odd response can break the script.

Sources: [Run Claude Code programmatically](https://code.claude.com/docs/en/headless) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 12. Claude Code Configuration & Workflows

A project's CLAUDE.md has grown long. Much of it is a detailed release procedure with many steps that the team runs about once a month. The team wants Claude Code to keep following the everyday standards and to spend less context in ordinary sessions. Which change fits?

- **A.** Keep the procedure in CLAUDE.md, but place it under a clear heading at the end of the file
- **B.** Move the release procedure into a skill, and leave the everyday standards in CLAUDE.md
- **C.** Move the procedure to a separate file and pull it into CLAUDE.md with an @ import
- **D.** Move the whole CLAUDE.md into each developer's ~/.claude/CLAUDE.md to shorten the project file

<details>
<summary>Show the answer</summary>

**B.** Claude Code's documentation says CLAUDE.md should hold facts Claude needs in every session, and that a multi-step procedure belongs in a skill. A skill's body loads only when it is used. The import option is tempting because it tidies the file, but the memory documentation says imports do not reduce context cost, because imported files load together with the CLAUDE.md that references them.

Sources: [How Claude remembers your project](https://code.claude.com/docs/en/memory) (Anthropic), [Extend Claude with skills](https://code.claude.com/docs/en/skills) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 13. Prompt Engineering & Structured Output

An invoice extraction tool has a JSON schema in which warranty_expiry is a required date. Many invoices do not mention a warranty. For those invoices the output contains dates that appear nowhere in the document. Which schema change addresses the cause?

- **A.** Keep the field required and add a second required field that holds the same date as text
- **B.** Keep the field required and give it a default date far in the future for missing cases
- **C.** Make the field optional or nullable, so that null is a valid answer when no date exists
- **D.** Keep the field required and raise max_tokens so that the model can search for longer

<details>
<summary>Show the answer</summary>

**C.** The exam guide says to design schema fields as optional (nullable) when source documents may not contain the information, which stops the model fabricating values to satisfy a required field. Anthropic's guidance on reducing hallucinations makes the same point for prompts: give Claude permission to say that information is missing. A far-future default still writes a date that is not in the invoice, so downstream systems receive invented data in a tidier form.

Sources: [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic), [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) (Anthropic)

</details>

### 14. Prompt Engineering & Structured Output

A code review prompt lists the required output format in detail: location, issue, severity and suggested fix. The findings still come back in different shapes from one run to the next. Which change is most likely to make the format consistent?

- **A.** Add a few varied examples of correctly formatted findings, wrapped in example tags
- **B.** Repeat the format instructions at the start and at the end of the prompt in capital letters
- **C.** Add a sentence that tells Claude to be consistent and to follow the format carefully
- **D.** Split the request in two, with one call for the issues and another for the fixes

<details>
<summary>Show the answer</summary>

**A.** Anthropic's prompting guidance calls examples one of the most reliable ways to steer output format, tone and structure, and advises making them varied and wrapping them in example tags. The exam guide describes few-shot examples as the most effective technique when detailed instructions alone give inconsistent results. Repeating or stressing the same instructions adds nothing new for the model to copy.

Sources: [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 15. Prompt Engineering & Structured Output

A nightly job sends several thousand documents through the Message Batches API. Some requests fail, and the results do not come back in the order the requests were sent. How should the job find the failed documents and process only those again?

- **A.** Match each result to its request by position in the list, then resend the failed positions
- **B.** Resend the whole batch each night until every request in it succeeds in the same run
- **C.** Compare the text of each result with the source documents to work out which are missing
- **D.** Give each request a unique custom_id, match results on it, and resend only the failed ones

<details>
<summary>Show the answer</summary>

**D.** Anthropic's batch documentation says results can be returned in any order and might not match the order of the requests, so results should always be matched using the custom_id field. The exam guide describes handling batch failures by resubmitting only the failed documents, identified by custom_id. Matching by position is the tempting shortcut, and it attaches results to the wrong documents when the order differs.

Sources: [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) (Anthropic), [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 16. Context Management & Reliability

A support agent handles long conversations. Older turns are summarised to save context. After a summary, the agent quotes the wrong refund amount and forgets the delivery date the customer was promised. Which design change addresses this?

- **A.** Summarise the conversation more often, so that each summary covers fewer turns
- **B.** Keep amounts, dates and order numbers in a "case facts" block sent with every prompt
- **C.** Ask the customer to repeat the key details each time the history is summarised
- **D.** Write shorter summaries, so that more of the context window stays free for new turns

<details>
<summary>Show the answer</summary>

**B.** The exam guide names this risk: progressive summarisation condenses numerical values, dates and customer-stated expectations into vague summaries. Its remedy is to extract transactional facts (amounts, dates, order numbers, statuses) into a persistent "case facts" block included in each prompt, outside the summarised history. The Agent SDK documentation warns in the same way that compaction replaces older messages with a summary, so early specifics may not be preserved. Summarising more often or more briefly repeats the lossy step.

Sources: [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic), [How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop) (Anthropic)

</details>

### 17. Context Management & Reliability

A customer gives only a name. The get_customer tool returns three accounts with that name. What should the agent do next?

- **A.** Choose the account with the most recent order, because it is the most likely match
- **B.** Choose the first account in the list and ask the customer to confirm after the change
- **C.** Ask the customer for another identifier, such as an email address or an order number
- **D.** Hand the conversation to a human agent, because the tool result is ambiguous

<details>
<summary>Show the answer</summary>

**C.** The exam guide says multiple customer matches call for clarification by requesting additional identifiers, not heuristic selection. Picking the most recent or the first account is a guess, and a wrong guess exposes or changes another person's account. Escalation is tempting, but the guide reserves it for an explicit request for a human, policy gaps or exceptions, and cases where the agent cannot make progress. One question resolves this case.

Sources: [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>

### 18. Context Management & Reliability

A document extraction system reports 97% accuracy overall. The team plans to stop human review of extractions that the model marks as high confidence. What should the team do first?

- **A.** Check accuracy by document type and field, and keep random samples of high-confidence output
- **B.** Stop the review now, because an overall figure of 97% already shows that the system is safe to automate
- **C.** Ask the model to state its own overall accuracy and stop the review if that figure agrees with the 97%
- **D.** Keep reviewing only the first hundred documents of each month and automate the rest of the month

<details>
<summary>Show the answer</summary>

**A.** The exam guide warns that an aggregate figure such as 97% can hide poor performance on particular document types or fields. It calls for validating accuracy by document type and field before automating high-confidence extractions, and for stratified random sampling of those extractions to measure error rates and catch new error patterns. Reviewing the first hundred documents each month is a sample, but not a random or stratified one.

Sources: [Claude Certified Architect – Foundations exam guide (linked from the certification page)](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) (Anthropic)

</details>
