# Free practice tests for AI certifications

Original practice questions for four AI certification exams. Every question has an explanation and a link to the vendor's own documentation, so you can check the answer and read further.

From [SkillMaple](https://skillmaple.com). Free to use, change and share.

| Exam | Provider | Questions | Read | Quiz command |
| --- | --- | --- | --- | --- |
| GitHub Copilot (GH-300) | GitHub | 18 | [Questions and answers](exams/github-copilot-gh-300.md) | `python quiz.py github-copilot-gh-300` |
| Google Cloud Generative AI Leader | Google Cloud | 18 | [Questions and answers](exams/google-cloud-generative-ai-leader.md) | `python quiz.py google-cloud-generative-ai-leader` |
| NVIDIA Agentic AI (NCP-AAI) | NVIDIA | 18 | [Questions and answers](exams/nvidia-agentic-ai-ncp-aai.md) | `python quiz.py nvidia-agentic-ai-ncp-aai` |
| Claude Certified Architect (CCAR-F) | Anthropic | 18 | [Questions and answers](exams/claude-certified-architect-foundations.md) | `python quiz.py claude-certified-architect-foundations` |

## What these are, and what they are not

- The questions are original. They were written against each vendor's published exam guide. They are not real exam questions and were not copied from any exam.
- They are a way to find the topics you need to study. A good score here does not promise a pass.
- Exam facts such as fees, timing and pass marks change. Each exam page gives the date we last checked and links to the official page. Where we could not confirm something, the page says so under "What we could not confirm".
- SkillMaple is not affiliated with Anthropic, GitHub, Google Cloud or NVIDIA.

## Read the questions

Open any file in [`exams/`](exams/). Each answer is folded away until you click "Show the answer".

## Take a quiz in the terminal

You need Python 3.10 or newer. Nothing to install.

```bash
git clone https://github.com/skillmaple/ai-certification-practice-tests.git
cd ai-certification-practice-tests
python quiz.py --list
python quiz.py github-copilot-gh-300
```

Type the letter of your answer and press Enter. Press Enter alone to skip a question. At the end you get your score for each exam domain and the explanation for every question you missed.

```bash
python quiz.py github-copilot-gh-300 --shuffle --limit 10
```

`--shuffle` asks the questions in a random order. `--limit 10` stops after ten.

## Use the questions in your own tool

Each exam is also a JSON file in `exams/`. A question looks like this:

```json
{
  "id": "q01",
  "domain": "The exam domain it belongs to",
  "question": "The question text",
  "options": ["First option", "Second option", "Third option", "Fourth option"],
  "answer": 1,
  "explanation": "Why that option is right",
  "sources": [{ "title": "Page title", "url": "https://...", "publisher": "Who wrote it" }]
}
```

`answer` counts from 0, so 1 means the second option.

## More from SkillMaple

- [Take these sets in the browser](https://skillmaple.com/practice-exams)
- [Free roadmaps](https://skillmaple.com/roadmaps) for AI and machine learning careers
- [Free AI projects in Python](https://github.com/skillmaple/free-ai-projects)
- [Live courses](https://skillmaple.com/courses), including certification preparation

## Found a mistake?

Open an issue with the exam, the question number and the page that shows the right answer. Vendors change their products often, and corrections are welcome.

## Licence

The questions are CC BY 4.0. The quiz script is MIT. See [LICENSE](LICENSE).
