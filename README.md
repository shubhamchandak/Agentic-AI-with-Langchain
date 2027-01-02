# Agentic AI with LangChain

**How does an AI decide when to answer, when to run your code and when to ask you first?**

Start with a single message to Claude. Learn how an AI agent chooses its next step, then build one you can test, debug and deploy in Python.

**[Start learning →](lessons/01/01-understanding-llms/README.md)** &nbsp; · &nbsp; [Roadmap](ROADMAP.md) &nbsp; · &nbsp; [Python labs](labs/README.md) &nbsp; · &nbsp; [Projects](PROJECTS.md)

*Self-paced · Basic Python · 7 modules · 32 lessons · 7 available now*

## 🎯 What you'll learn

- **Understand LLMs.** Explain why answers vary and measure what they cost.
- **Build agents.** Connect Python tools, manage memory and limit repeated calls.
- **Search documents.** Use retrieval-augmented generation (RAG) to answer with citations.
- **Design workflows.** Pause for human approval and resume safely with LangGraph.
- **Ship and improve.** Deploy a FastAPI service and trace failures with LangSmith.

## 🧭 Learning path

Expand a stage to see the questions you'll tackle. Linked lessons are ready to read. The rest are planned.

<details>
<summary><strong>Understand the model</strong> · Modules 1–2 · Prompts, cost and structured output</summary>

**1. Understanding LLMs**

- 1.1 · [How does an LLM actually work?](lessons/01/01-understanding-llms/README.md)
- 1.2 · [How do you talk to an LLM using Python?](lessons/01/02-first-llm-call/README.md)
- 1.3 · [How much control do we have over an LLM's responses?](lessons/01/03-model-parameters/README.md)
- 1.4 · [How much does an LLM call actually cost?](lessons/01/04-token-usage/README.md)
- 1.5 · [How does ChatGPT start answering before it finishes thinking?](lessons/01/05-streaming/README.md)
- 1.6 · [What happens when your AI application stops responding?](lessons/01/06-error-handling/README.md)
- 1.7 · [Can you build your own LLM Playground?](lessons/01/07-llm-playground/README.md)
- 1.8 · Which prompt would you ship, and how would you prove it's better?

**2. Prompts and structured output**

- 2.1 · How does an LLM know what “make it shorter” refers to?
- 2.2 · Can a few examples teach a model to sort unfamiliar requests?
- 2.3 · How do you get an answer your Python code can actually use?
- 2.4 · When should an AI ask a follow-up question instead of guessing?

</details>

<details>
<summary><strong>Build an agent</strong> · Modules 3–5 · Tools, memory, retrieval and workflows</summary>

**3. Tools, agents and memory**

- 3.1 · How can an LLM look up information it was never trained on?
- 3.2 · When an LLM calls a tool, who actually runs the code?
- 3.3 · How does an agent decide what to do next?
- 3.4 · What stops an agent from calling the same tool forever?
- 3.5 · How does an agent remember you without mixing you up with someone else?
- 3.6 · What should an agent remember tomorrow, and what should it forget?

**4. Search and retrieval-augmented generation**

- 4.1 · How can a search for “money back” find a page about refunds?
- 4.2 · How do you turn a pile of documents into a searchable knowledge base?
- 4.3 · Can your AI show exactly where it found an answer?
- 4.4 · Did the AI get it wrong, or did it read the wrong page?

**5. Workflows with LangGraph**

- 5.1 · When do you need an agent, and when is a Python function enough?
- 5.2 · How do you make sure an AI follows your business rules?
- 5.3 · Can an agent wait for a human and pick up where it left off?
- 5.4 · What if the payment went through but your app never got the reply?

</details>

<details>
<summary><strong>Deploy and debug</strong> · Modules 6–7 · Testing, monitoring and capstone</summary>

**6. Testing, deployment and monitoring**

- 6.1 · How do you know your agent got better after you changed the prompt?
- 6.2 · How do you turn a local Python script into an AI service?
- 6.3 · What if a document tells your agent to ignore its instructions?
- 6.4 · It works on your laptop. Will it survive a server restart?

**7. Independent capstone**

- 7.1 · Your agent gave the wrong answer in production. Where do you look first?
- 7.2 · Would you trust your agent with real users?

</details>

[Explore the detailed syllabus and subtopics →](ROADMAP.md)

## 💡 Try a question

You call the same large language model (LLM) twice. First you say, “My name is Maya.” Then you ask, “What's my name?”

<details>
<summary><strong>Will it remember?</strong></summary>

If the second call sends only the question and there's no saved history, the model has no way to know. Include the first message in the second request and it can use your name. That small change is the starting point for agent memory.

[Explore the experiment in Lesson 1.1](lessons/01/01-understanding-llms/README.md#5-does-an-llm-remember-you)

</details>

## 🧪 Learn by doing

- **Read** [How does an LLM actually work?](lessons/01/01-understanding-llms/README.md) without an API key.
- **Experiment** with [output limits, cost, streaming and retries](labs/README.md#choose-a-lab). Live calls may incur charges.
- **Build** an [LLM Playground](PROJECTS.md#1-llm-playground) and a [customer support agent](PROJECTS.md#7-encore-release-and-incident-review) using fictional data.

[Set up Python](labs/README.md#set-up-python) · [Review the capstone](PROJECTS.md#capstone-review) · [Explore future courses](FUTURE_COURSES.md)
