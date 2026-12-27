# NVIDIA-Certified Professional: Agentic AI (NCP-AAI): practice questions

NVIDIA describes this as an intermediate-level credential for people who architect, develop, deploy and govern advanced agentic AI solutions. It focuses on multi-agent interaction, distributed reasoning, scalability and ethical safeguards. NVIDIA lists software developers, engineers, solutions architects, machine learning engineers and data scientists among the candidates.

18 original practice questions, written against NVIDIA's published exam guide. They are not real exam questions. Facts last checked on 2026-12-22. [Official exam page](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/). [Take this set in the browser](https://skillmaple.com/practice-exams/nvidia-agentic-ai-ncp-aai).

## About the exam

|  |  | Source |
| --- | --- | --- |
| Questions | 60 to 70 | [link](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/) |
| Time allowed | 120 minutes | [link](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/) |
| Fee | US$200 (as of December 2026) | [link](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/) |
| Scoring | Pass or fail. NVIDIA's FAQ says candidates do not receive a score. | [link](https://www.nvidia.com/en-us/learn/certification/) |
| Delivery | Online, remotely proctored. A Certiverse account is needed to access the exam, and the Register for Exam button on the certification page links to Certiverse. | [link](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/) |
| Language | English | [link](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/) |
| Valid for | Two years from issuance. Recertify by retaking the exam. | [link](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/) |
| Prerequisites | 1 to 2 years of experience in AI or ML roles and hands-on work with production-level agentic AI projects. | [link](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/) |
| Retakes | 14-day wait between attempts, and no more than five attempts at one exam in 12 months. Each attempt is paid for again. | [link](https://www.nvidia.com/en-us/learn/certification/) |
| Credential | A digital badge and an optional certificate. | [link](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/) |

## Domains

| Domain | Weight |
| --- | --- |
| Agent Architecture and Design | 15% |
| Agent Development | 15% |
| Evaluation and Tuning | 13% |
| Deployment and Scaling | 13% |
| Cognition, Planning, and Memory | 10% |
| Knowledge Integration and Data Handling | 10% |
| NVIDIA Platform Implementation | 7% |
| Run, Monitor, and Maintain | 7% |
| Safety, Ethics, and Compliance | 5% |
| Human-AI Interaction and Oversight | 5% |

Source: https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/

## What we could not confirm

- Passing score: NVIDIA does not publish one. Its FAQ says exams are pass/fail and no score is given.
- Question format: NVIDIA's pages do not state the question types for this exam (for example single-answer or multiple-response). The four-option, single-answer format used here is our choice, not a published exam format.
- Deployment and Scaling weight: the certification page lists 13%, which makes the ten weights total 100%. The study guide PDF (marked SEP25) prints 5% for this domain, which would total 92%. The certification page figure is used here.
- Experience: the certification page lists 1 to 2 years in AI/ML roles under Prerequisites. The study guide lists 2 to 3 years under recommended qualifications. Only the certification page figure is stated in the facts. NVIDIA does not say whether the prerequisite is enforced at registration.
- Registration status: on 22 December 2026 the certification page shows a Register for Exam button that links to a Certiverse checkout page for NCP-AAI. The page source also contains the text '(Coming soon)', but it sits in a block hidden on every screen size and is not displayed. The Certiverse checkout itself was not tested, so whether a booking completes was not confirmed.
- NeMo Agent Toolkit status: NVIDIA's GitHub repository for the NeMo Agent Toolkit was archived on 9 December 2026 and its README says the toolkit has reached end of life. The migration guide points to NeMo Relay (observability), NeMo Fabric (agent execution) and NeMo Helix (evaluation) as alternatives. The study guide still names the toolkit as objective 7.3, under older names in places (Agent Intelligence Toolkit, AIQ Toolkit). NVIDIA has not said on the certification page whether the exam objectives will change. No question here depends on the toolkit.
- Triton name: NVIDIA's developer site now calls the product NVIDIA Dynamo-Triton, formerly NVIDIA Triton Inference Server. The study guide (objective 7.4) and the batcher documentation page still use the Triton Inference Server name.
- TensorRT-LLM: the study guide lists TensorRT-LLM with Triton (objective 7.4), but current NIM for LLM and VLM documentation refers to vLLM and SGLang backends. No question here depends on which engine a NIM uses.
- Test-centre delivery: the general FAQ lists in-room proctoring among accepted proctoring methods, but the NCP-AAI page only describes an online, remotely proctored exam.

## Questions

### 1. Agent Architecture and Design

A research agent must decide each next step from what the previous tool returned. The tool results cannot be predicted in advance, and a poor search result should change the approach. Which design fits best?

- **A.** A plan-first design that fixes every step before any tool runs
- **B.** An agent loop that reasons again after each tool result
- **C.** A routing workflow that sends the request to one fixed branch
- **D.** A prompt chain that calls every tool in the same set order

<details>
<summary>Show the answer</summary>

**B.** LangGraph's documentation says agents operate in continuous feedback loops, decide which tools to use, and suit situations where problems and solutions are unpredictable. LangChain's documentation says its general-purpose agents were based on the ReAct paper, short for Reasoning and Acting. A plan fixed upfront is tempting because it also involves reasoning, but LangGraph describes workflows as having predetermined code paths that run in a certain order, so a poor result cannot redirect them.

Sources: [Workflows and agents, LangGraph docs](https://docs.langchain.com/oss/python/langgraph/workflows-agents) (LangChain), [Philosophy, LangChain docs](https://docs.langchain.com/oss/python/langchain/philosophy) (LangChain)

</details>

### 2. Agent Architecture and Design

A procurement agent runs on one framework. A finance agent, built by another team on a different stack, runs as a separate service. The procurement agent must discover what the finance agent can do and hand whole tasks to it. Which approach fits?

- **A.** Wrap each finance database query as an MCP tool for direct calls
- **B.** Copy the finance agent's prompts into the procurement agent
- **C.** Send both agents the same shared conversation history file
- **D.** Use the A2A protocol and the finance agent's Agent Card

<details>
<summary>Show the answer</summary>

**D.** The A2A project's documentation describes A2A as an open standard for communication between AI agents from different developers and frameworks. A client fetches the remote agent's Agent Card, which describes its skills and endpoint, and can then delegate tasks. MCP is the tempting option, but the same documentation says MCP defines how an agent uses individual tools and resources, such as a database or an API. It does not cover agents partnering on whole tasks.

Sources: [What is A2A?](https://a2a-protocol.org/latest/topics/what-is-a2a/) (A2A Project), [Agent Discovery](https://a2a-protocol.org/latest/topics/agent-discovery/) (A2A Project), [A2A and MCP](https://a2a-protocol.org/latest/topics/a2a-and-mcp/) (A2A Project)

</details>

### 3. Agent Architecture and Design

A help desk assistant receives billing, technical and sales questions. Each topic has its own specialist agent, and every request belongs to exactly one topic. The team wants dispatch to add as little reasoning overhead as possible. Which orchestration fits?

- **A.** A router that classifies the request and picks one specialist
- **B.** A supervisor agent that calls the specialists as tools in a loop
- **C.** A planning agent that writes steps across all the specialists
- **D.** A sequential chain that runs each of the specialists in turn

<details>
<summary>Show the answer</summary>

**A.** LangChain's documentation describes the router as a dedicated routing step, often a single LLM call or rule-based logic, that classifies the input and dispatches it to specialised agents. It recommends a router when there are clear input categories and lightweight classification is wanted. A supervisor could reach the right specialist too, but the documentation reserves it for flexible, conversation-aware orchestration where the LLM decides what to do next as the context changes.

Sources: [Router, LangChain docs](https://docs.langchain.com/oss/python/langchain/multi-agent/router) (LangChain)

</details>

### 4. Agent Development

An agent sends tool definitions in the tools array of a chat completions request to an NVIDIA NIM for LLM and VLM endpoint. The model replies with a structured tool call. According to NVIDIA's documentation, what must happen next?

- **A.** The NIM runs the function inside its container and returns the output
- **B.** The NIM connects to the MCP server and calls the tool by itself
- **C.** The client application executes the tool and sends the result back
- **D.** The inference engine repeats the request until it produces plain text

<details>
<summary>Show the answer</summary>

**C.** NVIDIA's NIM for LLM and VLM documentation says models return structured tool calls and the client executes the requested functions. The MCP option is tempting, but the same page states that the NIM does not connect to MCP servers directly. The client application connects to them, converts the tool definitions to the OpenAI tools format and sends them in the tools array.

Sources: [Tool Calling and MCP Integration, NVIDIA NIM for LLM and VLM](https://docs.nvidia.com/nim/large-language-models/advanced-use-cases/tool-calling-and-mcp) (NVIDIA)

</details>

### 5. Agent Development

An agent's payment tool times out. The payment service may have processed the request but failed to send a response. Before adding automatic retries to this tool, what should the developer check first?

- **A.** Whether the operation is idempotent, so that a repeat is safe
- **B.** Whether the retry delay is fixed, so that timing is predictable
- **C.** Whether the retry count is unlimited, so that no call is lost
- **D.** Whether the retries run in parallel, so that one succeeds sooner

<details>
<summary>Show the answer</summary>

**A.** Microsoft's Retry pattern guidance, which NVIDIA's study guide lists as reading, says an idempotent operation is inherently safe to retry. Otherwise a retry can run the operation more than once, for example when the service processed the request but failed to respond. A fixed delay sounds tidy, but the guidance describes increasing the delay between attempts and capping the number of retries.

Sources: [Retry pattern, Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry) (Microsoft), [NVIDIA-Certified Professional: Agentic AI Exam Study Guide](https://dam-cdn.nvd.orangelogic.com/AssetLink/64tei188l3tt132l265u1ipjoexdl1p5.pdf) (NVIDIA)

</details>

### 6. Agent Development

A search tool's backend has been down for several minutes. The agent keeps retrying every call, each attempt waits for the full timeout, and blocked requests pile up. Which pattern addresses this problem?

- **A.** Retries with exponential backoff and a higher attempt limit
- **B.** A longer timeout so that slow calls have time to finish
- **C.** A second copy of the agent that sends the same calls
- **D.** A circuit breaker that fails fast while the fault persists

<details>
<summary>Show the answer</summary>

**D.** Microsoft's Circuit Breaker guidance says the pattern stops an application from repeating an operation that is likely to fail. In the open state requests fail immediately, and a half-open state lets a limited number through to test recovery. More retries are tempting, but the guidance says the Retry pattern expects the operation to succeed eventually, and requests blocked on timeouts can exhaust resources.

Sources: [Circuit Breaker pattern, Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) (Microsoft)

</details>

### 7. Evaluation and Tuning

An agent gives correct final answers on a test set, but reviewers suspect it calls unnecessary tools along the way. Which evaluation approach checks the path the agent took?

- **A.** Exact-match scoring of each final answer against a reference
- **B.** Trajectory evaluation that scores the tool calls made in each run
- **C.** A latency benchmark of the model endpoint under synthetic load
- **D.** A groundedness score of each answer against the retrieved context

<details>
<summary>Show the answer</summary>

**B.** NVIDIA's NeMo Helix documentation notes that an agent can reach the right answer the wrong way, for example by guessing or by looping on a tool. It describes adding a trajectory metric that reads the agent's tool calls, alongside an outcome metric for the final answer. Exact-match scoring is tempting because it is simple, but it only looks at the final answer, which is already correct here, so it cannot reveal wasteful tool use.

Sources: [Score by Component, NVIDIA NeMo Helix](https://docs.nvidia.com/nemo-helix/latest/documentation/evaluate-models/agent-eval/score-by-component) (NVIDIA), [Agent Evaluation, NVIDIA NeMo Helix](https://docs.nvidia.com/nemo-helix/latest/documentation/evaluate-models/agent-eval) (NVIDIA)

</details>

### 8. Evaluation and Tuning

A team changes an agent's system prompt and wants to know whether quality improved. Scores from single runs vary noticeably between attempts. Which approach gives a fair comparison of the two versions?

- **A.** Run each version once on a different sample of questions
- **B.** Compare the token counts of both versions on one long prompt
- **C.** Run both several times on one curated dataset and average
- **D.** Ask the developers to chat with both versions and pick a favourite

<details>
<summary>Show the answer</summary>

**C.** LangSmith's documentation says LLM outputs are not deterministic, and that running several repetitions reduces noise and gives a more accurate estimate of performance. It displays the average of each score across repetitions. It also describes running multiple experiments on one dataset to test different prompts. A single run per version on different questions mixes two sources of noise, so a difference in score cannot be traced to the prompt change.

Sources: [How to evaluate with repetitions, LangSmith docs](https://docs.langchain.com/langsmith/repetition) (LangChain), [Evaluation concepts, LangSmith docs](https://docs.langchain.com/langsmith/evaluation-concepts) (LangChain)

</details>

### 9. Deployment and Scaling

NVIDIA NIM for LLM and VLM replicas on Kubernetes are overloaded at peak hours and idle at night. The team wants the replica count to follow demand, using a request queue metric scraped from the NIM metrics endpoint. Which Kubernetes feature fits?

- **A.** A DaemonSet that places one replica on every cluster node
- **B.** Vertical scaling that adds memory to each running Pod
- **C.** A liveness probe that restarts Pods when they are busy
- **D.** A HorizontalPodAutoscaler driven by a custom metric

<details>
<summary>Show the answer</summary>

**D.** Kubernetes documentation says a HorizontalPodAutoscaler adds or removes Pods to match demand, using CPU, memory or any custom metric you specify. NVIDIA's NIM documentation says the Prometheus-compatible metrics endpoint covers values such as queue depth. Vertical scaling is tempting, but Kubernetes defines it as giving more resources to Pods that already run, which does not change the replica count.

Sources: [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) (Kubernetes), [Logging and Observability, NVIDIA NIM for LLM and VLM](https://docs.nvidia.com/nim/large-language-models/reference/logging-and-observability) (NVIDIA)

</details>

### 10. Deployment and Scaling

Before launch, a team wants to confirm that server capacity and autoscaling cope with a large number of concurrent users. NVIDIA's NIM benchmarking guide separates several kinds of testing. Which one answers this question?

- **A.** Load testing, which simulates many concurrent requests
- **B.** Performance benchmarking, which measures token-level metrics
- **C.** Accuracy evaluation, which scores answers against references
- **D.** Trajectory evaluation, which scores the agent's tool choices

<details>
<summary>Show the answer</summary>

**A.** NVIDIA's NIM benchmarking guide says load testing simulates a large number of concurrent requests and helps find issues with server capacity, autoscaling, network latency and resource use. Performance benchmarking is the tempting option, but the guide treats it as a distinct approach that measures the model's own throughput, latency and token-level metrics.

Sources: [Benchmarking, NVIDIA NIM for LLM and VLM](https://docs.nvidia.com/nim/large-language-models/reference/benchmarking) (NVIDIA)

</details>

### 11. Cognition, Planning, and Memory

A support agent should remember a customer's preferred language when the customer returns next week in a new conversation. Using LangGraph's memory model, which mechanism fits?

- **A.** Short-term memory, kept in the thread's checkpointed state
- **B.** A longer message history inside the current thread
- **C.** Long-term memory, saved in a store under a namespace
- **D.** A trimmed message list sent with each model call

<details>
<summary>Show the answer</summary>

**C.** LangGraph's documentation says long-term memory stores user-specific or application-level data across sessions, is shared across conversational threads, and is saved in a store under custom namespaces. Short-term memory is the tempting choice because it is also persisted by a checkpointer, but the documentation describes it as thread-scoped: it tracks one ongoing conversation, so a new thread would not see it.

Sources: [Memory overview, LangGraph docs](https://docs.langchain.com/oss/python/langgraph/memory) (LangChain)

</details>

### 12. Cognition, Planning, and Memory

A ten-step LangGraph workflow fails at step seven when a node crashes. The team wants to restart from the last successful step and not repeat the first six. Which LangGraph feature provides this?

- **A.** A store, which keeps items under namespaces across threads
- **B.** A checkpointer, which saves the graph state at every step
- **C.** A router, which classifies each input and picks one branch
- **D.** A trimmer, which shortens the message list for model calls

<details>
<summary>Show the answer</summary>

**B.** LangGraph's documentation says a checkpointer saves a snapshot of graph state at each super-step, organised into threads. It says this provides fault tolerance: if nodes fail at a given step, the graph can restart from the last successful step. A store is tempting because it also persists data, but the documentation describes it as long-term, cross-thread memory for user preferences and facts. It does not hold the state of a run.

Sources: [Checkpointers, LangGraph docs](https://docs.langchain.com/oss/python/langgraph/checkpointers) (LangChain), [Persistence, LangGraph docs](https://docs.langchain.com/oss/python/langgraph/persistence) (LangChain)

</details>

### 13. Knowledge Integration and Data Handling

Engineers search a parts knowledge base. Some queries are exact part numbers, and others describe a fault in everyday words. Vector search alone often misses the exact part numbers. Which retrieval design fits?

- **A.** Hybrid retrieval that combines keyword and vector search
- **B.** Vector search alone, using a model with larger embeddings
- **C.** Keyword search alone, with synonyms added by hand each week
- **D.** Weekly fine-tuning of the LLM on the full parts catalogue

<details>
<summary>Show the answer</summary>

**A.** NVIDIA's RAG glossary says keyword search looks for the words and semantic search looks for the meaning, and that retrieval can use both vector and keyword techniques. Exact part numbers need literal matching, while fault descriptions need meaning. Larger embeddings are tempting, but they still match on meaning. The glossary also notes that RAG adds knowledge without retraining the LLM.

Sources: [What Is Retrieval-Augmented Generation (RAG)? NVIDIA Glossary](https://www.nvidia.com/en-us/glossary/retrieval-augmented-generation/) (NVIDIA)

</details>

### 14. Knowledge Integration and Data Handling

A RAG pipeline retrieves many chunks for each query, but the most useful chunk is often ranked low and gets dropped before the prompt is built. Which addition is designed to identify the most relevant of the retrieved chunks?

- **A.** A lower temperature setting when the answer is generated
- **B.** A larger chunk size when the documents are first indexed
- **C.** A second vector database that holds a copy of the index
- **D.** A reranking model applied to the retrieved results

<details>
<summary>Show the answer</summary>

**D.** NVIDIA's RAG glossary says many RAG systems use a reranking model to identify which of the retrieved data is most relevant, and that adding one to the retrieval phase improves the accuracy of the final response. Larger chunks are tempting, but the glossary describes chunking as a way to limit context and improve retrieval accuracy at indexing time. It does not reorder results.

Sources: [What Is Retrieval-Augmented Generation (RAG)? NVIDIA Glossary](https://www.nvidia.com/en-us/glossary/retrieval-augmented-generation/) (NVIDIA)

</details>

### 15. NVIDIA Platform Implementation

A stateless embedding model on NVIDIA Dynamo-Triton (formerly Triton Inference Server) receives many small, independent requests. The team wants higher throughput and can accept a small rise in latency. Which feature fits?

- **A.** The sequence batcher, which routes a sequence to one instance
- **B.** The dynamic batcher, which combines requests on the server
- **C.** A lower log verbosity, which removes work from each request
- **D.** A longer client timeout, which keeps slow requests alive

<details>
<summary>Show the answer</summary>

**B.** NVIDIA's batcher documentation says dynamic batching lets the server combine inference requests into a batch, which typically raises throughput, and that it should be used for stateless models. Requests can be delayed briefly in the scheduler, trading latency for throughput. The sequence batcher is the tempting option, but the documentation reserves it for stateful models whose requests must reach the same model instance.

Sources: [Batchers, NVIDIA Triton Inference Server](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/batcher.html) (NVIDIA), [NVIDIA Dynamo-Triton](https://developer.nvidia.com/dynamo-triton) (NVIDIA)

</details>

### 16. Run, Monitor, and Maintain

An agent in production sometimes returns wrong answers. The logs hold only the user's question and the final reply. What should the team add to find which step of a run went wrong?

- **A.** A dashboard that shows average GPU utilisation for each node
- **B.** A weekly rerun of the offline accuracy benchmark
- **C.** Tracing that records each LLM call and tool call as spans
- **D.** An alert on the total number of requests per hour

<details>
<summary>Show the answer</summary>

**C.** NVIDIA's NeMo Relay documentation says managed LLM calls and tool calls emit lifecycle events, and that exporters translate those events into spans for OpenTelemetry-compatible tracing backends. A trace shows what happened inside one run, step by step. A weekly benchmark is tempting, but it reports aggregate quality on test data and cannot show which step failed for a real request.

Sources: [About Observability, NVIDIA NeMo Relay](https://docs.nvidia.com/nemo/relay/latest/configure-plugins/observability/about) (NVIDIA), [Ecosystem, NVIDIA NeMo Relay](https://docs.nvidia.com/nemo/relay/about-nemo-relay/ecosystem) (NVIDIA)

</details>

### 17. Safety, Ethics, and Compliance

A banking assistant must never show full account numbers in a reply, whether they come from retrieved documents, tool results or the model itself. In NVIDIA NeMo Guardrails, which rail type is the final check before the user sees a response?

- **A.** Output rails, which inspect the model's reply
- **B.** Input rails, which inspect the user's message
- **C.** Dialog rails, which steer the conversation flow
- **D.** Execution rails, which validate the tool calls

<details>
<summary>Show the answer</summary>

**A.** NeMo Guardrails documentation says output rails inspect the generated response before it returns to the user and can allow, edit or block it. It lists sensitive data removal as a common use. Input rails are tempting because they also handle sensitive data, but they run before the LLM is called, so they cannot catch data that enters later from retrieval, tools or generation.

Sources: [Architecture Overview, NVIDIA NeMo Guardrails Library](https://docs.nvidia.com/nemo/guardrails/about-nemo-guardrails-library/how-it-works) (NVIDIA), [Guardrail Types, NVIDIA NeMo Guardrails Library](https://docs.nvidia.com/nemo/guardrails/about-nemo-guardrails-library/rail-types) (NVIDIA)

</details>

### 18. Human-AI Interaction and Oversight

An agent drafts customer refunds. Policy says a person must approve each refund before it is issued, and approval can arrive hours later. Using LangGraph, which design meets the policy?

- **A.** Let the model rate its own confidence and proceed when it is high
- **B.** Pause with an interrupt before the refund and resume on approval
- **C.** Log every refund so that a reviewer can audit them at month end
- **D.** Stream the agent's reasoning to the user while the refund runs

<details>
<summary>Show the answer</summary>

**B.** LangGraph's documentation says interrupts pause graph execution and wait for external input, which enables human-in-the-loop patterns. The graph state is saved through the persistence layer and the graph waits indefinitely until it is resumed, so a delay of hours is fine. A month-end audit is tempting because it adds oversight, but it happens after the refund is issued, so nobody approved it beforehand.

Sources: [Interrupts, LangGraph docs](https://docs.langchain.com/oss/python/langgraph/interrupts) (LangChain)

</details>
