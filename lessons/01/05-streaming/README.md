[Course roadmap](../../../ROADMAP.md) · Module 1 · Understanding LLMs · [Previous lesson](../04-token-usage/README.md)

# Lesson 1.5 — How does ChatGPT start answering before it finishes thinking?

Have you noticed how ChatGPT starts displaying words almost immediately after you ask a question?

The answer keeps growing as you read it.

But if you've been following along with our Python examples, you've probably noticed something different. You run the program, wait for a few seconds, and suddenly the entire response appears.

Why is that?

By the end of this lesson, you'll be able to build the same real-time typing experience into your own application using LangChain.

You can follow along with any model provider that supports streaming. We'll continue using Claude for this tutorial with the setup from [Lesson 1.2](../02-first-llm-call/README.md).

## 1. Would you rather wait?

Imagine you're building an AI travel assistant. A user asks you to do the following.

> Plan a five-day trip to Japan, including places to visit, food recommendations and estimated expenses.

The model takes 10 seconds to generate the complete itinerary.

Consider two experiences.

**Application A**

```text
0s    Thinking...
3s    Thinking...
6s    Thinking...
10s   Here's your complete five-day itinerary...
```

**Application B**

```text
0s    Thinking...
1s    Here's your five-day itinerary...
3s    Day 1 — Explore Tokyo
5s    Day 2 — Visit Mount Fuji
7s    Day 3 — Discover Kyoto
10s   ...estimated total expenses.
```

Which application feels faster?

Probably B. Interestingly, both took exactly 10 seconds in this example.

The difference is **when you started seeing the answer.**

This is the idea behind **streaming**.

## 2. What's happening behind the scenes?

Remember [Lesson 1.1](../01-understanding-llms/README.md)? An LLM generates its response one token at a time.

So why wait for the entire response before displaying anything?

Until now, we've been using `invoke()`.

```text
Model generates
[Here's] [your] [travel] [plan]

                ↓
       Complete response
                ↓
      Here's your travel plan
```

With `stream()`, your application can receive pieces of the response as they become available.

```text
Model              Your application

[Here's]      →    Here's
[ your]       →    Here's your
[ travel]     →    Here's your travel
[ plan]       →    Here's your travel plan
```

Each piece you receive is called a **chunk**.

A chunk can contain part of a word, an entire word, multiple tokens or even metadata without any visible text.

**One chunk doesn't necessarily equal one token.**

[LangChain documentation — Streaming model responses](https://docs.langchain.com/oss/python/langchain/models#stream)

## 3. Let's build it

Here's how we would normally generate our travel itinerary.

```python
response = model.invoke(prompt)
print(response.text)
```

Now let's make one small change.

```python
for chunk in model.stream(prompt):
    print(chunk.text, end="", flush=True)
```

That's it.

While `invoke()` returns a complete `AIMessage`, `stream()` returns an iterator that yields `AIMessageChunk` objects as the response arrives.

Let's understand the three arguments inside `print()`.

| Argument | What it does |
|---|---|
| `chunk.text` | Extracts the text from the current chunk |
| `end=""` | Prevents Python from adding a newline after every chunk |
| `flush=True` | Asks Python to display the text immediately instead of buffering it |

Without `end=""`, your response might look something like this.

```text
Here's
 your
 five
-day
 itinerary
```

Probably not the travel experience you had in mind.

## 4. Practice lab — Stream your first response

Create a file called `labs/1.5.py` or open the [completed lab](../../../labs/1.5.py), which includes the next section's changes.

```python
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

load_dotenv(override=True)

model = ChatAnthropic(
    model="claude-sonnet-5-6",
    max_tokens=512,
    reasoning_effort="low"
)

prompt = """
Plan a five-day trip to Japan.
Include one attraction and one food
recommendation for each day.
Keep it under 200 words.
"""

for chunk in model.stream(prompt):
    print(chunk.text, end="", flush=True)

print()
```

Run it from your project directory. This exercise makes a real API request and incurs token charges.

```bash
uv run labs/1.5.py
```

You should see the itinerary gradually appear in your terminal. The final `print()` moves the cursor to a new line once streaming finishes.

### Try something interesting

Replace the print statement inside the loop with:

```python
print(repr(chunk.text))
```

`repr()` makes spaces, newline characters and empty strings visible.

You might see something like this illustrative output.

```text
''
'Here'
"'s a"
' five-day'
' itinerary'
' for Japan'
':\n\n'
'**Day'
' 1'
```

Notice how the model's response reaches your application in uneven pieces.

## 5. What if we also need the complete response?

Imagine you're building a chatbot.

You want the user to see the answer as it arrives, but you also want to save the complete answer to a database afterward.

Do you need to call the model again?

No. You already have everything you need.

```python
full_response = ""

for chunk in model.stream(prompt):
    print(chunk.text, end="", flush=True)
    full_response += chunk.text

print()
```

As each chunk arrives, you're doing two things.

```text
Incoming chunk
      │
      ├──→ Display it to the user
      │
      └──→ Append it to full_response
```

Once the loop finishes, `full_response` contains the complete visible text.

One model call. Two uses.

Sound familiar from Lesson 1.2?

## 6. Does streaming make the model faster or cheaper?

Let's revisit our travel assistant.

| Metric | `invoke()` | `stream()` |
|---|---:|---:|
| First visible text | 10 seconds | 1 second |
| Complete response | 10 seconds | 10 seconds |
| Input tokens | 100 | 100 |
| Output tokens | 500 | 500 |
| Token cost | Same | Same |

*Illustrative measurements assuming identical token usage and pricing. Actual response times can vary between calls.*

There are two important measurements here.

- **Time to First Token (TTFT)** — How long it takes to receive the first generated token. For a user-facing application, you may also measure the time until the first visible text.
- **Total latency** — How long it takes to receive the complete response.

Streaming improves how responsive your application feels. It doesn't inherently reduce generation time or token costs.

This becomes particularly useful when building agents that perform multiple steps. Eventually, we'll use streaming to show users what's happening while an agent works.

## The mental model

```text
invoke() → Wait → Receive everything

stream() → Receive → Display → Repeat
```

The model is still generating a response. You're simply changing how your application consumes it.

## Knowledge check

Try answering these before reading the answer key.

1. A model takes 15 seconds to generate a response. With streaming, the first visible text arrives after 2 seconds. How much time did streaming save in generating the complete response?
2. Your application receives 100 chunks. Can you conclude that the model generated exactly 100 output tokens?
3. You stream a response and display it in the terminal. You also need to save the complete text to a database. How would you do this without making another API call?
4. What happens if you remove `end=""` from the print statement? What could happen if you remove `flush=True`?
5. You're building two applications. Which approach would you choose for each, and why?
   - **A.** A customer-facing AI chatbot.
   - **B.** A background job that generates product descriptions and stores them in a database.

---

**Up next — [Lesson 1.6](../06-error-handling/README.md)** — What happens when a model call fails halfway through? We'll explore errors, retries and timeouts.

**References and verification**

- [LangChain — Model streaming](https://docs.langchain.com/oss/python/langchain/models#stream)
- [LangChain — BaseChatModel.stream API reference](https://reference.langchain.com/python/langchain-core/language_models/chat_models/BaseChatModel/stream)
- [Anthropic — Available Claude models](https://platform.claude.com/docs/en/models/overview)

Verified against Python 3.14.3, `langchain-core` 1.9.7 and `langchain-anthropic` 1.9.3 on December 31, 2026. Text assembly was tested locally with simulated chunks. The live API exercise remains untested.

---

## Answer key

<details>
<summary>Click to reveal the answers</summary>

**1. Zero seconds of generation time**, assuming the complete response still takes 15 seconds. The user starts reading 15 − 2 = 13 seconds earlier.

**2. No.** A chunk can contain multiple tokens, part of a word or no visible text at all. Use token usage metadata to determine actual token consumption.

**3.** Initialize an empty string and append `chunk.text` to it during each iteration. Save the accumulated string once streaming finishes successfully.

**4.** Removing `end=""` adds a newline after every chunk. Removing `flush=True` allows output buffering, which may delay when the user sees the text.

**5.**

- **A — `stream()`**. Users benefit from seeing the answer as it arrives.
- **B — `invoke()`**. The background job needs the complete description before storing it. Receiving the entire response at once keeps the implementation simple.

Both approaches can accomplish either task. The choice depends on how the application consumes the response.

</details>
