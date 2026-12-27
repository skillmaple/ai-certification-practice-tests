# Google Cloud Certified Generative AI Leader: practice questions

Google Cloud says this certification is for anyone in any job role, with or without hands-on technical experience. The exam tests business-level knowledge of generative AI, Google Cloud's gen AI offerings, techniques to improve model output and business strategies for a successful gen AI solution. The exam guide says the focus is strategic leadership and influence, not technical implementation.

18 original practice questions, written against Google Cloud's published exam guide. They are not real exam questions. Facts last checked on 2026-12-22. [Official exam page](https://cloud.google.com/learn/certification/generative-ai-leader). [Take this set in the browser](https://skillmaple.com/practice-exams/google-cloud-generative-ai-leader).

## About the exam

|  |  | Source |
| --- | --- | --- |
| Questions | 50 to 60 multiple choice questions | [link](https://cloud.google.com/learn/certification/generative-ai-leader) |
| Time allowed | 90 minutes | [link](https://cloud.google.com/learn/certification/generative-ai-leader) |
| Fee | US$99, plus tax where applicable (as of December 2026) | [link](https://cloud.google.com/learn/certification/generative-ai-leader) |
| Delivery | Online-proctored or onsite-proctored at a test centre | [link](https://cloud.google.com/learn/certification/generative-ai-leader) |
| Languages | English, Japanese and Spanish | [link](https://cloud.google.com/learn/certification/generative-ai-leader) |
| Valid for | 3 years | [link](https://cloud.google.com/learn/certification/generative-ai-leader) |
| Prerequisites | None | [link](https://cloud.google.com/learn/certification/generative-ai-leader) |
| Renewal | Candidates may renew within the renewal eligibility period described in Google Cloud's renewal FAQs | [link](https://cloud.google.com/learn/certification/generative-ai-leader) |

## Domains

| Domain | Weight |
| --- | --- |
| Fundamentals of gen AI | ~30% |
| Google Cloud’s gen AI offerings | ~35% |
| Techniques to improve gen AI model output | ~20% |
| Business strategies for a successful gen AI solution | ~15% |

Source: https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf

## What we could not confirm

- Passing score: Google Cloud's certification page and exam guide do not publish a passing score for this exam.
- Exam code: the certification page and exam guide give no exam code.
- Renewal details: the renewal FAQ lists 'All other Google Cloud foundational & associate certifications' as standard exam only, with a window opening 180 days before the inactive date and adding 3 years. It does not name Generative AI Leader, and the certification page mentions both a standard exam and a renewal exam, so the exact renewal route for this certification is not confirmed.
- Product names differ between Google pages. The exam guide uses 'Gemini Enterprise Agent Platform', 'Agent Platform', 'Agent Search', 'Model Garden', 'Agent Studio', 'Customer Engagement Suite', 'Conversational Agents' and 'Conversational Insights'. Google Cloud's documentation on 22 December 2026 uses 'Gemini platform', 'model garden' (lower case), 'agent search', 'the studio', 'Gemini for customer experience', 'CX Agent Studio' and 'Customer Experience Insights (CX Insights)'. The questions use names that appear on both where possible, and question 7 describes the insights tool and the virtual agent generically so that it does not depend on either name.
- Conversational Insights and CX Insights: the CX Insights release notes entry for 12 January 2026 says the product has a new name, Customer Experience Insights or CX Insights, but does not state the old name in words, and the exam guide still says 'Conversational Insights'. Conversational Agents: the CX Agent Studio documentation calls CX Agent Studio the evolution of Dialogflow CX and refers to 'legacy conversational agents', while the exam guide still lists 'Conversational Agents'. Neither name is used in an option.
- Gems: the exam guide lists Gems under the Gemini app. Google's Gemini Apps Help says Gems move to 'skills' on personal Google accounts from November 2026, so no Gems question is included.
- Imagen: the exam guide lists Imagen as a foundation model. The only Google Cloud page read that describes Imagen sits in the older Vertex AI documentation and lists the Imagen endpoints as discontinued, with Gemini image models as replacements. The current Gemini platform image generation page does not mention Imagen, and the Google DeepMind Imagen address now shows a different image model family. Imagen is used only as a wrong option, in questions 4 and 5.
- The official Generative AI Leader study guide PDF is image-based and could not be read as text, so nothing in this set relies on it.
- The exam guide's objective on the core layers of gen AI (infrastructure, models, platforms, agents, applications) and 'Agent Studio versus Google AI Studio' objectives have no question, because no readable Google page was found that defines them in the exam guide's terms.
- Video generation: the Gemini platform video page lists the same features for both 'Gemini Omni' and Veo. Question 5 offers Veo and no Gemini option, so the answer holds, but a learner should know Veo is no longer the only Google video model in the documentation.
- Google's official sample questions (a Google Form linked from the certification page) could not be read by the checking tool, so the set was not compared against them line by line.

## Questions

### 1. Fundamentals of gen AI

A retailer holds several years of purchase records. None of the records carry a category or outcome label. The team wants a model to find natural groups of similar customers. Which machine learning approach fits?

- **A.** Supervised learning, because the model must predict a known output value
- **B.** Unsupervised learning, because the model must find patterns in unlabelled data
- **C.** Reinforcement learning, because the model must be rewarded for each sale
- **D.** Prompt tuning, because the model must follow a fixed written instruction

<details>
<summary>Show the answer</summary>

**B.** Google Cloud describes unsupervised learning as taking unlabelled input data and letting the algorithm find naturally occurring patterns. It lists customer segmentation as a typical clustering task. Supervised learning is tempting because the data is historical, but it needs labelled datasets that give the correct output for each example, and these records have none.

Sources: [Supervised vs. unsupervised learning](https://cloud.google.com/discover/supervised-vs-unsupervised-learning) (Google Cloud)

</details>

### 2. Fundamentals of gen AI

An insurer is listing its data before a gen AI project. Which of these sources is unstructured data?

- **A.** A relational table of policy numbers, start dates and premiums
- **B.** A set of financial records queried with SQL each month
- **C.** An inventory table with a strict, predefined schema
- **D.** A store of recorded claim calls and customer emails

<details>
<summary>Show the answer</summary>

**D.** Google Cloud defines unstructured data as information with no predefined format or model, which does not fit neatly into rows and columns. Its examples include emails and audio recordings. The other three options are structured data: they follow a strict schema, sit in relational tables and can be queried with SQL. Financial records and inventory are Google Cloud's own examples of structured data.

Sources: [What is Unstructured Data?](https://cloud.google.com/discover/unstructured-data) (Google Cloud)

</details>

### 3. Fundamentals of gen AI

A manager asks why one model can summarise reports, translate emails and draft code, when older AI projects needed a separate model for each task. Which explanation is accurate?

- **A.** It is a foundation model, pre-trained on a large amount of data to do a wide range of tasks
- **B.** It is a task-specific model, trained on a small labelled dataset for each of the three tasks
- **C.** It is a rules engine, in which developers wrote explicit instructions for every type of request
- **D.** It is a clustering model, which groups each request with similar requests it has stored before

<details>
<summary>Show the answer</summary>

**A.** Google Cloud defines foundation models as AI models that are pre-trained on a large amount of data to do a range of tasks. It adds that their scale lets them complete tasks they were not explicitly trained to do, and that large language models are a major type of foundation model. The task-specific option describes the older approach the manager is comparing against, where each task needed its own trained model.

Sources: [What are foundation models?](https://cloud.google.com/discover/what-are-foundation-models) (Google Cloud)

</details>

### 4. Fundamentals of gen AI

A hospital research team wants a Google model whose weights it can download, run on hardware it controls and tune for its own tasks. Which of Google's model families fits this need?

- **A.** Veo, because it is built to generate and edit video
- **B.** Imagen, because it is built to generate images from text
- **C.** Gemma, because it is a family of open models with published weights
- **D.** Gemini, because it is offered as a managed model service

<details>
<summary>Show the answer</summary>

**C.** Google describes Gemma as a family of open models with published weights, which you can download and run on your own hardware, from a laptop or phone to a cluster you control. Google Cloud's documentation adds that Gemma models can be tuned for specific tasks. Gemini is the tempting choice, but the requirement here is to hold the weights and run them on hardware the team controls.

Sources: [The Gemma model family](https://gemma.ai/models/) (Google), [Use Gemma open models](https://docs.cloud.google.com/gemini/platform/models/open-models/use-gemma) (Google Cloud)

</details>

### 5. Fundamentals of gen AI

A marketing team wants to turn a written brief and a still product photo into a short video clip. Which Google model is designed for this job?

- **A.** Veo, which generates video from text and from a first-frame image
- **B.** Imagen, which generates and edits still images from a text prompt
- **C.** Gemma, which is an open model family that produces text output
- **D.** Speech-to-Text, which returns a text transcription of an audio file

<details>
<summary>Show the answer</summary>

**A.** Google Cloud's documentation lists text to video and first-frame image to video among Veo's features, which matches the brief. Imagen is the tempting wrong answer because the team starts with a photo, but Google Cloud describes Imagen as generating, editing and upscaling images, not video. Its documentation describes Gemma as generating text outputs, and Cloud Speech-to-Text turns speech into text.

Sources: [Generate videos with the Gemini platform](https://docs.cloud.google.com/gemini/platform/models/video) (Google Cloud), [Generate and edit images on Vertex AI](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/image/overview) (Google Cloud), [Use Gemma open models](https://docs.cloud.google.com/gemini/platform/models/open-models/use-gemma) (Google Cloud), [Cloud Speech-to-Text documentation](https://docs.cloud.google.com/speech-to-text/docs) (Google Cloud)

</details>

### 6. Google Cloud’s gen AI offerings

A development team wants one place on Google Cloud to discover, test, customise and deploy models from Google and its partners, as well as open models. Which offering is built for this?

- **A.** Agent Search, which adds search and recommendations to company content
- **B.** Document AI, which extracts text and fields from business documents
- **C.** Agent Assist, which gives suggestions to human contact centre agents
- **D.** Model Garden, which is a library of foundation and task-specific models

<details>
<summary>Show the answer</summary>

**D.** Google Cloud's documentation describes Model Garden as an AI and ML model library that helps you discover, test, customise and deploy models from Google and Google partners. It covers foundation models, fine-tunable models and task-specific solutions. Agent Search is tempting because it also uses Google's foundation models, but it is for building search and recommendation applications, not for choosing and deploying models.

Sources: [Model garden overview](https://docs.cloud.google.com/gemini/platform/models/model-garden) (Google Cloud), [Overview of Agent Search](https://docs.cloud.google.com/generative-ai-app-builder/docs) (Google Cloud)

</details>

### 7. Google Cloud’s gen AI offerings

A contact centre wants its human agents to see suggested replies while they are in a live conversation with a customer. The suggestions should draw on the company's own uploaded content. Which offering fits?

- **A.** An insights tool, to analyse patterns in stored contact centre conversations
- **B.** Agent Assist, to provide suggestions to human agents during the conversation
- **C.** A virtual agent, to reply to the customer directly in place of a human agent
- **D.** Speech-to-Text, to return a written transcription of each customer call

<details>
<summary>Show the answer</summary>

**B.** Google Cloud's documentation says Agent Assist uses machine learning to provide suggestions to human agents while they are in a conversation with a customer, based on your own uploaded data. The insights tool is the tempting wrong answer. Google Cloud's CX Insights documentation describes detecting and visualising patterns in contact centre data, such as sentiment and call topics, which is analysis of conversations and not live help for the agent.

Sources: [Agent Assist documentation](https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist) (Google Cloud), [Customer Experience Insights (CX Insights)](https://docs.cloud.google.com/gemini-enterprise-cx/insights) (Google Cloud)

</details>

### 8. Google Cloud’s gen AI offerings

A legal team is reviewing the use of managed models on Google Cloud's AI platform. It asks whether the company's data will be used to train Google's models. What does Google Cloud's documentation say?

- **A.** Customer data is used to train shared models unless the customer opts out in the console
- **B.** Customer prompts are never logged by Google for any purpose, including abuse monitoring
- **C.** Google won't use customer data to train or fine-tune models without permission or instruction
- **D.** Google may use customer data for training once the customer's project has been deleted

<details>
<summary>Show the answer</summary>

**C.** Google Cloud's documentation states that Google won't use your data to train or fine-tune any AI or ML models without your prior permission or instruction, and that this applies to all managed models on the platform. The 'never logged' option is tempting but goes too far. The same page says Google may log prompts to detect abuse, and that customers must take specific actions to achieve zero data retention.

Sources: [Gemini platform and zero data retention](https://docs.cloud.google.com/gemini/platform/resources/zero-data-retention) (Google Cloud)

</details>

### 9. Google Cloud’s gen AI offerings

A company wants employees to search its own documents and website and get AI-generated answers. Its developers have limited machine learning skills and want a prebuilt option. Which Google Cloud offering fits best?

- **A.** Agent Search (formerly Vertex AI Search), which gives generative answers from your data
- **B.** Grounding with Google Search, which connects a model to results from the public web
- **C.** TPUs, which give the team accelerators to train its own search model from scratch
- **D.** Document AI, which converts scanned forms and invoices into structured fields

<details>
<summary>Show the answer</summary>

**A.** Google Cloud's documentation says Agent Search lets developers, even those with limited machine learning skills, build search with generative AI-powered answers and summarisation. The grounding overview describes it as using retrieval-augmented generation over your website data or document sets. Grounding with Google Search is tempting, but it draws on publicly available web data, not the company's own documents.

Sources: [Overview of Agent Search](https://docs.cloud.google.com/generative-ai-app-builder/docs) (Google Cloud), [Grounding overview](https://docs.cloud.google.com/gemini/platform/models/tools/grounding) (Google Cloud), [Grounding with Google Search](https://docs.cloud.google.com/gemini/platform/models/tools/grounding/grounding-with-google-search) (Google Cloud)

</details>

### 10. Google Cloud’s gen AI offerings

A finance team receives thousands of scanned invoices and receipts. It wants to pull out fields such as supplier name and total amount for expense checks. Which pre-built Google Cloud AI service is designed for this?

- **A.** Cloud Speech-to-Text, which is built to turn audio into a text transcription
- **B.** Document AI, which is built to extract text and specific fields from documents
- **C.** Agent Assist, which is built to suggest responses to human support agents
- **D.** Model Garden, which is built to help teams discover and deploy AI models

<details>
<summary>Show the answer</summary>

**B.** Google Cloud's Document AI overview lists parsing receipts and invoices for expense report validation as a typical workflow. It describes getting the raw text from documents and then extracting the specific fields or entities needed. Model Garden is tempting because it holds many models, but it is a library for finding and deploying models, not a ready-made document processing service.

Sources: [Document AI overview](https://docs.cloud.google.com/document-ai/docs/overview) (Google Cloud), [Model garden overview](https://docs.cloud.google.com/gemini/platform/models/model-garden) (Google Cloud), [Cloud Speech-to-Text documentation](https://docs.cloud.google.com/speech-to-text/docs) (Google Cloud)

</details>

### 11. Google Cloud’s gen AI offerings

An agent built on a Gemini model must look up live order status in a company's order system. The team plans to use function calling. Which statement describes how function calling works?

- **A.** The model is retrained each night on the order database so that it already knows every status
- **B.** The model connects to the order system by itself and runs the lookup with no application code
- **C.** The model receives a higher temperature setting so that it can estimate the most likely status
- **D.** The model outputs structured data naming the tool and parameters, and the application runs it

<details>
<summary>Show the answer</summary>

**D.** Google Cloud's documentation says function calling gives the model definitions of external tools. The model decides whether a tool is needed and outputs structured data naming the tool and its parameters. Your application then executes the tool and feeds the result back to the model. The option where the model runs the lookup by itself is the common misunderstanding: the application, not the model, executes the call.

Sources: [Introduction to function calling](https://docs.cloud.google.com/gemini/platform/models/tools/function-calling) (Google Cloud)

</details>

### 12. Techniques to improve gen AI model output

A team uses a Gemini model to assign each support ticket to one of five fixed categories. The same ticket sometimes gets different categories on repeat runs. Which parameter change should the team try first?

- **A.** Raise top-P, so that the model samples from a wider set of candidate tokens
- **B.** Raise the maximum output tokens, so that the model can write longer responses
- **C.** Lower the temperature, so that token selection becomes less random
- **D.** Raise the temperature, so that the model gives more diverse responses

<details>
<summary>Show the answer</summary>

**C.** Google Cloud's documentation says temperature controls the degree of randomness in token selection. Lower temperatures suit prompts that need a less open-ended response, and at a temperature of 0 responses are mostly deterministic. Raising top-P is tempting because it is also a sampling setting, but the documentation says a higher top-P gives more random responses, which is the opposite of what a classifier needs.

Sources: [Experiment with parameter values](https://docs.cloud.google.com/gemini/platform/models/prompts/adjust-parameter-values) (Google Cloud)

</details>

### 13. Techniques to improve gen AI model output

A model extracts product details as JSON, but the key names change in style between responses. The team needs every response to follow one house format. Which prompting technique addresses this most directly?

- **A.** Few-shot prompting, by including a few example inputs with correctly formatted outputs
- **B.** Zero-shot prompting, by sending the instruction with no examples or added context
- **C.** Chain-of-thought prompting, by asking the model to reason through intermediate steps
- **D.** Grounding with Google Search, by connecting the model to current public web results

<details>
<summary>Show the answer</summary>

**A.** Google Cloud's documentation says few-shot prompts include examples that show the model what a good response looks like, and that they are often used to regulate output formatting, phrasing and patterning. It advises pairing the examples with clear instructions. Zero-shot prompting is what the team is in effect doing already: an instruction with no examples, which leaves the format to the model.

Sources: [Include few-shot examples](https://docs.cloud.google.com/gemini/platform/models/prompts/few-shot-examples) (Google Cloud), [Prompt Engineering for AI Guide](https://cloud.google.com/discover/what-is-prompt-engineering) (Google Cloud)

</details>

### 14. Techniques to improve gen AI model output

A news summary assistant gives out-of-date answers about events that took place after its model was trained. The answers must reflect current public information. Which approach should the team use?

- **A.** Lower the temperature so that the model always selects the most probable tokens
- **B.** Use Grounding with Google Search to connect the model to up-to-date web information
- **C.** Add few-shot examples so that the model copies the phrasing of earlier summaries
- **D.** Ground the model only in the company's internal HR and finance document store

<details>
<summary>Show the answer</summary>

**B.** Google Cloud explains that large language models are limited to their pre-trained data, which leads to outdated responses, and that grounding supplies up-to-date information. Its documentation recommends Grounding with Google Search when you want to connect a model to world knowledge or up-to-date information on the internet. Lowering the temperature only reduces randomness. It cannot add facts the model never saw.

Sources: [What is Retrieval-Augmented Generation (RAG)?](https://cloud.google.com/use-cases/retrieval-augmented-generation) (Google Cloud), [Grounding with Google Search](https://docs.cloud.google.com/gemini/platform/models/tools/grounding/grounding-with-google-search) (Google Cloud), [Experiment with parameter values](https://docs.cloud.google.com/gemini/platform/models/prompts/adjust-parameter-values) (Google Cloud)

</details>

### 15. Techniques to improve gen AI model output

A planning assistant often gets multi-step calculation questions wrong when asked for the answer directly. The team wants the model to work through the problem in stages. Which prompting technique is designed for this?

- **A.** Zero-shot prompting, which gives a direct instruction with no examples
- **B.** One-shot prompting, which gives one example of an input and its output
- **C.** Role prompting, which asks the model to answer as a named persona
- **D.** Chain-of-thought prompting, which asks for intermediate reasoning steps

<details>
<summary>Show the answer</summary>

**D.** Google Cloud's prompt engineering guide says chain-of-thought prompting encourages the model to break complex reasoning down into a series of intermediate steps, which leads to a more complete and well-structured final output. One-shot prompting is tempting because an example can help, but its purpose is to show the model the desired input and output pattern, not to make it reason step by step.

Sources: [Prompt Engineering for AI Guide](https://cloud.google.com/discover/what-is-prompt-engineering) (Google Cloud)

</details>

### 16. Business strategies for a successful gen AI solution

A security lead argues that securing a gen AI project means protecting the model and nothing else. Which statement reflects Google's Secure AI Framework (SAIF)?

- **A.** SAIF is a product that encrypts model weights so that no other controls are needed
- **B.** SAIF is a prompt-writing method for getting more accurate answers from a model
- **C.** SAIF is a conceptual framework that addresses risks across the whole AI lifecycle
- **D.** SAIF is a pricing model that sets the cost of security reviews for AI projects

<details>
<summary>Show the answer</summary>

**C.** Google describes SAIF as a conceptual framework to secure AI systems. Its risk map covers four component areas: data, infrastructure, model and application. Google notes that some approaches to AI security focus mainly on the model, whereas SAIF addresses risks and controls throughout the entire AI development lifecycle. The encryption option is tempting but treats SAIF as a single tool, which it is not.

Sources: [Google's Secure AI Framework (SAIF)](https://safety.google/safety/saif/) (Google), [Secure AI Framework](https://saif.google/secure-ai-framework) (Google)

</details>

### 17. Business strategies for a successful gen AI solution

An analytics team wants to use customer records to evaluate a gen AI system without exposing real account numbers. A separate authorised team must be able to recover the original numbers later. Which approach fits?

- **A.** Pseudonymisation with two-way tokens, which can be reversed with the cryptographic key
- **B.** Pseudonymisation with one-way tokens, which are transformed by secure hashing
- **C.** Masking, which replaces some or all characters with a symbol such as an asterisk
- **D.** Deletion, which removes the account number column from the dataset entirely

<details>
<summary>Show the answer</summary>

**A.** Google Cloud's Sensitive Data Protection documentation defines pseudonymisation as replacing sensitive values with cryptographically generated tokens while preserving data utility. A two-way token can be reversed with the same cryptographic key that created it. One-way tokens are the tempting wrong answer: they also hide the value, but the documentation says they are transformed irreversibly, so the original numbers could not be recovered.

Sources: [Pseudonymization](https://docs.cloud.google.com/sensitive-data-protection/docs/pseudonymization) (Google Cloud), [De-identifying sensitive data](https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data) (Google Cloud)

</details>

### 18. Business strategies for a successful gen AI solution

A company has launched an internal gen AI assistant. Tests show accurate output and the system responds quickly. Leaders now want to know whether employees are using it in their daily work. Which type of KPI answers that question?

- **A.** Model quality KPIs, which track the accuracy and effectiveness of model output
- **B.** Adoption KPIs, such as adoption rate and how often the tool is used
- **C.** System quality KPIs, such as deployments, responsiveness and resource use
- **D.** Business operational KPIs, which track effects on business process outcomes

<details>
<summary>Show the answer</summary>

**B.** Google Cloud's guidance on gen AI KPIs says gen AI success depends heavily on changes in human behaviour, so organisations need adoption metrics such as adoption rate (the percentage of active users) and frequency of use. Model quality KPIs are tempting, but they measure how accurate the output is. The scenario says accuracy is already confirmed, and an accurate tool that nobody uses delivers no productivity gain.

Sources: [Measuring gen AI success: A deep dive into the KPIs you need](https://cloud.google.com/transform/gen-ai-kpis-measuring-ai-success-deep-dive) (Google Cloud)

</details>
