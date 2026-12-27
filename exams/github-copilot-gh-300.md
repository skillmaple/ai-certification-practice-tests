# GitHub Copilot certification (Exam GH-300: GitHub Copilot) (GH-300): practice questions

The GitHub Copilot certification is a GitHub credential that candidates register for through Microsoft Learn and sit with Pearson VUE. Microsoft Learn says it is for people who use GitHub Copilot to improve software development productivity, quality and security. It tests responsible AI use, prompt engineering, Copilot features across plans, and privacy safeguards, and expects familiarity with GitHub and at least one programming language.

18 original practice questions, written against GitHub's published exam guide. They are not real exam questions. Facts last checked on 2026-12-22. [Official exam page](https://learn.microsoft.com/en-us/credentials/certifications/github-copilot/). [Take this set in the browser](https://skillmaple.com/practice-exams/github-copilot-gh-300).

## About the exam

|  |  | Source |
| --- | --- | --- |
| Questions | 60 scored multiple-choice questions, plus about 10 to 15 unscored pretest items (the number varies by exam). Microsoft Learn adds that the exam may include interactive components. | [link](https://learn.github.com/certifications) |
| Time allowed | 100 minutes | [link](https://learn.microsoft.com/en-us/credentials/certifications/github-copilot/) |
| Fee | US$99. GitHub says regional pricing may apply and vary by country (as of December 2026) | [link](https://learn.github.com/certifications) |
| Passing score | 700 or greater on a scale of 1 to 1,000. It is a scaled score, so it may not equal 70% of the points. | [link](https://learn.microsoft.com/en-us/credentials/certifications/exam-scoring-reports) |
| Delivery | Proctored and closed-book, through Pearson VUE, at a test centre or online | [link](https://learn.github.com/certifications) |
| Languages | English, Spanish, Portuguese (Brazil), Korean, Japanese | [link](https://learn.microsoft.com/en-us/credentials/certifications/github-copilot/) |
| Valid for | One year. It can be renewed free during the six months before it expires by passing an online, unproctored, open-book assessment on Microsoft Learn. | [link](https://learn.github.com/certifications) |
| Prerequisites | None. GitHub recommends a working knowledge of GitHub and the related Microsoft Learn modules. | [link](https://learn.github.com/certifications) |
| Retakes | 24 hours after a first failed attempt, then 14 days between later attempts, with at most 5 attempts per year | [link](https://learn.github.com/certifications) |

## Domains

| Domain | Weight |
| --- | --- |
| Use GitHub Copilot responsibly | 15–20% |
| Use GitHub Copilot features | 25–30% |
| Understand GitHub Copilot data and architecture | 10–15% |
| Apply prompt engineering and context crafting | 10–15% |
| Improve developer productivity with GitHub Copilot | 10–15% |
| Configure privacy, content exclusions, and safeguards | 10–15% |

Source: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-300

## What we could not confirm

- The 'Skills at a glance' list on the GH-300 study guide shows seven lines, including both 'Use GitHub Copilot features (25-30%)' and a second line 'GitHub Copilot features (25-30%)'. The 'Assessed on this exam' list on the certification page repeats the same seven lines. Six domains are used here because the guide's detailed 'Skills measured' sections describe only six skill areas, and seven areas with those published weights would add up to at least 105%. The extra line reads as a duplicate of 'Use GitHub Copilot features', but Microsoft has not corrected or explained it.
- The exact number of unscored pretest items on GH-300 is not published. GitHub Learn says approximately 10 to 15, varying by exam.
- The question types beyond multiple choice are not published. Microsoft Learn says only that the exam may have interactive components and that it does not identify question types before the exam.
- The exam fee in Indian rupees is not published on a page that could be read without signing in. GitHub Learn gives US$99 and says regional pricing may apply. Microsoft Learn says the price depends on the country or region where the exam is proctored.
- The one-year validity comes from the GitHub Learn FAQ. Certifications earned earlier may show different expiry dates. GitHub says the expiration date in the Microsoft Learn profile is authoritative.
- Who owns Copilot output (a study guide objective, 'Describe ownership and limitations of outputs') could not be confirmed on a GitHub page that loaded today, so no question covers ownership.
- The applyTo frontmatter for path-specific instruction files was not confirmed on the pages read today, so question 7 refers only to the file location and purpose.

## Questions

### 1. Use GitHub Copilot responsibly

A developer asks Copilot Chat for a function that validates login tokens. The generated code compiles and looks tidy. The team lead asks what must happen before it is merged. Which answer matches GitHub's guidance?

- **A.** Merge it, because code that compiles has already passed Copilot's own quality filters
- **B.** Review and test it, because the user is responsible for validating what Copilot generates
- **C.** Ask Copilot Chat to confirm the code is secure and treat its reply as the sign-off
- **D.** Merge it, because Copilot Chat only returns code that is semantically correct

<details>
<summary>Show the answer</summary>

**B.** GitHub's application card for Copilot Chat says users are responsible for reviewing and validating responses. It warns that generated code can look valid without being semantically or syntactically correct, and can expose vulnerabilities if it is not reviewed carefully. Asking Copilot to vouch for its own output is tempting, but that is another generated answer, not a review or a test. GitHub's best-practice guide adds automated tests, linting and code scanning as further checks.

Sources: [Application card: GitHub Copilot Chat](https://docs.github.com/en/copilot/responsible-use/chat) (GitHub), [Best practices for using GitHub Copilot](https://docs.github.com/en/copilot/get-started/best-practices) (GitHub)

</details>

### 2. Use GitHub Copilot responsibly

A team building an AI-assisted tool decides to document how the system works, be honest about what it cannot do, and add logging and reporting so others can audit it. Which of the six responsible AI principles in Microsoft and GitHub's training does this describe most directly?

- **A.** Fairness
- **B.** Inclusiveness
- **C.** Reliability and safety
- **D.** Transparency

<details>
<summary>Show the answer</summary>

**D.** The Microsoft Learn module on responsible AI with GitHub Copilot says transparency means AI systems should be understandable. It asks creators to explain how their systems operate, be honest about capabilities and limitations, and enable auditability with logging and reporting. Reliability and safety is the tempting wrong answer, but that principle is about systems performing consistently, responding safely to unexpected conditions and resisting manipulation, not about explaining them.

Sources: [Microsoft and GitHub's six principles of responsible AI](https://learn.microsoft.com/en-us/training/modules/responsible-ai-with-github-copilot/3-six-principles-of-responsible-ai) (Microsoft Learn)

</details>

### 3. Use GitHub Copilot responsibly

A developer maintains a system written in an obscure programming language. Copilot Chat's answers for it are noticeably weaker than for the team's JavaScript code. Which documented limitation best explains this?

- **A.** Limited scope: Copilot Chat may not handle obscure languages or more complex code structures well
- **B.** Public code matching: the filter removes most suggestions written in rarely used languages
- **C.** Content exclusion: files in languages without wide support are excluded from Copilot by default
- **D.** Non-coding topics: Copilot Chat treats questions about rarely used languages as off-topic

<details>
<summary>Show the answer</summary>

**A.** GitHub's application card for Copilot Chat lists limited scope as a limitation. It says Copilot Chat may not be able to handle more complex code structures or obscure programming languages, so output for those needs closer review. The public code option is tempting because it is also a listed limitation, but it concerns suggestions that match code in the training set. Content exclusion applies only to paths an administrator has configured.

Sources: [Application card: GitHub Copilot Chat](https://docs.github.com/en/copilot/responsible-use/chat) (GitHub), [Content exclusion for GitHub Copilot](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/content-exclusion) (GitHub)

</details>

### 4. Use GitHub Copilot features

A developer starts GitHub Copilot CLI with the --allow-all-tools option, and also passes --deny-tool for one destructive shell command. During the session Copilot decides it needs to run that command. What happens?

- **A.** The command runs, because --allow-all-tools overrides every other tool option
- **B.** The command runs once, and Copilot then asks whether to allow it for the session
- **C.** The command is blocked, because --deny-tool takes precedence over the allow options
- **D.** The session ends, because allow and deny options cannot be combined in one launch

<details>
<summary>Show the answer</summary>

**C.** GitHub's documentation for Copilot CLI says --allow-all-tools lets Copilot use any tool without asking for approval, and --allow-tool does the same for one tool. It also says --deny-tool takes precedence over both of those options. That makes the combination a practical pattern: allow broadly, then deny the few commands you never want run. The first option is the tempting mistake, because the name suggests nothing can override it.

Sources: [GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli) (GitHub)

</details>

### 5. Use GitHub Copilot features

A developer has been working in one long interactive GitHub Copilot CLI session. They want to free up context space now, without waiting for it to happen automatically and without starting a new session. Which slash command does this?

- **A.** /compact, which manually compresses the conversation history
- **B.** /context, which gives a visual overview of current token usage
- **C.** /usage, which shows session statistics such as tokens per model
- **D.** /cwd, which switches the working directory within the session

<details>
<summary>Show the answer</summary>

**A.** GitHub's documentation says Copilot CLI compacts history automatically as a session nears the context limit, and that /compact does the same thing manually to free up context space. The /context command is the tempting wrong answer. It is useful just before this step, but it only shows how the context window is being used and changes nothing. /usage reports session statistics, and /cwd changes the working directory.

Sources: [Using GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/overview) (GitHub), [GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli) (GitHub)

</details>

### 6. Use GitHub Copilot features

During an agent session, a developer needs a wide search of a large codebase. They worry that the search's intermediate output will fill the main agent's context window before the real task starts. Which approach fits this need?

- **A.** Add an MCP server, so the search results are stored in an external data source
- **B.** Write a hook, so a shell command trims the context at a set point in the workflow
- **C.** Add custom instructions, so the agent keeps persistent guidance to stay concise
- **D.** Delegate the search to a subagent, which works in its own conversation context

<details>
<summary>Show the answer</summary>

**D.** GitHub's documentation describes a subagent as an agent the main agent delegates a specific piece of work to. It works in its own conversation context and reports results back, so its intermediate work does not fill the main agent's context window. An MCP server is the tempting alternative, but GitHub describes it as a way to connect Copilot to external data sources and tools, not as a way to separate context.

Sources: [Comparing Copilot customization features](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations) (GitHub)

</details>

### 7. Use GitHub Copilot features

A team wants Copilot code review to check files in one directory of their repository against a set of review rules. The rules should not apply to the rest of the repository. Where should they put the rules?

- **A.** In the repository-wide .github/copilot-instructions.md instructions file
- **B.** In a path-specific .instructions.md file under .github/instructions/
- **C.** In each reviewer's personal custom instructions on GitHub.com
- **D.** In the repository's Copilot content exclusion settings for that directory

<details>
<summary>Show the answer</summary>

**B.** GitHub's documentation says path-specific instructions live in NAME.instructions.md files under .github/instructions/ and hold rules for certain files or directories. Copilot code review uses them alongside other instruction files. The copilot-instructions.md file is the tempting wrong answer, but it holds repository-wide rules, so it would apply everywhere. Personal instructions apply only to one user, and content exclusion would stop Copilot reviewing those files at all.

Sources: [Agentic code review](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review) (GitHub), [Custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions) (GitHub)

</details>

### 8. Use GitHub Copilot features

A compliance officer asks an enterprise administrator to use the audit log to produce two things: a record of recent changes to Copilot policies, and the prompts developers typed into Copilot in their editors. What can the audit log provide?

- **A.** Both, because every Copilot prompt is stored as an audit log event
- **B.** Neither, because Copilot activity is recorded only in each developer's IDE logs
- **C.** The policy changes, but not prompts that users send to Copilot locally
- **D.** The prompts, but not policy changes, which appear only in billing reports

<details>
<summary>Show the answer</summary>

**C.** GitHub's documentation says the audit log records events related to your Copilot plan, such as changes to settings and policies and users gaining or losing a licence. Searching with the action:copilot term shows these events. The same page says the audit log does not include client session data, such as the prompts a user sends to Copilot locally. Assuming an audit log captures everything is the common mistake here.

Sources: [Reviewing audit logs for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/review-audit-logs) (GitHub)

</details>

### 9. Understand GitHub Copilot data and architecture

A security engineer asks where, in Copilot's inbound flow, attempts to hack the prompt or to manipulate the system into revealing how the model generates suggestions are blocked. Which stage does Microsoft Learn's training name?

- **A.** The proxy filter, which the prompt passes through after context is gathered
- **B.** The context gathering step, which collects code around the cursor position
- **C.** The suggestion delivery step, which starts the feedback loop with the user
- **D.** The Fill-in-the-Middle pre-processing step, which widens the code context

<details>
<summary>Show the answer</summary>

**A.** Microsoft Learn's training on the Copilot prompt process flow says that once context is gathered and the prompt is built, it passes to a proxy server. The proxy filters traffic and blocks attempts to hack the prompt or manipulate the system into revealing details about how the model generates suggestions. Context gathering is the tempting answer because it comes first, but that step only collects information such as surrounding code and open tabs.

Sources: [GitHub Copilot user prompt process flow](https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/3-github-copilot-user-prompt-process-flow) (Microsoft Learn)

</details>

### 10. Understand GitHub Copilot data and architecture

A developer notices that inline suggestions in a service file fit the project better when the related data model file is open in another editor tab. Which explanation matches how Copilot builds a prompt?

- **A.** Open tabs are added to the model's training data at the start of each session
- **B.** Open tabs are compared with the public code index before a suggestion is shown
- **C.** Copilot gathers information about adjacent open tabs as context for the prompt
- **D.** Copilot uploads every file in the repository whenever any editor tab is open

<details>
<summary>Show the answer</summary>

**C.** Microsoft Learn's training says that while it receives a prompt, Copilot collects context: the code before and after the cursor, the file name and type, and information about adjacent open tabs. This is why the training's 'Surround' principle suggests keeping related files open. The training data option is tempting, but context gathered for a prompt shapes that one suggestion. It is not the same thing as training the model.

Sources: [GitHub Copilot user prompt process flow](https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/3-github-copilot-user-prompt-process-flow) (Microsoft Learn), [Prompt engineering foundations and best practices](https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/2-prompt-engineering-foundations-best-practices) (Microsoft Learn)

</details>

### 11. Understand GitHub Copilot data and architecture

A developer gives Copilot Chat one very large request that covers several modules at once. The answer ignores some of the code they care about. Which limitation is most likely at work, and what does the training recommend?

- **A.** The toxicity filter removed part of the request, so the wording should be softened
- **B.** The public code filter blocked part of the answer, so the filter should be disabled
- **C.** The proxy rejected the request as too long, so it should be sent again from the CLI
- **D.** The context window is limited, so the problem should be split into focused queries

<details>
<summary>Show the answer</summary>

**D.** Microsoft Learn's training explains that a context window is the amount of surrounding code and text a model can process at one time, and that each model has its own. It recommends breaking complex problems into smaller, more focused queries or providing the relevant code snippets. The toxicity filter is a tempting guess, but the training describes it as screening for hate speech, inappropriate content and personal data, not for size.

Sources: [GitHub Copilot data](https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/4-github-copilot-data) (Microsoft Learn), [GitHub Copilot user prompt process flow](https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/3-github-copilot-user-prompt-process-flow) (Microsoft Learn)

</details>

### 12. Apply prompt engineering and context crafting

A developer writes a comment that describes a greeting function. Under it they add several sample inputs with the output expected for each, and then let Copilot generate the function. Which prompting approach is this?

- **A.** Zero-shot prompting
- **B.** Few-shot prompting
- **C.** One-shot prompting
- **D.** Role prompting

<details>
<summary>Show the answer</summary>

**B.** Microsoft Learn's training describes few-shot learning as presenting Copilot with several examples, which helps it handle multiple scenarios and edge cases. One-shot is the tempting wrong answer, but it means giving a single example. Zero-shot means giving no examples and relying only on the model's foundational training. Role prompting is a different technique, where you instruct Copilot to act as a specific type of expert.

Sources: [Prompt engineering foundations and best practices](https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/2-prompt-engineering-foundations-best-practices) (Microsoft Learn)

</details>

### 13. Apply prompt engineering and context crafting

A developer has spent a long Copilot Chat conversation building an authentication feature. They now begin an unrelated task, a CSV export. What does GitHub's prompt engineering guidance advise?

- **A.** Start a new conversation for the new task, so the history stays relevant
- **B.** Stay in the same conversation, so Copilot has as much history as possible
- **C.** Paste the full authentication code again, so the earlier work is not lost
- **D.** Ask Copilot to disregard its custom instructions until the export is done

<details>
<summary>Show the answer</summary>

**A.** GitHub's prompt engineering guide has a strategy called 'Keep history relevant'. It says to start a new conversation or session when you begin a new task. Microsoft Learn's training agrees: long histories become inefficient, so reset and give focused context for a new feature. Keeping everything in one thread feels safer, but history about authentication is not useful context for a CSV export.

Sources: [Prompt engineering for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering) (GitHub), [Prompt engineering foundations and best practices](https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/2-prompt-engineering-foundations-best-practices) (Microsoft Learn)

</details>

### 14. Improve developer productivity with GitHub Copilot

In Visual Studio Code, a developer selects a function that validates a price before a database update. It has no tests yet. They want unit tests that cover success, failure and boundary values. Which Copilot Chat slash command is designed for this?

- **A.** /fixTestFailure, with a note listing the boundary values to cover
- **B.** /explain, with a request to describe each validation rule in turn
- **C.** /tests, with a prompt asking for success, failure and edge cases
- **D.** /fix, with a request to propose changes to the selected function

<details>
<summary>Show the answer</summary>

**C.** GitHub's chat cheat sheet describes /tests as generating unit tests for the selected code. GitHub's cookbook example for this scenario uses /tests with a prompt asking Copilot to validate both success and failure and to include edge cases. /fixTestFailure is the tempting wrong answer because of its name, but it finds and fixes a test that is already failing. It does not write new tests.

Sources: [GitHub Copilot Chat cheat sheet](https://docs.github.com/en/copilot/reference/chat-cheat-sheet) (GitHub), [Generating unit tests](https://docs.github.com/en/copilot/tutorials/copilot-cookbook/testing-code/generate-unit-tests) (GitHub)

</details>

### 15. Improve developer productivity with GitHub Copilot

A developer inherits an unfamiliar legacy module. They want to ask questions about it in plain language, then draft a larger refactor and refine it over several rounds. Which Copilot tool does GitHub's best-practice guide point to for this kind of work?

- **A.** Inline suggestions, which complete snippets and names as the developer types
- **B.** Pull request summaries, which describe the changes made in a pull request
- **C.** Content exclusion, which limits the files that Copilot is able to draw on
- **D.** Copilot Chat, which answers questions and iterates on large sections of code

<details>
<summary>Show the answer</summary>

**D.** GitHub's best-practice guide separates the two main tools. Copilot Chat suits answering questions about code in natural language and generating large sections of code that you then iterate on. Inline suggestions are the tempting wrong answer, because they also write code, but the guide positions them for completing snippets, variable names and functions as you write them, and for repetitive code. The guide also says to understand suggested code before you implement it.

Sources: [Best practices for using GitHub Copilot](https://docs.github.com/en/copilot/get-started/best-practices) (GitHub)

</details>

### 16. Configure privacy, content exclusions, and safeguards

An organisation owner wants Copilot to ignore every .env file for people who hold a Copilot seat from the organisation. The rule must cover any repository, and also files that are not inside a Git repository. Which configuration fits?

- **A.** Add a /.env path to the content exclusion settings of each repository in turn
- **B.** Add a "*" entry with the path "**/.env" in the organisation's content exclusion settings
- **C.** Add .env to the .gitignore file of every repository the organisation owns
- **D.** Ask each developer to block .env files in their personal Copilot settings

<details>
<summary>Show the answer</summary>

**B.** GitHub's documentation says that in organisation-level content exclusion settings, a "*" key followed by a path pattern applies to files anywhere, whether or not they are in a Git repository. Its example excludes .env files with the pattern "**/.env". Repository-level settings are the tempting wrong answer, but they cover only that repository and would need repeating everywhere. A .gitignore file controls what Git tracks, not what Copilot reads.

Sources: [Excluding content from GitHub Copilot](https://docs.github.com/en/copilot/how-tos/configure-content-exclusion/exclude-content-from-copilot) (GitHub)

</details>

### 17. Configure privacy, content exclusions, and safeguards

Ten minutes ago, a repository administrator in an organisation on Copilot Business added a path to the repository's content exclusion settings. A developer who has had Visual Studio Code open all morning still gets inline suggestions in a file on that path. What is the most likely cause, and the fix?

- **A.** The change has not reached the already running IDE yet, so reload the window
- **B.** The exclusion covers Copilot Chat only, so inline suggestions will carry on
- **C.** The developer's Copilot seat must be removed and assigned again to apply it
- **D.** The repository must be cloned again before any new exclusion rule can apply

<details>
<summary>Show the answer</summary>

**A.** GitHub's documentation says a content exclusion change can take up to 30 minutes to take effect in IDEs where the settings are already loaded. To apply it sooner in Visual Studio Code, run 'Developer: Reload Window' from the Command Palette. The chat-only option is tempting but wrong. GitHub lists the loss of inline suggestions in affected files as one of the effects of content exclusion.

Sources: [Excluding content from GitHub Copilot](https://docs.github.com/en/copilot/how-tos/configure-content-exclusion/exclude-content-from-copilot) (GitHub), [Troubleshooting common issues with GitHub Copilot](https://docs.github.com/en/copilot/how-tos/troubleshoot-copilot/troubleshoot-common-issues) (GitHub), [Content exclusion for GitHub Copilot](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/content-exclusion) (GitHub)

</details>

### 18. Configure privacy, content exclusions, and safeguards

A developer gets Copilot through their company's organisation. They want to block suggestions that match public code, but they cannot change that option in their personal Copilot settings. Why?

- **A.** The option exists only on plans that individuals buy for a personal account
- **B.** The option can be changed only from inside the IDE's Copilot extension
- **C.** Organisation members inherit this setting from the organisation or enterprise
- **D.** The option is unavailable while content exclusion is configured for a repository

<details>
<summary>Show the answer</summary>

**C.** GitHub's documentation says members of an organisation cannot configure suggestions matching public code in their personal account settings. The setting is inherited from the organisation or enterprise. The developer should ask an administrator to set the policy. The first option is tempting, but the control still exists for organisation-managed users. It is set at a different level. When blocking is on, most Copilot products do not show a suggestion that matches or nearly matches public code on GitHub.

Sources: [Managing GitHub Copilot policies as an individual subscriber](https://docs.github.com/en/copilot/how-tos/manage-your-account/manage-policies) (GitHub)

</details>
