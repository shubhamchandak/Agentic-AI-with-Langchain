[Course roadmap](../../../ROADMAP.md) · Module 1 · Understanding LLMs · [Previous lesson](../05-streaming/README.md)

# Lesson 1.6 — What happens when your AI application stops responding?

Imagine you've built a travel assistant. Everything works perfectly during development.

You launch it publicly, and within a few hours, users start reporting problems.

> "I've been waiting for a minute and nothing has happened."

> "It worked yesterday, but today I'm getting an error."

> "It stopped halfway through my itinerary."

Your code hasn't changed. So what went wrong?

An LLM call depends on several things outside your control, including network connectivity, provider availability and rate limits.

In this lesson, you'll learn how to handle these failures gracefully using **timeouts, retries and exception handling.**

These concepts apply across model providers. We'll continue using Claude with LangChain for our examples.

## 1. Should you always try again?

Imagine you're calling a friend.

**Scenario A** — Their phone is busy.

You wait a few seconds and call again.

**Scenario B** — You've dialled an invalid number.

Would calling the same number five more times help?

Probably not.

The same principle applies to LLM calls. Some failures are temporary, while others require you to fix something.

| Error | What happened? | Retry? |
|---|---|---|
| 400 — Bad Request | Invalid request or parameters | ❌ No |
| 401 — Authentication Error | Invalid API key | ❌ No |
| 429 — Rate Limit | Too many requests | ✅ After waiting |
| 500 — Server Error | Provider encountered a problem | ✅ Yes |
| 503 — Service Unavailable | Service temporarily unavailable | ✅ Yes |
| Timeout | The request exceeded a waiting limit | ✅ Usually |

Temporary failures are commonly called **transient errors**.

Knowing which errors are worth retrying is the first step towards building reliable AI applications.

## 2. How long should your application wait?

Consider our familiar model call.

```python
response = model.invoke(prompt)
```

What happens if the provider becomes unresponsive?

Your application could spend a considerable amount of time waiting. Meanwhile, your user is staring at a loading indicator.

We can control this using a **timeout**.

```python
model = ChatAnthropic(
    model="claude-sonnet-5-6",
    timeout=10
)
```

The timeout is expressed in seconds.

If a network operation exceeds its configured waiting limit, the client can raise a timeout error.

```text
Request sent
     │
     ├── Response received → Continue
     │
     └── Waiting limit exceeded → Timeout
```

There's an important distinction here.

**`timeout=10` doesn't guarantee that your entire application will finish within 10 seconds.**

Network operations have their own waiting limits, and retries can extend the total time.

For streaming, a response can also continue for longer than 10 seconds if data keeps arriving within the applicable timeout.

## 3. What if the failure is temporary?

Suppose the provider is temporarily unavailable when we send our request.

A second attempt might succeed.

LangChain's Claude integration lets us configure this directly.

```python
model = ChatAnthropic(
    model="claude-sonnet-5-6",
    timeout=10,
    max_retries=2
)
```

Before reading further, take a guess.

**With `max_retries=2`, how many times can the model request be attempted?**

```text
Attempt 1    ❌ Server unavailable
     │
     ↓ Wait
Attempt 2    ❌ Server unavailable
     │
     ↓ Wait
Attempt 3    ✅ Success
```

Three attempts.

```text
Total possible attempts
= Initial request + Maximum retries
= 1 + 2
= 3
```

If the first attempt succeeds, no retries are needed.

The underlying Anthropic SDK also introduces delays between retries for eligible failures. These delays generally increase with successive attempts, a technique called **exponential backoff**.

Why introduce a delay?

Imagine thousands of applications hitting an overloaded server and immediately retrying every failed request. They'd make the situation worse.

[Anthropic Python SDK — Retries and timeouts](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python)

## 4. What happens when all retries fail?

Retries improve our chances of success, but they cannot guarantee it.

Eventually, we need to decide what our application should do when a request fails.

Would you want your user to see this?

```text
Traceback (most recent call last):
...
AnthropicTimeoutError: Request timed out.
```

Or something like this?

```text
We couldn't generate your itinerary.
Please try again in a moment.
```

This is where Python's `try` and `except` become useful.

```python
try:
    response = model.invoke(prompt)
    print(response.text)

except ModelTimeoutError:
    print("The request took too long. Please try again.")
```

LangChain provides common exception classes that help us handle failures across supported model integrations.

This also means we can respond differently depending on what went wrong.

## 5. Practice lab — Build a more reliable travel assistant

Open [labs/1.6.py](../../../labs/1.6.py) using the environment configured in [Lesson 1.2](../02-first-llm-call/README.md).

We'll bring together everything we've discussed so far.

```python
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.exceptions import (
    ModelAuthenticationError,
    ModelRateLimitError,
    ModelTimeoutError,
    ModelConnectionError,
    ModelAPIError,
)

load_dotenv(override=True)

model = ChatAnthropic(
    model="claude-sonnet-5-6",
    max_tokens=512,
    reasoning_effort="low",
    timeout=10,
    max_retries=2
)

prompt = """
Plan a five-day trip to Japan.
Keep it under 200 words.
"""

try:
    response = model.invoke(prompt)
    print(response.text)

except ModelAuthenticationError:
    print("Authentication failed. Check your API key.")

except ModelRateLimitError:
    print("Too many requests. Please try again later.")

except ModelTimeoutError:
    print("The request took too long. Please try again.")

except ModelConnectionError:
    print("Unable to connect to the model provider.")

except ModelAPIError:
    print("The model service is temporarily unavailable.")
```

The new imports represent different categories of model failures.

Notice that we haven't written a retry loop ourselves. The model integration handles eligible retries before raising an exception to our application.

A live request incurs API charges. Retries may also incur additional costs if the provider processes multiple attempts.

Run the program.

```bash
uv run labs/1.6.py
```

### Experiment 1 — Simulate a timeout for free

Find this line inside the `try` block.

```python
response = model.invoke(prompt)
```

Replace it with the following line, keeping the same indentation.

```python
raise ModelTimeoutError("Simulated timeout")
```

Run the program again. You should see this message.

```text
The request took too long. Please try again.
```

You've just tested your application's error handling without making an API call.

This simulates the final exception after retries have been exhausted.

### Experiment 2 — Test a real timeout

Restore the original model call and change these two parameters.

```python
timeout=0.001,
max_retries=0
```

You've given the network operation just one millisecond and disabled retries.

Run the program again.

You're very likely to encounter a timeout. This is a live experiment, so normal API charges may apply.

Restore the original settings afterward.

## 6. What if streaming fails halfway through?

Remember our streaming example from Lesson 1.5?

Imagine the user has already received this much of their itinerary.

```text
Day 1 — Explore Tokyo
Day 2 — Visit Mount Fuji
Day 3 — Discover...
```

Suddenly, the connection drops.

What would happen if we blindly restarted the request and continued appending the new response?

```text
Day 1 — Explore Tokyo
Day 2 — Visit Mount Fuji
Day 3 — Discover...
Day 1 — Explore Tokyo
Day 2 — Visit Mount Fuji
...
```

We could end up displaying duplicate or inconsistent information.

A safer approach is to preserve the partial response, mark it as incomplete and give the user an option to regenerate it.

This becomes even more important when building agents.

Imagine an agent booking a flight. The booking succeeds, but the connection drops before the confirmation reaches your application.

Should the agent immediately book another flight?

**A timeout tells you that you didn't receive a response in time. It doesn't tell you whether the operation succeeded.**

Keep this distinction in mind. We'll revisit it when we start building agents that perform real-world actions.

## The mental model

```text
             Send request
                   │
              Successful?
              /         \
            Yes          No
             │            │
          Return      Retryable?
          response     /      \
                     Yes       No
                      │         │
                Retries left?   │
                  /      \      │
                Yes       No    │
                 │         │    │
             Wait and      ↓    ↓
             try again   Handle error
```

| Mechanism | Question it answers |
|---|---|
| Timeout | How long should I wait? |
| Retry | Should I try again? |
| Exception handling | What should I do if it fails? |

## Knowledge check

Try answering these before checking the answer key.

1. You configure `max_retries=3`. The provider continuously returns a retryable server error. How many total attempts can be made?
2. Your application receives a `401 Authentication Error`. Would increasing `max_retries` from 2 to 10 help? Why?
3. You configure `timeout=10` and `max_retries=2`. Can you guarantee that your application will finish within 10 seconds? What factors could increase the total waiting time?
4. Why is introducing a delay between retries preferable to immediately retrying a failed request?
5. Your chatbot loses its connection halfway through streaming a response. What problem could arise if you automatically restart the request and append the new output to the existing text?
6. An AI shopping agent places an order but encounters a timeout before receiving confirmation. Should it automatically place the order again? How would you handle this situation?

---

**Up next — Lesson 1.7** — We'll bring everything we've learned together and build our first mini-project, the **LLM Playground**, with configurable model parameters, streaming, token usage, cost estimation, latency measurements and error handling.

**References and verification**

- [LangChain — Model parameters](https://docs.langchain.com/oss/python/langchain/models)
- [LangChain — ChatAnthropic reference](https://reference.langchain.com/python/langchain-anthropic/langchain_anthropic/chat_models/ChatAnthropic)
- [LangChain — ModelTimeoutError](https://reference.langchain.com/python/langchain-core/exceptions/ModelTimeoutError)
- [Anthropic — API errors](https://platform.claude.com/docs/en/api/errors)
- [Anthropic Python SDK — Retries and timeouts](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python)

Verified on December 31, 2026, using Python 3.14.3, `langchain-core` 1.9.7, `langchain-anthropic` 1.9.3 and `anthropic` 2.25.0.

Simulated 401, 429, 503 and timeout failures confirmed the retry behaviour described above. No live API calls were required for verification.

---

## Answer key

<details>
<summary>Click to reveal the answers</summary>

**1. Four attempts.** One initial request plus three retries.

**2. No.** An invalid API key will remain invalid regardless of how many times you retry. The credentials need to be corrected.

**3. No.** Each attempt may encounter its own network waiting limits. Multiple attempts and delays between retries can increase the total duration. Three attempts that each spend 10 seconds waiting would already take 30 seconds before accounting for retry delays and other overhead.

**4.** Waiting gives the provider time to recover and reduces additional pressure on an overloaded service. Increasing the delay between successive retries can improve reliability.

**5.** Restarting the request could produce duplicate text or a different continuation. Preserve the partial output, indicate that it's incomplete and offer regeneration.

**6.** Check whether the original order was successfully placed before attempting another purchase. If the service supports an idempotency key, reuse the same key so that repeated attempts represent the same intended order and prevent duplicate purchases.

</details>
