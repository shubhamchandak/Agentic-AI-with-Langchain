[Course roadmap](../../../ROADMAP.md) · Module 1 · Understanding LLMs

# Lesson 1.3 — How much control do we have over an LLM's responses?

Imagine you're building two applications.

The first is a banking application that extracts transaction details from invoices.

The second is a creative writing application that suggests names for a new coffee shop.

Would you want the language model to behave the same way in both applications?

Probably not.

For the banking application, you'd prefer predictable and consistent responses. For the coffee shop, you'd probably appreciate some creativity and variety.

Now imagine you're using the exact same model for both.

How do you influence its behaviour?

In [Lesson 1.2](../02-first-llm-call/README.md), we learned how to communicate with an LLM. Today, we'll explore some of the controls available to us when making that call.

By the end of this lesson, you'll understand how to influence response variability, control output length and configure how much effort a model spends on a task.

**What you'll need** — The Python environment and API credentials from Lesson 1.2. We'll continue using Claude, although the concepts apply across model providers. Individual parameter support varies by model.

## 1. What are model parameters?

Let's revisit the code from our previous lesson.

```python
model = ChatAnthropic(
    model="claude-sonnet-5-6"
)
```

We've told LangChain which model to use.

But we haven't specified anything about how we want the model to generate its response. We've left those decisions to the default settings.

What if we could configure some of them ourselves?

```text
          Model configuration
        ┌──────────────────────┐
        │ Which model?         │
        │ How much variation?  │
        │ How long an answer?  │
        │ How much reasoning?  │
        └──────────┬───────────┘
                   │
                   ▼
Prompt ─────────► LLM ─────────► Response
```

These settings are commonly called **inference parameters** or generation parameters.

You might remember that we also discussed parameters in [Lesson 1.1](../01-understanding-llms/README.md), when we talked about how models learn.

There's an important distinction.

| Training parameters | Inference parameters |
|---|---|
| Learned during training | Configured when making a request |
| Determine what the model has learned | Influence how it generates a response |
| Examples include neural network weights | Examples include temperature and output limits |

When we change inference parameters, the underlying model remains the same.

We're influencing how it uses what it has already learned.

## 2. Temperature — How predictable should the response be?

Let's return to our favourite restaurant from Lesson 1.1.

> I went to the restaurant and ordered a ______.

Suppose the model produces the following probabilities for the next word.

| Possible continuation | Probability |
|---|---:|
| Pizza | 50% |
| Burger | 25% |
| Sandwich | 15% |
| Salad | 10% |

If we ask the model to complete this sentence ten times, should we expect pizza every time?

That depends partly on how the next token is selected.

One way to influence that selection is through **temperature**.

### What happens when we lower the temperature?

Lowering the temperature makes higher-probability tokens even more likely to be selected.

Here's an illustrative comparison using the same underlying predictions.

```text
Temperature = 1.0

Pizza       ██████████      50%
Burger      █████           25%
Sandwich    ███             15%
Salad       ██              10%

Temperature = 0.5

Pizza       ██████████████  72.5%
Burger      ████            18.1%
Sandwich    █                6.5%
Salad       █                2.9%
```

Notice how pizza becomes considerably more likely.

The model hasn't suddenly learned that people prefer pizza. We've changed the distribution used to select the next token.

### What happens when we increase the temperature?

Higher temperatures flatten the probability distribution, giving less likely tokens a greater chance of being selected.

```text
Temperature = 2.0

Pizza       ███████   37.0%
Burger      █████     26.2%
Sandwich    ████      20.3%
Salad       ███       16.5%
```

These numbers are mathematical illustrations. The temperature range available through an API depends on the provider.

Now imagine this happening for every token in a response containing hundreds of tokens.

Small differences early in generation can lead to very different answers.

### How would this affect a real application?

Suppose we use the following prompt.

> Suggest a name for a coffee shop located near the mountains.

Here are some illustrative responses across repeated calls.

| Attempt | Low temperature | High temperature |
|---|---|---|
| 1 | Mountain Brew | Cloud Nine Coffee |
| 2 | Mountain Brew | The Wandering Bean |
| 3 | Alpine Brew | Espresso Altitude |
| 4 | Mountain Brew | Peaks & Perks |
| 5 | Mountain Brew | The Caffeinated Yeti |

The higher-temperature responses exhibit more variety.

Whether that's desirable depends on what you're building.

| Application | Typical preference |
|---|---|
| Invoice extraction | Lower temperature |
| Document classification | Lower temperature |
| Generating product names | Higher temperature |
| Brainstorming ideas | Higher temperature |

These are starting points for experimentation. You'll still need to evaluate the results.

### Does temperature zero guarantee accuracy?

Imagine a model repeatedly answering a multiplication question incorrectly.

Reducing the temperature might make it produce that incorrect answer more consistently.

It doesn't provide the model with new mathematical capabilities.

Even temperature zero doesn't universally guarantee identical responses across repeated API calls.

**Temperature influences variability. It doesn't determine whether an answer is correct.**

## 3. Can we actually configure temperature in Claude?

This is where things get interesting.

You might expect the following code to work.

```python
# Unsupported on Claude Sonnet 5.6
model = ChatAnthropic(
    model="claude-sonnet-5-6",
    temperature=0
)
```

However, Claude Sonnet 5.6 rejects requests containing `temperature`, `top_p` or `top_k`, even when you explicitly supply their former default values.

You can find this documented in [Anthropic's Sonnet 5.6 migration guide](https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide).

So why did we spend time understanding temperature?

Because it's a fundamental concept in language model generation, and you'll encounter it when working with other models and existing AI applications.

It also teaches us something important about LangChain.

```text
        LangChain interface
                 │
       ┌─────────┴─────────┐
       ▼                   ▼
    Model A             Model B
       │                   │
 Temperature ✓       Temperature ✗
 Max tokens  ✓       Max tokens  ✓
 Effort      ✗       Effort      ✓
```

LangChain provides a common interface. Each underlying model determines which capabilities it supports.

Whenever you start working with a new model, check its supported parameters before copying configuration from another example.

See [LangChain's model configuration guide](https://docs.langchain.com/oss/python/langchain/models#parameters-4).

## 4. Top-p and top-k — Which tokens should we even consider?

Temperature changes the probabilities of selecting different tokens.

What if we wanted to remove some possibilities from consideration altogether?

Let's return to our restaurant.

| Token | Probability | Cumulative probability |
|---|---:|---:|
| Pizza | 50% | 50% |
| Burger | 25% | 75% |
| Sandwich | 15% | 90% |
| Salad | 10% | 100% |

### Top-k sampling

Imagine telling the model:

> Only consider your two most likely options.

That's the intuition behind `top_k=2`.

```text
Pizza       50%   ✓
Burger      25%   ✓
Sandwich    15%   ✗
Salad       10%   ✗
```

The model chooses from the remaining candidates after their probabilities are normalized.

### Top-p sampling

Now imagine telling the model:

> Consider the most likely options until their combined probability reaches at least 80%.

That's the intuition behind `top_p=0.8`, also called **nucleus sampling**.

```text
Pizza       50%   Total 50%   ✓
Burger      25%   Total 75%   ✓
Sandwich    15%   Total 90%   ✓
Salad       10%               ✗
```

We needed three candidates to reach our threshold.

For another prompt, a single token might already have a probability greater than 80%.

That's what makes top-p interesting. The number of candidates adapts to the model's predictions.

Here's an easy way to remember the difference.

| Parameter | What it influences |
|---|---|
| Temperature | How sharply probabilities favour likely tokens |
| Top-k | How many candidates remain |
| Top-p | How much probability mass remains |

You don't need to memorize these settings or configure all three together.

Understanding their purpose is enough for now.

Let's move on to something we can experiment with directly using Claude.

## 5. Max tokens — How long should the answer be?

Imagine asking two questions.

> What's the capital of India?

> Explain the history of Delhi over the last 500 years.

Would you expect both answers to require the same number of tokens?

Probably not.

Sometimes a few words are sufficient. Other times, we need several paragraphs.

As application developers, we may want to place an upper limit on how many tokens the model generates.

LangChain's `ChatAnthropic` integration exposes this through `max_tokens`.

```python
model = ChatAnthropic(
    model="claude-sonnet-5-6",
    max_tokens=512
)
```

This gives the model an output budget of up to 512 tokens for a straightforward request.

Here's something to think about.

If you ask the model for the capital of India and set `max_tokens=512`, will it generate 512 tokens?

No. It can finish much earlier.

```text
Maximum available    512 tokens
Actually generated     8 tokens
Unused budget        504 tokens
```

These are illustrative numbers. You pay for the tokens actually consumed under standard usage-based pricing.

**`max_tokens` is an upper limit, not a target length.**

### What happens when the limit is too small?

Suppose you ask for a detailed explanation and give the model a very small output budget.

You might receive something like this.

```text
A large language model is a neural network
trained on large amounts of text to predict
the next token in a sequence. During
```

And then it stops.

The sentence is incomplete because the model exhausted its available output budget.

For an application generating a paragraph, this is inconvenient.

For an application generating structured data, it can break the entire workflow.

```json
{
    "customer_name": "Shubham",
    "order_id": 12345,
    "items": [
```

What happens when Python tries to parse this incomplete JSON?

It fails.

This is one reason an AI application needs to inspect how a response finished before processing it further.

## 6. Reasoning effort — How much work should the model do?

Consider these two questions.

> Translate "Good morning" into French.

> Plan a seven-day European trip for a family of four, considering their budget, travel time, dietary preferences and hotel availability.

The first task is relatively straightforward.

The second requires coordinating multiple pieces of information and evaluating different possibilities.

Should the model spend the same amount of computational effort on both?

Modern reasoning models can allocate additional computation before producing their final answer.

Claude Sonnet 5.6 uses adaptive thinking and supports an **effort** setting that influences how much work it spends on a task.

With our installed LangChain integration, we can configure it like this.

```python
model = ChatAnthropic(
    model="claude-sonnet-5-6",
    reasoning_effort="low"
)
```

Here's an intuitive starting point.

| Effort | Example task |
|---|---|
| `low` | Simple translation or classification |
| `medium` | Summarizing and comparing documents |
| `high` | Investigating a complex programming problem |
| `xhigh` | Difficult multi-step reasoning |
| `max` | Particularly demanding problems |

Higher effort can increase token consumption and response time. It doesn't guarantee a better answer.

Anthropic documents these controls in its [effort guide](https://platform.claude.com/docs/en/build-with-claude/effort).

### How does reasoning effort interact with max tokens?

This is particularly important for our experiment.

On Claude Sonnet 5.6, thinking tokens also count towards the output budget.

Imagine giving the model a budget of 1,000 tokens.

```text
Total output budget                1,000
┌─────────────────────────────────────┐
│ Thinking               │ Answer     │
│ 700 tokens             │ 300 tokens │
└─────────────────────────────────────┘
```

If the model spends most of that budget thinking, very little may remain for the visible answer.

In some cases, you could receive an empty text response because the available budget was exhausted before the final answer was generated.

The numbers above are illustrative. The model determines the actual allocation.

[Claude Sonnet 5.6 specifications](https://platform.claude.com/docs/en/models/sonnet-5-6/overview) · [ChatAnthropic Python reference](https://reference.langchain.com/python/langchain-anthropic/langchain_anthropic/chat_models/ChatAnthropic)

## 7. Let's experiment with a real model

Remember the translation application we built in Lesson 1.2?

Let's make a small change.

Instead of translating a sentence into one language, we'll ask Claude to translate it into ten languages and include a short usage tip for each.

We'll keep everything else identical and change only the output budget.

Before running the experiment, make a prediction.

| Experiment | Max tokens | What do you expect? |
|---|---:|---|
| A | 64 | ? |
| B | 512 | ? |

### Writing the experiment

Create a file called `model_parameters.py`.

```python
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

load_dotenv()

prompt = (
    "Translate 'Good morning' into ten languages. "
    "For each, give the language, translation "
    "and a short usage tip."
)

for limit in [64, 512]:
    model = ChatAnthropic(
        model="claude-sonnet-5-6",
        max_tokens=limit,
        reasoning_effort="low"
    )

    response = model.invoke(prompt)

    print(f"\nMax tokens: {limit}")
    print(response.text)
    print("Stop reason:", response.response_metadata["stop_reason"])
    print("-" * 50)
```

There's only one new piece of response information we're interested in here.

```python
response.response_metadata["stop_reason"]
```

Remember the `AIMessage` object from our previous lesson?

One of the things it contains is information about why the model stopped generating.

Two values we're particularly interested in are:

| Stop reason | Meaning |
|---|---|
| `end_turn` | The model finished its turn naturally |
| `max_tokens` | The model exhausted its output budget |

### How much will this experiment cost?

We're making two API calls.

Using the [standard Sonnet 5.6 pricing](https://platform.claude.com/docs/en/models/sonnet-5-6/overview), the maximum regular output-token cost for these two simple calls is:

```text
Total output budget
= 64 + 512
= 576 tokens

Output cost ceiling
= 576 × $10 / 1,000,000
= $0.00576
```

Input tokens are charged separately at $2 per million tokens.

### Run the experiment

```bash
uv run model_parameters.py
```

Here's an illustrative, abbreviated output.

```text
Max tokens: 64

1. French — Bonjour
   Used throughout the morning and early afternoon.

2. Spanish — Buenos días
   Commonly used until

Stop reason: max_tokens
--------------------------------------------------
```

```text
Max tokens: 512

1. French — Bonjour
   Used throughout the morning and early afternoon.

2. Spanish — Buenos días
   Commonly used until lunchtime.

...

10. Italian — Buongiorno
    A standard greeting during the day.

Stop reason: end_turn
--------------------------------------------------
```

Your actual responses may differ.

Pay particular attention to the stop reason. Even if the answer appears complete at first glance, it's worth checking how generation ended.

If the first response is empty, inspect its stop reason and try increasing the smaller budget to 128 tokens.

## 8. Is limiting tokens the best way to get shorter answers?

Imagine you're building a chatbot for a mobile application.

You want each answer to fit comfortably on a small screen.

Which approach would you choose?

**Approach A**

```python
model = ChatAnthropic(
    model="claude-sonnet-5-6",
    max_tokens=50
)

response = model.invoke(
    "Explain what an LLM is."
)
```

**Approach B**

```python
model = ChatAnthropic(
    model="claude-sonnet-5-6",
    max_tokens=512
)

response = model.invoke(
    "Explain what an LLM is in one short sentence."
)
```

Think about the difference.

In Approach A, we've restricted how much the model can generate.

In Approach B, we've communicated what kind of answer we actually want.

An illustrative comparison might look like this.

```text
Approach A

A large language model is a type of
artificial intelligence system that is
trained on extensive collections of...
```

```text
Approach B

An LLM is an AI model that generates
language by predicting what comes next.
```

Approach B gives the model an opportunity to plan a concise answer.

In practice, you'll often combine both techniques.

- Use the prompt to describe the desired answer.
- Use the output budget to control resource consumption.
- Inspect the response to determine whether generation finished successfully.

This is an important distinction between **prompt engineering** and **model configuration**.

We'll explore prompt engineering properly in Module 2.

## 9. How does everything connect?

Let's bring all the parameters we've discussed together.

| Parameter | Question it helps answer |
|---|---|
| `model` | Which model should handle the task? |
| `temperature` | How much variation should sampling introduce? |
| `top_k` | How many likely token candidates should remain? |
| `top_p` | How much cumulative probability should remain? |
| `max_tokens` | How large should the output budget be? |
| `reasoning_effort` | How much computational effort should the model spend? |

Remember that every model supports its own combination of settings.

Now think about the application we're gradually building.

```text
                User input
                    │
                    ▼
             Prepare prompt
                    │
                    ▼
          Configure the model
          ┌─────────────────┐
          │ Model selection │
          │ Output budget   │
          │ Reasoning effort│
          └─────────────────┘
                    │
                    ▼
              model.invoke()
                    │
                    ▼
                AIMessage
                    │
          ┌─────────┴─────────┐
          ▼                   ▼
    Generated text        Metadata
```

In Lesson 1.1, we understood how a model generates text.

In Lesson 1.2, we learned how to communicate with it.

Today, we've learned how to influence that generation process.

Here's the mental model to carry forward.

**The prompt describes what you want. The model configuration influences how the model generates it. Your application is responsible for checking whether the result meets your requirements.**

## Quick knowledge check

### 1.

You're building an application that extracts invoice numbers from documents.

Would you prefer a higher or lower temperature, assuming your model supports it? Would setting temperature to zero eliminate the need for validation?

### 2.

You configure a model with `max_tokens=1000`. It generates an answer using only 150 output tokens.

How many output tokens are you charged for under standard token-based pricing?

### 3.

Your application receives the following response.

```text
The three main advantages of using LangChain are:

1. A common interface for language models.
2. Integration with external tools.
3. Support for
```

```python
stop_reason = "max_tokens"
```

What happened? How would you fix it?

### 4.

Consider the following token probabilities.

| Token | Probability |
|---|---:|
| A | 40% |
| B | 30% |
| C | 20% |
| D | 10% |

Which tokens remain eligible for selection in each independent case?

- `top_k=2`
- `top_p=0.8`

### 5. Think like an AI engineer

You're building an application that summarizes customer reviews in two sentences.

Would you use a very small `max_tokens` value, explicitly request two sentences in the prompt, or combine both approaches?

Explain your reasoning.

### 6. A slightly trickier one

You've configured a reasoning model with a small output budget and high reasoning effort.

The API request succeeds, you're charged for output tokens, but `response.text` is empty.

What could explain this?

---

**Your hands-on task** — Run the 64-token and 512-token experiment and compare the responses and stop reasons.

**Up next** — In [Lesson 1.4](../04-token-usage/README.md), we'll open up the `AIMessage` object, measure actual token consumption and calculate how much our LLM calls cost.

[Back to the 15-module roadmap](../../../ROADMAP.md)

---

*Technical verification — 30 December 2026. Verified the model configuration and outgoing request parameters with the installed `langchain-anthropic` 1.9.3 integration using simulated provider responses. No paid API requests were made during this verification. Example outputs are illustrative.*
