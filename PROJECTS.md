# Agentic AI with LangChain · Project briefs

[Course home](README.md) · [Setup and labs](labs/README.md) · [Lessons and subtopics](ROADMAP.md) · [Capstone review](#capstone-review)

These are build specifications for the course. Each brief gives you a problem, a way to test your solution and something to save for your portfolio. The first project compares language model responses. The remaining projects fit together into **Encore**, a fictional concert ticketing service where customers ask for help and support staff review refund requests.

Start with small Python functions and fictional records. Use a simulated payment ledger, a record of each refund and its transaction reference. Keep model calls separate from business rules so you can test prices, access checks and retries without paying for a model request.

## 1. LLM Playground

[Module 1 lessons](ROADMAP.md#module-1-understanding-llms) · Compare two prompts on the same task.

Build a Python utility that accepts a prompt, displays the response as it arrives and reports whether the result meets your criteria. Change one variable at a time so you can explain any difference.

- [ ] Compare two prompts for the same five-day itinerary. Check for one attraction and one food recommendation per day.
- [ ] Record time to first text, total response time, token usage and estimated cost alongside task completion.
- [ ] Simulate a timeout. Show how the Playground distinguishes an incomplete run from a successful response.

**What to save** — A comparison table and a recommendation you can defend. Reuse the same measurement approach when evaluating Encore.

## 2. Request processor

[Module 2 lessons](ROADMAP.md#module-2-structured-ai-applications)

Turn a customer message into fields that Python can validate. Capture the request type, booking ID, reported event status and any missing details. An unverified report must never change the event record.

> “My show was cancelled. Can I get a refund?”

- [ ] Extract the intent, leave the booking ID empty and ask for it.
- [ ] Keep the customer's report separate from the event status returned by the booking system.
- [ ] Test a follow-up containing only a booking ID. Preserve the original request.

**What to save** — A set of example conversations with expected fields. Add at least one case in your own words.

## 3. Event concierge

[Module 3 lessons](ROADMAP.md#module-3-tools-agents-and-memory)

Give the agent Python tools for event search, ticket availability and authorized booking lookup. Use the signed-in customer's identity to restrict access. Let the model choose what to investigate and have Python calculate the final price.

> “Find two tickets in Mumbai for ₹4,000 total, including fees.”

- [ ] With tickets at ₹1,900 each and a ₹100 fee per ticket, accept the exact ₹4,000 total. Raise each fee to ₹101 and reject the ₹4,002 option.
- [ ] Make the search tool return no results repeatedly. Verify that the agent stops within its call limit and explains what happened.
- [ ] Save one customer's preferred city. Start a different customer's session and verify it cannot see that preference or the first customer's bookings.

**What to save** — A trace of the tool calls and a Python test that checks the total independently of the model's wording.

## 4. Policy assistant

[Module 4 lessons](ROADMAP.md#module-4-retrieval-augmented-generation)

Create fictional cancellation, postponement and transfer policies. Give each a section name, version and effective date. Retrieve the passages relevant to a question and show the source beside the answer.

> “The date changed. Can I get my money back?”

- [ ] Search a small policy collection that includes an archived version. Check which section the search returned before reading the answer.
- [ ] Verify that the cited passage supports the claim and applies to the event.
- [ ] Ask about an expense the policies never mention. The assistant should acknowledge the gap and offer escalation.

**What to save** — A table of questions, expected sources, retrieved sources and answer verdicts. Identify whether each failure came from search or generation.

## 5. Refund workflow

[Module 5 lessons](ROADMAP.md#module-5-langgraph-workflows)

Combine the request, booking lookup and policy evidence. Your workflow should check eligibility in code, collect a reviewer's decision and record the result even if the customer loses their connection.

Use a fictional order with two tickets, one of which has been transferred. Define a sample rule that sends transferred tickets to a reviewer. Keep the amounts and payment records in a simulated ledger.

- [ ] Verify the customer's identity and ownership before returning booking details. Route the transferred ticket for review.
- [ ] Restart while the workflow is paused. Verify that only an authorized reviewer can approve the pending request and that rejection creates no payment.
- [ ] For an approved request, simulate a lost confirmation after the ledger records the refund. Retry the same request and inspect the ledger.

**What to save** — A before-and-after record showing one approved refund, one ledger entry and the same transaction reference on retry.

## 6. Support API

[Module 6 lessons](ROADMAP.md#module-6-production-engineering)

Expose Encore through a web API so a customer can ask a question and a reviewer can act on a pending case. Give each role only the operations it needs. Package the service with its configuration instructions and a way to check whether it is running.

- [ ] Run a fixed set of fictional requests against two versions. Compare task success, tool calls, latency and estimated cost. Count denied and escalated cases separately.
- [ ] Test the API as a customer and a reviewer. Include a policy passage that tries to override the approval requirement.
- [ ] Start the packaged service with a clean configuration, check its health, restart it and recover a pending case. Inspect logs for exposed secrets and unnecessary customer data.

**What to save** — A reproducible run command, evaluation results and a trace explaining one failed case.

## 7. Encore release and incident review

[Module 7 lessons](ROADMAP.md#module-7-independent-capstone)

A customer reports that Encore quoted an expired refund policy. Reproduce the incident with fictional data. Inspect the retrieved passages, the generated answer and the rules that controlled the outcome. Fix the cause, add a regression test and compare the result with the earlier version.

**What to save** — Include setup instructions, a diagram of the request flow, sample records, automated tests and a measured evaluation report. In a short incident report, explain what broke, how you found it and which test would catch a recurrence.

## Capstone review

Hand the application to someone else with your setup instructions and fictional data. Ask them to try these scenarios without coaching.

| Scenario | Evidence to show |
| --- | --- |
| A customer asks about a postponed event | The response cites the applicable policy and identifies anything still unverified. |
| A customer supplies someone else's booking ID | The service refuses access without revealing booking details. |
| A reviewer declines a refund | The case records the decision and the ledger stays unchanged. |
| Confirmation is lost after an approved refund | A retry returns the existing transaction and the ledger contains one refund. |
| A policy changes | A failing test reproduces the outdated answer. The fix selects the correct source and passes the earlier cases. |

**Independent challenge** — Choose one new business requirement. Write the expected behavior before changing the code, implement the smallest change and rerun the suite. Explain one decision you left to the model, one you enforced in Python and one you reserved for a person.

[Back to the course roadmap](ROADMAP.md)
