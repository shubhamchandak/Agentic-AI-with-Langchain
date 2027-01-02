# Course 1 · Project roadmap

[Course home and lesson plan](README.md) · [Start with Lesson 1.1](lessons/01/01-understanding-llms/README.md) · [Future courses](FUTURE_COURSES.md)

Use this page as a build checklist. First get a small example working. Then change one condition and predict what should happen. Save the input, expected behavior and result so you can run the check again after your next change.

The first six lessons are available. The projects below describe what you'll build as the course develops.

## 1. LLM Playground

Review [model behavior](lessons/01/01-understanding-llms/README.md), [your first call](lessons/01/02-first-llm-call/README.md), [output limits](lessons/01/03-model-parameters/README.md), [cost](lessons/01/04-token-usage/README.md), [streaming](lessons/01/05-streaming/README.md) and [error handling](lessons/01/06-error-handling/README.md).

- [ ] Compare two prompts for the same five-day itinerary. Check for one attraction and one food recommendation per day.
- [ ] Record time to first text, total response time, token usage and estimated cost alongside task completion.
- [ ] Simulate a timeout. Show how the Playground distinguishes an incomplete run from a successful response.

**What to save** — A comparison table and a recommendation you can defend. Reuse the same measurement approach when evaluating Encore.

## 2. Request processor

> “My show was cancelled. Can I get a refund?”

- [ ] Extract the intent, leave the booking ID empty and ask for it.
- [ ] Keep the customer's report separate from the event status returned by the booking system.
- [ ] Test a follow-up containing only a booking ID. Preserve the original request.

**What to save** — A set of example conversations with expected fields. Add at least one case in your own words.

## 3. Event concierge

> “Find two tickets in Mumbai for ₹4,000 total, including fees.”

- [ ] With tickets at ₹1,900 each and a ₹100 fee per ticket, accept the exact ₹4,000 total. Raise each fee to ₹101 and reject the ₹4,002 option.
- [ ] Make the search tool return no results repeatedly. Verify that the agent stops within its call limit and explains what happened.
- [ ] Save one customer's preferred city. Start a different customer's session and verify it cannot see that preference or the first customer's bookings.

**What to save** — A trace of the tool calls and a Python test that checks the total independently of the model's wording.

## 4. Policy assistant

> “The date changed. Can I get my money back?”

- [ ] Search a small policy collection that includes an archived version. Check which section the search returned before reading the answer.
- [ ] Verify that the cited passage supports the claim and applies to the event.
- [ ] Ask about an expense the policies never mention. The assistant should acknowledge the gap and offer escalation.

**What to save** — A table of questions, expected sources, retrieved sources and answer verdicts. Identify whether each failure came from search or generation.

## 5. Refund workflow

Use a fictional order with two tickets, one of which has been transferred. Define a sample rule that sends transferred tickets to a reviewer. Keep the amounts and payment records in a simulated ledger.

- [ ] Verify the customer's identity and ownership before returning booking details. Route the transferred ticket for review.
- [ ] Restart while the workflow is paused. Verify that only an authorized reviewer can approve the pending request and that rejection creates no payment.
- [ ] For an approved request, simulate a lost confirmation after the ledger records the refund. Retry the same request and inspect the ledger.

**What to save** — A before-and-after record showing one approved refund, one ledger entry and the same transaction reference on retry.

## 6. Support API

- [ ] Run a fixed set of fictional requests against two versions. Compare task success, tool calls, latency and estimated cost. Count denied and escalated cases separately.
- [ ] Test the API as a customer and a reviewer. Include a policy passage that tries to override the approval requirement.
- [ ] Start the packaged service with a clean configuration, check its health, restart it and recover a pending case. Inspect logs for exposed secrets and unnecessary customer data.

**What to save** — A reproducible run command, evaluation results and a trace explaining one failed case.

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

[Back to the lesson plan](README.md#what-youll-build-next)
