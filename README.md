# Agentic AI Engineering · Course 1

[Start with Lesson 1.1](lessons/01/01-understanding-llms/README.md) · [Available labs](#lessons-and-labs) · [Project checkpoints](ROADMAP.md) · [Future courses](FUTURE_COURSES.md)

> “My concert was postponed. I transferred one of my two tickets to a friend. Can I get my money back?”

An AI assistant can write a convincing reply in seconds. **What would you need to check before you trusted it to act?**

In this course you'll build **Encore**, a customer support application for a fictional concert ticketing company. You'll teach it to find a booking, look up the right policy, explain what it found and ask a person to review a refund. Then you'll crash the application halfway through a refund and see whether it can recover safely.

You'll start with one model call in Python. As the application grows, you'll decide which steps belong to the model, which rules Python must enforce and when a person needs to take over. All customer records are fictional and payments are simulated.

## Start here

You'll need basic Python and familiarity with APIs. We use **Python, LangChain and Claude** in the examples. Lesson 1.2 walks you through model access and configuration. This repository uses Python 3.14 and `uv`.

**Lessons 1.1–1.6 and four Python labs are available now.** The LLM Playground comes next. The remaining lessons and Encore projects below are planned.

### Lessons and labs

| Lesson | Question | Try it |
| --- | --- | --- |
| 1.1 | [How does an LLM actually work?](lessons/01/01-understanding-llms/README.md) | Predict what a model will remember. |
| 1.2 | [How do you talk to an LLM using Python?](lessons/01/02-first-llm-call/README.md) | Build a translator and inspect the response. |
| 1.3 | [How much control do we have over an LLM's responses?](lessons/01/03-model-parameters/README.md) | [Compare two output limits](labs/1.3.py) |
| 1.4 | [How much does an LLM call actually cost?](lessons/01/04-token-usage/README.md) | [Calculate cost from token usage](labs/1.4.py) |
| 1.5 | [How does ChatGPT start answering before it finishes thinking?](lessons/01/05-streaming/README.md) | [Assemble a streamed response](labs/1.5.py) |
| 1.6 | [What happens when your AI application stops responding?](lessons/01/06-error-handling/README.md) | [Handle a failed request](labs/1.6.py) |

To try the output limits lab from this checkout, set `ANTHROPIC_API_KEY` in a local `.env` file as shown in [Lesson 1.2](lessons/01/02-first-llm-call/README.md#setting-up-the-environment). The dependencies are already listed in the project. Run these commands from the repository root. The labs send prompts to Anthropic and can incur API charges.

```bash
uv sync --locked
uv run --locked python labs/1.3.py
```

**Try this first.** Before running the lab, predict what will happen at 64 and 512 output tokens. Did the model give all three translations *and* a usage tip for each? Compare your answer with the reported stop reason. That's your first evaluation of an AI application.

## What you'll build next

Each module ends with something you can demonstrate. Run it, change one condition, then turn the failure you discover into a repeatable test. Use the [project checkpoints](ROADMAP.md) to decide when you're ready to move on.

### 1. Finish the LLM Playground

Combine the experiments above into a tool for choosing between prompts.

- **1.7** Build the Playground. Stream the answer and measure completeness, latency, token usage and estimated cost.
- **1.8** Take the coding challenge. Compare two prompts on the same task and defend your choice using the results.

### 2. Turn customer messages into support requests

**Project · Encore request processor.** A customer says their concert was cancelled but leaves out the booking ID. Ask for the missing detail and keep the cancellation claim separate from verified event data.

- **2.1** Use message roles and conversation history to understand follow-up questions.
- **2.2** Classify requests with prompt templates, examples and a set of test messages.
- **2.3** Define the fields your application needs and validate structured model output with Pydantic.
- **2.4** Handle missing details, ambiguous requests and refusals. Write regression tests with pytest.

### 3. Build an agent that can investigate a booking

**Project · Encore event concierge.** Find two tickets under ₹4,000 including fees, then handle a follow-up about an existing booking. The application checks the price and the signed-in customer's access.

- **3.1** Turn Python functions into tools for event search, availability and booking lookup.
- **3.2** Follow a tool call by hand, from the model's request to Python's result and the final answer.
- **3.3** Build the agent loop with LangChain's `create_agent` and inspect the steps it takes.
- **3.4** Use middleware to limit calls, handle tool failures and stop repeated searches.
- **3.5** Keep a conversation across turns and pass trusted user identity separately from chat messages.
- **3.6** Save preferences across sessions. Practise context engineering by selecting relevant history and tools for each request.

### 4. Answer policy questions with evidence

**Project · Encore policy assistant.** Answer a refund question with a citation to the applicable policy. If the documents don't cover travel expenses, say so.

- **4.1** Use embeddings to find passages that express the same idea in different words.
- **4.2** Load and split documents. Store searchable passages with source, section and version metadata.
- **4.3** Build retrieval-augmented generation (RAG). Retrieve evidence first, then generate a cited answer.
- **4.4** Test retrieval and answer quality separately. Give the agent a policy search tool and compare when it chooses to use it.

### 5. Make refunds safe to resume

**Project · Encore refund workflow.** A reviewer approves a refund. The simulated payment service accepts it, but the connection drops before Encore gets confirmation. What should happen when the customer tries again?

- **5.1** Decide when a workflow is preferable to an agent. Model the process with LangGraph state, nodes and edges.
- **5.2** Route requests using verified ownership, ticket status and eligibility rules. Escalate unresolved cases with a summary.
- **5.3** Save progress, pause for human review and resume after a restart.
- **5.4** Make retries safe with a stable transaction identifier and a check of the previous result.

### 6. Test, deploy and operate Encore

**Project · Encore support API.** Give customers and reviewers different permissions. Make a failed request easy to trace, reproduce and fix.

- **6.1** Inspect LangSmith traces and compare two versions on the same cases for correctness, cost and latency.
- **6.2** Expose chat, booking lookup and refund review through an authenticated FastAPI service.
- **6.3** Test cross-account access, misleading instructions in documents and attempts to bypass approval.
- **6.4** Package the service with Docker, deploy it with persistent storage and verify logs, health checks and recovery.

**Integration demo** — Compare a direct Python tool with the same booking lookup exposed through the Model Context Protocol (MCP). Discuss when a separate integration service earns its complexity.

### 7. Deliver the capstone independently

**Project · Encore release and incident review.** Take responsibility for a change to a working system.

- **7.1** Investigate an incident such as a stale citation, a duplicate refund attempt or a spike in model calls. Reproduce it, fix it and add a regression test.
- **7.2** Ship a reproducible release. Demonstrate a customer conversation, a human review and recovery from a failure. Explain your design choices and remaining risks.

## What goes in your portfolio?

A reviewer should be able to run your application, inspect a decision and see how you know it works. Include an architecture diagram, setup instructions, fictional test data, automated tests, a measured evaluation report and a short incident write-up.

Use the [Encore acceptance scenarios](ROADMAP.md#capstone-review) for your demo. When you're ready to explore a specialization, see [future courses and projects](FUTURE_COURSES.md).
