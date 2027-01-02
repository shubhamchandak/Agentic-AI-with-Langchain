# Agentic AI with LangChain · Future courses

[Course 1 introduction](README.md) · [Course 1 lessons](ROADMAP.md) · [Course 1 projects](PROJECTS.md)

Course 1 teaches you to build **Encore**, a Python application that searches concert policies, looks up bookings and routes simulated refunds for human review. It covers the basics of tools, document search, workflows and evaluation.

The six courses below are **proposed specializations**. Each explores one engineering problem through a separate capstone. You can choose by interest once you can build and test a basic agent in Python. The course numbers are for reference. You can complete Course 1 on its own.

| If you're asking… | Explore |
| --- | --- |
| Why did my assistant cite the wrong document? | [02 · Advanced RAG](#02-advanced-rag-engineering) |
| How do I recover a process that runs for days? | [03 · Advanced LangGraph](#03-advanced-langgraph-workflows) |
| How can several AI clients share my tools? | [04 · MCP and integrations](#04-mcp-and-ai-integrations) |
| Would delegating research improve the result? | [05 · Multi-agent systems](#05-multi-agent-systems-and-deep-agents) |
| Why did quality drop after a release? | [06 · Production AI](#06-production-ai-and-llmops) |
| How can someone show and describe a problem? | [07 · Multimodal and voice AI](#07-multimodal-and-voice-ai) |

## 02. Advanced RAG engineering

**PolicyLens · Search changing company policies.** An employee wants to compare a travel policy from a previous year with today's version. The documents include scanned tables, revisions and restricted sections.

Retrieval-augmented generation (RAG) uses retrieved documents as evidence for a model’s answer. Explore document parsing, chunking experiments, hybrid search, reranking, metadata filters, access control and retrieval evaluation.

**Capstone test** — Compare two retrieval strategies on the same questions. Show the correct version and page for each claim, measure retrieval errors and verify that restricted passages stay out of unauthorized results.

## 03. Advanced LangGraph workflows

**Resolve · Coordinate a simulated insurance claim.** A claim arrives with incomplete evidence. Several checks can run in parallel, but the process may wait days for a document and a human decision.

Use LangGraph to coordinate the steps of the claim. Explore subgraphs, parallel execution, state updates, durable checkpoints, replay and recovery when an external operation partly succeeds.

**Capstone test** — Interrupt the process at different stages. Recover the pending claim, preserve completed checks and demonstrate that resuming creates no duplicate requests. A human reviewer makes the final decision.

## 04. MCP and AI integrations

**Workspace Bridge · Share tools across applications.** A support assistant and a developer assistant need access to the same issue tracker and documentation, with different permissions.

Build a Model Context Protocol (MCP) server and clients. Explore tool discovery, resources, prompts, authentication, authorization, timeouts and recovery.

**Capstone test** — Connect two clients to one server using fictional workspace data. Demonstrate a permitted lookup, a denied write and recovery from a lost connection.

## 05. Multi-agent systems and Deep Agents

**BriefRoom · Produce a research brief with verifiable sources.** Start with a single research agent. Then divide the work among researchers and a reviewer.

Use Deep Agents to plan work and delegate subtasks. Explore handoffs, context isolation, skills, file permissions, sandboxed execution and asynchronous subagents.

**Capstone test** — Run both designs on the same research assignments. Compare supported claims, missed evidence, time and cost. Recommend the simpler design when delegation offers no measurable benefit.

## 06. Production AI and LLMOps

**Agent Reliability Lab · Investigate a problematic release.** A support application has become slower and more expensive. Customers also report incorrect answers. Start with Encore or an equivalent service.

LLMOps covers how teams evaluate, release and maintain applications powered by large language models. Explore tracing, offline and online evaluation, human review of model-based graders, model routing, caching, load testing, release checks and rollback.

**Capstone test** — Reproduce the regression, isolate a cause and compare the fix with the original version under equivalent conditions. Write a measured before-and-after report and a rollback plan.

## 07. Multimodal and voice AI

**FixMyDevice · Help a customer troubleshoot a device.** The customer uploads a photo of an error display, describes the issue aloud and interrupts the assistant to correct the model number.

Explore image understanding, manual retrieval, speech recognition, speech synthesis, streaming, interruption handling and human handoff.

**Capstone test** — Demonstrate that the correction changes which manual the assistant uses. When the image is unclear, ask for clarification or hand off the case with a useful summary.
