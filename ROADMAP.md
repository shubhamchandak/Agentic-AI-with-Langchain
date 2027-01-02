# Agentic AI with LangChain · Course roadmap

[Course home](README.md) · [Setup and labs](labs/README.md) · [Project briefs](PROJECTS.md) · [Future courses](FUTURE_COURSES.md)

Learn to build an AI application in Python, starting with a single request to Claude. First you'll measure how a language model behaves. Then you'll build **Encore**, a fictional ticketing assistant that investigates bookings, cites policies and sends refund requests to a human reviewer.

**How to use this syllabus** — Start with [Lesson 1.1](lessons/01/01-understanding-llms/README.md). Follow the numbered lessons in order and use the project at the end of each module to practise independently. Linked titles open available lessons. Plain-text titles show planned lessons. A lab link opens the Python file for that experiment.

| Module | Lessons | What you'll learn | What you'll build |
| --- | --- | --- | --- |
| [1. Understanding LLMs](#module-1-understanding-llms) | 1.1–1.8 | Model behavior, configuration, cost and reliability | [LLM Playground](PROJECTS.md#1-llm-playground) |
| [2. Structured AI applications](#module-2-structured-ai-applications) | 2.1–2.4 | Prompts, conversation history and validated data | [Request processor](PROJECTS.md#2-request-processor) |
| [3. Tools, agents and memory](#module-3-tools-agents-and-memory) | 3.1–3.6 | Tool calling, middleware and context management | [Event concierge](PROJECTS.md#3-event-concierge) |
| [4. Retrieval-augmented generation](#module-4-retrieval-augmented-generation) | 4.1–4.4 | Document search, citations and evaluation | [Policy assistant](PROJECTS.md#4-policy-assistant) |
| [5. LangGraph workflows](#module-5-langgraph-workflows) | 5.1–5.4 | Routing, persistence, human approval and recovery | [Refund workflow](PROJECTS.md#5-refund-workflow) |
| [6. Production engineering](#module-6-production-engineering) | 6.1–6.4 | Testing, tracing, security, deployment and monitoring | [Support API](PROJECTS.md#6-support-api) |
| [7. Independent capstone](#module-7-independent-capstone) | 7.1–7.2 | Incident investigation and release verification | [Encore release](PROJECTS.md#7-encore-release-and-incident-review) |

## Module 1. Understanding LLMs

Before you let a large language model (LLM) act for a customer, learn what affects its responses and how to check whether it finished a task.

| Lesson | Topic | Subtopics and practice |
| --- | --- | --- |
| 1.1 | [How does an LLM actually work?](lessons/01/01-understanding-llms/README.md) | Next-token prediction, tokens, temperature, context windows and why separate requests forget information. |
| 1.2 | [How do you talk to an LLM using Python?](lessons/01/02-first-llm-call/README.md) | Provider choice, API keys, LangChain's chat model interface, `invoke()`, response messages and conversation history. Build a translator. |
| 1.3 | [How much control do we have over an LLM's responses?](lessons/01/03-model-parameters/README.md) | Temperature, top-p, top-k, output limits, reasoning effort, provider differences and stop reasons. [Lab · Compare output limits](labs/1.3.py) |
| 1.4 | [How much does an LLM call actually cost?](lessons/01/04-token-usage/README.md) | Usage metadata, input and output rates, cost per task and estimates at scale. [Lab · Calculate cost](labs/1.4.py) |
| 1.5 | [How does ChatGPT start answering before it finishes thinking?](lessons/01/05-streaming/README.md) | Streaming, response chunks, time to first text, total latency and reconstructing the answer. [Lab · Stream a response](labs/1.5.py) |
| 1.6 | [What happens when your AI application stops responding?](lessons/01/06-error-handling/README.md) | Authentication, rate limits, timeouts, retries, interrupted streams and error messages. [Lab · Handle errors](labs/1.6.py) |
| 1.7 | [Can you build your own LLM Playground?](lessons/01/07-llm-playground/README.md) | Combine configurable requests, streaming, timing, usage and error handling. Compare two prompts on the same task. [Lab · LLM Playground](labs/1.7.py) |
| 1.8 | Which prompt would you ship, and how would you prove it's better? | Define success criteria, check completeness and justify a prompt choice using quality, latency and cost. |

<details>
<summary><strong>Inside Lessons 1.1–1.7</strong> · Jump directly to a section</summary>

**1.1 · How does an LLM actually work?**

1. [How does the model choose what comes next?](lessons/01/01-understanding-llms/README.md#1-how-does-the-model-choose-what-comes-next)
2. [What exactly is a token?](lessons/01/01-understanding-llms/README.md#2-what-exactly-is-a-token)
3. [What does temperature change?](lessons/01/01-understanding-llms/README.md#3-what-does-temperature-change)
4. [What is a context window?](lessons/01/01-understanding-llms/README.md#4-what-is-a-context-window)
5. [Does an LLM remember you?](lessons/01/01-understanding-llms/README.md#5-does-an-llm-remember-you)
6. [How does everything connect?](lessons/01/01-understanding-llms/README.md#6-how-does-everything-connect)
7. [What we'll build in Module 1](lessons/01/01-understanding-llms/README.md#7-what-well-build-in-module-1)

**1.2 · How do you talk to an LLM using Python?**

1. [What's happening behind the chat window?](lessons/01/02-first-llm-call/README.md#1-whats-happening-behind-the-chat-window)
2. [Why are we using LangChain?](lessons/01/02-first-llm-call/README.md#2-why-are-we-using-langchain)
3. [Let's make our first LLM call](lessons/01/02-first-llm-call/README.md#3-lets-make-our-first-llm-call)
4. [What actually happens when you call `invoke()`?](lessons/01/02-first-llm-call/README.md#4-what-actually-happens-when-you-call-invoke)
5. [What exactly did the model return?](lessons/01/02-first-llm-call/README.md#5-what-exactly-did-the-model-return)
6. [Can the same model object remember a conversation?](lessons/01/02-first-llm-call/README.md#6-can-the-same-model-object-remember-a-conversation)
7. [A small challenge — Build a translator](lessons/01/02-first-llm-call/README.md#7-a-small-challenge--build-a-translator)
8. [How does everything connect?](lessons/01/02-first-llm-call/README.md#8-how-does-everything-connect)

**1.3 · How much control do we have over an LLM's responses?**

1. [What are model parameters?](lessons/01/03-model-parameters/README.md#1-what-are-model-parameters)
2. [Temperature — How predictable should the response be?](lessons/01/03-model-parameters/README.md#2-temperature--how-predictable-should-the-response-be)
3. [Can we actually configure temperature in Claude?](lessons/01/03-model-parameters/README.md#3-can-we-actually-configure-temperature-in-claude)
4. [Top-p and top-k — Which tokens should we even consider?](lessons/01/03-model-parameters/README.md#4-top-p-and-top-k--which-tokens-should-we-even-consider)
5. [Max tokens — How long should the answer be?](lessons/01/03-model-parameters/README.md#5-max-tokens--how-long-should-the-answer-be)
6. [Reasoning effort — How much work should the model do?](lessons/01/03-model-parameters/README.md#6-reasoning-effort--how-much-work-should-the-model-do)
7. [Let's experiment with a real model](lessons/01/03-model-parameters/README.md#7-lets-experiment-with-a-real-model)
8. [Is limiting tokens the best way to get shorter answers?](lessons/01/03-model-parameters/README.md#8-is-limiting-tokens-the-best-way-to-get-shorter-answers)
9. [How does everything connect?](lessons/01/03-model-parameters/README.md#9-how-does-everything-connect)

**1.4 · How much does an LLM call actually cost?**

1. [What's inside an LLM response?](lessons/01/04-token-usage/README.md#1-whats-inside-an-llm-response)
2. [Are all tokens priced equally?](lessons/01/04-token-usage/README.md#2-are-all-tokens-priced-equally)
3. [Let's calculate the cost using Python](lessons/01/04-token-usage/README.md#3-lets-calculate-the-cost-using-python)
4. [How expensive is that at scale?](lessons/01/04-token-usage/README.md#4-how-expensive-is-that-at-scale)
5. [A small experiment — Does a longer prompt always cost more?](lessons/01/04-token-usage/README.md#5-a-small-experiment--does-a-longer-prompt-always-cost-more)

**1.5 · How does ChatGPT start answering before it finishes thinking?**

1. [Would you rather wait?](lessons/01/05-streaming/README.md#1-would-you-rather-wait)
2. [What's happening behind the scenes?](lessons/01/05-streaming/README.md#2-whats-happening-behind-the-scenes)
3. [Let's build it](lessons/01/05-streaming/README.md#3-lets-build-it)
4. [Practice lab — Stream your first response](lessons/01/05-streaming/README.md#4-practice-lab--stream-your-first-response)
5. [What if we also need the complete response?](lessons/01/05-streaming/README.md#5-what-if-we-also-need-the-complete-response)
6. [Does streaming make the model faster or cheaper?](lessons/01/05-streaming/README.md#6-does-streaming-make-the-model-faster-or-cheaper)

**1.6 · What happens when your AI application stops responding?**

1. [Should you always try again?](lessons/01/06-error-handling/README.md#1-should-you-always-try-again)
2. [How long should your application wait?](lessons/01/06-error-handling/README.md#2-how-long-should-your-application-wait)
3. [What if the failure is temporary?](lessons/01/06-error-handling/README.md#3-what-if-the-failure-is-temporary)
4. [What happens when all retries fail?](lessons/01/06-error-handling/README.md#4-what-happens-when-all-retries-fail)
5. [Practice lab — Build a more reliable travel assistant](lessons/01/06-error-handling/README.md#5-practice-lab--build-a-more-reliable-travel-assistant)
6. [What if streaming fails halfway through?](lessons/01/06-error-handling/README.md#6-what-if-streaming-fails-halfway-through)

**1.7 · Can you build your own LLM Playground?**

1. [Change one thing](lessons/01/07-llm-playground/README.md#1-change-one-thing)
2. [Watch the answer arrive](lessons/01/07-llm-playground/README.md#2-watch-the-answer-arrive)
3. [Compare the reports](lessons/01/07-llm-playground/README.md#3-compare-the-reports)
4. [Interrupt a response](lessons/01/07-llm-playground/README.md#4-interrupt-a-response)

</details>

**[Project 1 · LLM Playground](PROJECTS.md#1-llm-playground)** — Show whether the less expensive prompt still delivers every requested part of an itinerary.

## Module 2. Structured AI applications

A customer can describe a problem in a dozen ways. Your application needs a consistent set of fields and a way to ask for missing information.

| Lesson | Topic | Subtopics and practice |
| --- | --- | --- |
| 2.1 | How does an LLM know what “make it shorter” refers to? | System, human and AI messages, message order and follow-up questions. Interpret a reply that contains only a booking ID. |
| 2.2 | Can a few examples teach a model to sort unfamiliar requests? | Prompt templates, variables, examples and a set of messages for comparing classifications. |
| 2.3 | How do you get an answer your Python code can actually use? | Structured output, Pydantic schemas, allowed values, optional fields and validation errors. |
| 2.4 | When should an AI ask a follow-up question instead of guessing? | Ambiguity, clarification, refusals, customer claims versus verified records and regression tests with pytest. |

**[Project 2 · Request processor](PROJECTS.md#2-request-processor)** — Extract the customer's intent and request the missing booking ID without inventing one.

## Module 3. Tools, agents and memory

An agent can choose to look up an event or inspect a booking. You decide which functions it can call, what data it sees and when it must stop.

| Lesson | Topic | Subtopics and practice |
| --- | --- | --- |
| 3.1 | How can an LLM look up information it was never trained on? | Type hints, decorators, descriptions, input schemas and validation. Build event search, availability and booking tools. |
| 3.2 | When an LLM calls a tool, who actually runs the code? | Bind tools to a model, inspect a tool call, validate arguments, execute Python and return the matching tool result by hand. |
| 3.3 | How does an agent decide what to do next? | Model and tool loops, `create_agent`, state, streamed updates and stopping conditions. Trace a multi-step search. |
| 3.4 | What stops an agent from calling the same tool forever? | Built-in and custom middleware for model and tool calls, execution limits, selective retries and fallback behavior. |
| 3.5 | How does an agent remember you without mixing you up with someone else? | Short-term memory, conversation threads, saved state, trusted user identity and isolated booking access. |
| 3.6 | What should an agent remember tomorrow, and what should it forget? | Long-term preferences, memory stores and context engineering. Select relevant history and tools, then trim or summarize long conversations. |

**[Project 3 · Event concierge](PROJECTS.md#3-event-concierge)** — Find tickets within a total budget, include fees and prove that one customer cannot read another customer's bookings.

## Module 4. Retrieval-augmented generation

Refund policies change. Retrieval-augmented generation (RAG) gives the model relevant documents to consult when answering a question.

| Lesson | Topic | Subtopics and practice |
| --- | --- | --- |
| 4.1 | How can a search for “money back” find a page about refunds? | Embeddings, vectors, similarity and paraphrases. Match “money back” to a passage about refunds. |
| 4.2 | How do you turn a pile of documents into a searchable knowledge base? | Document loading, chunk size, overlap, vector stores, source metadata and filters for policy versions. |
| 4.3 | Can your AI show exactly where it found an answer? | Two-step RAG, relevant passages, citations, unsupported claims and what to do when evidence is missing. |
| 4.4 | Did the AI get it wrong, or did it read the wrong page? | Expected sources, retrieval checks, answer quality and citation accuracy. Compare always retrieving first with letting an agent call a search tool. |

**[Project 4 · Policy assistant](PROJECTS.md#4-policy-assistant)** — Cite the policy that applies to the event and recognize questions the documents cannot answer.

## Module 5. LangGraph workflows

An agent can investigate a refund. A workflow makes sure the application checks ownership, applies the rules and records approval before any simulated payment.

| Lesson | Topic | Subtopics and practice |
| --- | --- | --- |
| 5.1 | When do you need an agent, and when is a Python function enough? | Agents versus workflows, typed state, LangGraph nodes, edges and state updates. Map the refund process. |
| 5.2 | How do you make sure an AI follows your business rules? | Conditional branches, ownership checks, ticket transfers, eligibility rules, amount calculations and escalation summaries. |
| 5.3 | Can an agent wait for a human and pick up where it left off? | Persistent checkpoints, interrupts, reviewer authorization, approval, rejection and recovery after a restart. |
| 5.4 | What if the payment went through but your app never got the reply? | Durable execution, retries and idempotency. Reuse a transaction identifier and check the ledger to prevent duplicate payments. |

**[Project 5 · Refund workflow](PROJECTS.md#5-refund-workflow)** — Restart a pending case and demonstrate that retrying a completed request leaves exactly one refund in the ledger.

## Module 6. Production engineering

Make Encore accessible to another application and give its operator a way to investigate errors without exposing customer data.

| Lesson | Topic | Subtopics and practice |
| --- | --- | --- |
| 6.1 | How do you know your agent got better after you changed the prompt? | LangSmith traces, evaluation datasets, repeatable tests, task success, latency, cost and comparing releases. |
| 6.2 | How do you turn a local Python script into an AI service? | FastAPI endpoints, request validation, authentication, customer and reviewer permissions and persistent case records. |
| 6.3 | What if a document tells your agent to ignore its instructions? | Prompt injection in messages and retrieved documents, cross-account access, sensitive data in traces and approval checks. |
| 6.4 | It works on your laptop. Will it survive a server restart? | Docker, configuration, secrets, persistent storage, health checks, logs and restart tests. |

**Integration demonstration** — Compare a direct booking lookup with the same tool exposed through a Model Context Protocol (MCP) server. Decide when several clients would benefit from sharing that integration.

**[Project 6 · Support API](PROJECTS.md#6-support-api)** — Deploy the service, verify access restrictions and use a trace to explain one failure.

## Module 7. Independent capstone

Bring the earlier projects together. Another developer should be able to run the service and verify your results from the material you provide.

| Lesson | Topic | Subtopics and practice |
| --- | --- | --- |
| 7.1 | Your agent gave the wrong answer in production. Where do you look first? | Reproduce a stale citation, duplicate refund attempt or spike in model calls. Isolate the cause, fix it and add a regression test. |
| 7.2 | Would you trust your agent with real users? | Reproducible setup, architecture diagram, evaluation report, failure recovery demo and known limitations. Explain where the model, code and human reviewer each make decisions. |

**[Project 7 · Encore release and incident review](PROJECTS.md#7-encore-release-and-incident-review)** — Demonstrate a complete case and handle a new requirement independently. Use the [capstone review](PROJECTS.md#capstone-review) to verify the release.

[Course home](README.md) · [All projects](PROJECTS.md) · [Future specializations](FUTURE_COURSES.md)
