[Course roadmap](../../../ROADMAP.md) · Module 1 · Understanding LLMs

# Lesson 1.1 — How does an LLM actually work?

Imagine I give you an incomplete sentence.

> The capital of India is ______.

You probably thought of **New Delhi**. Now try this one.

> I went to the restaurant and ordered a ______.

What came to mind? A pizza? A burger? Ask three friends and you might get three different answers.

That difference gives us a way to explore how a **large language model (LLM)** generates text. By the end of this lesson, you'll be able to explain why the same prompt can produce different answers, estimate the cost of a request and work out why a chatbot might forget your name.

**What you'll need** — A few minutes and a calculator. The optional Python example runs without an API key or extra packages.

## 1. How does the model choose what comes next?

Let's go back to the restaurant. Imagine we could pause the model just before it completes the sentence and inspect its predictions.

| Possible continuation | Illustrative probability |
|---|---:|
| Pizza | 40% |
| Burger | 25% |
| Sandwich | 20% |
| Coffee | 10% |
| Other possibilities combined | 5% |

Pizza has the highest individual probability. Yet if we sample from this distribution, there's a **60% chance of getting something else**.

The model works with pieces of text called **tokens**. We've used whole words here to keep the example simple. At each step, the model assigns probabilities to possible next tokens. A selection rule, called a decoding strategy, chooses one. The selected token becomes part of the input for the next step.

Here's a simplified trace, with one word or punctuation mark added at a time.

```text
Start    I love
    1    I love learning
    2    I love learning about
    3    I love learning about artificial
    4    I love learning about artificial intelligence
    5    I love learning about artificial intelligence.
```

This is called **autoregressive generation**. Each new prediction depends on what came before it.

### Where do those probabilities come from?

During training, the model makes predictions across many examples. A training algorithm measures the errors and adjusts numerical parameters called **weights** to improve future predictions.

Many modern LLMs use a **Transformer** architecture. One of its mechanisms, **attention**, lets the model weigh relationships among tokens. Think about how the word “ordered” changes meaning when you replace “restaurant” with “courtroom.”

For a closer look at attention and prediction, see [Google's illustrated introduction to LLMs](https://developers.google.com/machine-learning/crash-course/llm/transformers).

**Why this matters for agents** — A model can generate a plausible stock price using patterns it learned during training. To report a live price reliably, an application needs a current source, such as a market data tool.

## 2. What exactly is a token?

Read this sentence aloud.

> I am learning LangChain!

You can count four words. A tokenizer, the component that splits text into pieces the model can process, might divide it like this.

```text
[I][ am][ learning][ Lang][Chain][!]
```

Notice the spaces inside some brackets. A token can include whitespace, part of a word or punctuation. This split is illustrative. Different models may tokenize the same sentence differently.

### Why should you care about tokens?

They affect **cost, speed and how much information fits in a request**. Let's start with cost.

Imagine a provider charges these hypothetical rates.

| Token type | Price per million tokens |
|---|---:|
| Input | $3 |
| Output | $15 |

The question, conversation history, tool descriptions and results you send all contribute to input usage. The text the model generates contributes to output usage.

Suppose your application sends 10,000 input tokens and generates 2,000 output tokens.

```text
Input    10,000 ×  $3 / 1,000,000 = $0.03
Output    2,000 × $15 / 1,000,000 = $0.03
                                    -----
Total per call                      $0.06
```

The output is one fifth the size of the input. Did you expect them to cost the same?

Now imagine an agent makes 100 calls of that size to finish one task. At these rates, the task costs **$6**. Generating more output tokens also generally takes more time.

**Try it yourself.** Keep the input fixed and double the output to 4,000 tokens. Predict the cost of 100 calls before you calculate it.

<details>
<summary>Check your calculation</summary>

Input still costs $0.03 per call. Output now costs $0.06. Together that's $0.09 per call, or **$9 for 100 calls**.

</details>

## 3. What does temperature change?

Imagine asking an LLM to suggest a name for your AI startup. You might welcome a surprise like “Quantum Mango.” When extracting an invoice amount, you'd probably prefer a consistent result.

**Temperature** adjusts how concentrated the next-token probabilities are before sampling. Let's revisit the restaurant example. For this illustration, imagine only four choices are available.

```text
Lower temperature

Pizza      ████████████████████  80%
Burger     ███                   12%
Sandwich   █                      5%
Coffee     █                      3%

Higher temperature

Pizza      █████████             35%
Burger     ███████               28%
Sandwich   ██████                22%
Coffee     ████                  15%
```

The bars are approximate sketches. At the lower temperature, pizza dominates. At the higher temperature, the less likely options get more chances.

| Task | Starting preference, when supported |
|---|---|
| Extract invoice amounts or generate SQL | Lower temperature |
| Answer customer questions | Low to moderate temperature |
| Brainstorm names or write fiction | Higher temperature |

**Consistency doesn't guarantee accuracy.** Imagine an invoice shows a subtotal of ₹900 and a total of ₹1,062. A model could consistently return ₹900 for the amount due. You still need to check which field it extracted.

Even a temperature of zero doesn't guarantee identical responses. Some models restrict temperature settings. Check [LangChain's model guide](https://docs.langchain.com/oss/python/langchain/models) and your provider's supported parameters before experimenting.

## 4. What is a context window?

Imagine sitting an open-book exam. You have a library full of books, but only a small desk. Which pages would you keep within reach? How much space would you leave for your answer?

The **context window** is the model's working space for a request. Let's imagine a model with a shared limit of 100,000 tokens for input and output.

```text
┌──────────────────────────────────┐
│ Context window    100,000 tokens │
│                                  │
│ System instructions        2,000 │
│ Conversation history      30,000 │
│ Available tool definitions 5,000 │
│ Retrieved documents       50,000 │
│ Current question           1,000 │
│                           ------ │
│ Input used                88,000 │
│ Space remaining           12,000 │
└──────────────────────────────────┘
```

Could the model generate a 12,000-token answer? Only if its separate output limit also allows it.

Now imagine a research agent reading 100 websites. Every page it brings back competes for space with the question, earlier findings and the answer.

You could summarize older messages, store full pages outside the conversation or retrieve just the paragraphs relevant to the question. These choices reduce **context usage**. The size of the desk stays the same.

## 5. Does an LLM remember you?

Imagine sending two independent requests to a model with no stored conversation state.

```text
Request 1
You     My name is Shubham.
Model   Nice to meet you, Shubham!

Request 2
You     What is my name?
Model   I don't know your name yet.
```

The second answer might feel surprising. What information did the model actually receive on that second call?

If the application sent only “What is my name?”, the model had no evidence of the answer. We call this kind of request **stateless**.

### A small experiment you can run locally

Open a Python interpreter with `python3` and paste the following example. You're going to inspect the messages an application could send. No model call is needed.

```python
messages = [
    {"role": "user", "content": "My name is Shubham."},
    {"role": "assistant", "content": "Nice to meet you, Shubham!"},
    {"role": "user", "content": "What is my name?"},
]

print(messages[-1:])
print(messages)
```

- `messages` is a list that preserves the order of the conversation.
- Each dictionary has a `role` identifying the speaker and `content` containing the words they supplied.
- `messages[-1:]` selects just the last entry, keeping it in a list.
- `print` shows what each version of the request would contain.

The first line of output contains only the question. The second contains the entire exchange. With that history, the model has enough information to answer “Shubham.”

**Try changing one thing.** Remove the first message. Can the model still find the name? Read the assistant's greeting carefully. This is why removing one message may leave the same information elsewhere in the conversation.

An application can send earlier messages again, use a provider's conversation state or retrieve relevant details from storage. We'll explore how LangChain represents these inputs in the [messages guide](https://docs.langchain.com/oss/python/langchain/messages) and [Python messages reference](https://reference.langchain.com/python/langchain-core/messages).

## 6. How does everything connect?

Follow one question through an AI application. Imagine asking for a live stock price again.

```text
User question
      ↓
Prepare context ← relevant history
      ↓
Tokenize input
      ↓
Generate response with the LLM
      │
      ├── Final answer → Show the user
      │
      └── Tool request
                ↓
          Application runs tool
                ↓
          Add result to context
                ↓
          Return to the model
```

The model can request a price lookup. The application runs the tool and supplies the result. The next model call can then use that result to answer the question.

Here's the mental model to carry forward. **The model generates from the context it receives. The application decides what goes into that context and which actions it can execute.**

## 7. What we'll build in Module 1

Our **LLM Playground** will let you send a prompt from Python, change instructions, inspect token usage, measure response time and estimate cost. You'll also try the name experiment with a real model and compare the two responses.

## Quick knowledge check

1. Why can't a standalone model reliably tell you today's live stock price, even after training on enormous amounts of data?
2. You're extracting invoice amounts from PDFs. Which temperature setting would you prefer, and what could still go wrong?
3. You tell a model your name, then ask for it in an independent request. What would the application need to supply for a reliable answer?
4. A model has a 100,000-token context window. You're already using 90,000 tokens. Can you add a 20,000-token document directly? How would you make room for the relevant information and an answer?

**Up next** — In [Lesson 1.2](../02-first-llm-call/README.md), we'll follow one message from Python through LangChain to Claude and back.

[Back to the 15-module roadmap](../../../ROADMAP.md)
