# Agentic AI lab

Work through one project at a time. For each one, predict the behavior, run it, break it deliberately, then turn the failure into a test.

[Start with Lesson 1.1](lessons/01/01-understanding-llms/README.md) · [Lesson 1.2](lessons/01/02-first-llm-call/README.md) · [Lesson 1.3](lessons/01/03-model-parameters/README.md) · [Lesson 1.4](lessons/01/04-token-usage/README.md) · [Lesson 1.5](lessons/01/05-streaming/README.md) · [Lesson 1.6](lessons/01/06-error-handling/README.md) · [15-module roadmap](ROADMAP.md)

## Earlier practice project · Concert scout

The original lesson01.py script is missing from this checkout. The exercise below describes the earlier demo. The course begins with LLM fundamentals.

From this directory run `.venv/bin/python lesson01.py`. No key needed.

A workflow follows rules you write. In an agent loop, a model can choose the next action based on the messages so far. Here LangChain's create_agent runs that loop. A scripted model makes the first experiment reproducible.

1. Read the human message. What facts are missing?
2. Inspect the first AI message. It requests two calls. The @tool decorator turns the typed Python function and its description into an interface a model can use.
3. Match each request to its ToolMessage. The runtime executes Python and adds the results to the message history. Both calls can run independently.
4. The second AI message has no tool calls, so the loop ends. The recursion limit bounds runaway execution.

### Break it

Change rock from 1450 to 950 in SHOWS. Predict which messages change. Run again. The recorded answer is now stale. Write a check that rejects any conclusion inconsistent with the returned prices. Restore the price after testing.

### Switch to a real model

With an Anthropic key in .env, replace MODEL_ID with a tool-capable model available to your account and run `.venv/bin/python lesson01.py --model anthropic:MODEL_ID`. This sends the question and tool data to the provider and may incur charges. Try a missing genre and a budget equal to the ticket price. Does the model check both prices? Should Python handle the comparison?

## Project sequence

| Build | Learn | Done when |
|---|---|---|
| Concert scout | Messages, model settings, prompts, tool schemas, structured output, validation | Correctly handles missing prices and exact budgets |
| Study buddy for your LLM PDF | Document loading, chunks, embeddings, vector search, retrieval-augmented generation, context limits | Quotes the right page and abstains when evidence is missing |
| Weekend planner | LangGraph nodes, edges, state, reducers, checkpoints, short and long-term memory, interrupts | Resumes after a restart and waits for approval before booking a simulated event |
| Documentation detective | MCP clients and servers, tool discovery, permissions, prompt injection | Checks a LangChain API against reference docs and ignores instructions in retrieved text |
| Research desk | Deep Agents planning, files, skills, subagents, context management | Produces a sourced brief with a separate review step |
| Quality dashboard | LangSmith traces, datasets, evaluators, regression tests, cost and latency | Compares two prompts on the same cases and explains a failure from a trace |
| Ship the study buddy | Streaming, timeouts, retries, access control, deployment and monitoring | Handles a failed tool without leaking secrets or repeating side effects |

Keep a small set of test questions from day one. Use fictional data until you decide what may be sent to a model or tracing service.
