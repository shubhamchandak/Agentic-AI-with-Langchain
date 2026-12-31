[Course roadmap](../../../ROADMAP.md) · Module 1 · Understanding LLMs

# Lesson 1.2 — How do you talk to an LLM using Python?

In [Lesson 1.1](../01-understanding-llms/README.md), we explored what happens inside an LLM when you send it a message.

We learned how it breaks text into tokens, predicts what comes next and generates a response.

But so far, we've been looking at everything from the model's perspective.

Let's switch sides.

What happens when you're the developer building the application that sends that message?

By the end of this lesson, you'll have made your first LLM call using Python and LangChain, understood what comes back and experimented with one of the most important properties of language models.

**A quick note on model providers** — You can follow this series using any LangChain-supported chat model, including models from OpenAI, Anthropic, Google or a local provider such as Ollama. We'll use Claude from Anthropic throughout this tutorial. The underlying concepts remain the same, although installation, configuration and some model capabilities will vary.

**What you'll need** — Basic familiarity with Python, a Python environment and access to your chosen model provider.

## 1. What's happening behind the chat window?

Imagine opening Claude and typing a simple question.

> What's the capital of India?

A moment later, you receive a response.

> The capital of India is New Delhi.

Now imagine you're building your own application. Perhaps a chatbot, a document assistant or a customer support agent.

You want to provide the same experience to your users.

How would you do it?

Let's strip away the chat interface and look at the underlying interaction.

```text
Your application
       │
       │ "What's the capital of India?"
       ▼
      LLM
       │
       │ "The capital of India is New Delhi."
       ▼
Your application
```

At its simplest, your application needs to do three things.

1. Decide which model to use.
2. Send a message to that model.
3. Receive and process its response.

Everything else we build throughout this series will build on this interaction.

So where does LangChain fit into the picture?

## 2. Why are we using LangChain?

Suppose you start building an application using Claude.

A few weeks later, you want to experiment with GPT. Perhaps it's cheaper for your particular use case, or you want to compare the quality of their responses.

Then someone suggests trying Gemini.

Each provider offers its own SDK, with different ways of configuring models, sending messages and accessing responses.

As your application grows, maintaining these differences becomes increasingly inconvenient.

LangChain gives us a common interface for working with language models.

```text
          Your application
                 │
                 ▼
             LangChain
                 │
       ┌─────────┼─────────┐
       ▼         ▼         ▼
    Claude      GPT      Gemini
```

For example, once you've configured your models, you can interact with them using the same method.

```python
claude.invoke("What's the capital of India?")
```

```python
gpt.invoke("What's the capital of India?")
```

```python
gemini.invoke("What's the capital of India?")
```

Notice how little changes between these examples.

This is one of the reasons we'll use LangChain throughout this series. It allows us to focus on how our application works while keeping much of the provider-specific implementation separate.

As we progress, we'll also use LangChain to work with tools, conversation history, structured responses and agents.

For now, we only need its [chat model interface](https://docs.langchain.com/oss/python/langchain/models).

## 3. Let's make our first LLM call

We'll start with something simple.

Imagine you're building a translation application. A user enters a sentence in English, and your application translates it into French.

```text
Input     Good morning
Output    Bonjour
```

Let's build the smallest working version.

### Setting up the environment

We'll use `uv` to manage our Python dependencies throughout this series.

```bash
uv add langchain langchain-anthropic python-dotenv
```

We're installing three packages.

| Package | Purpose |
|---|---|
| `langchain` | The core LangChain framework |
| `langchain-anthropic` | LangChain's integration with Claude |
| `python-dotenv` | Loads environment variables from a `.env` file |

Create a `.env` file in your project directory and add your API key.

```dotenv
ANTHROPIC_API_KEY=your-api-key
```

You can obtain one from the [Anthropic Console](https://platform.claude.com/). Remember to add `.env` to your `.gitignore`.

### Choosing a model

The first decision our application needs to make is which model to communicate with.

```python
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

load_dotenv()

model = ChatAnthropic(
    model="claude-sonnet-5-6"
)
```

`load_dotenv()` makes our API key available to the application. LangChain's Anthropic integration automatically looks for the `ANTHROPIC_API_KEY` environment variable.

`ChatAnthropic` is the class LangChain provides for interacting with Claude. We're creating an instance of it and specifying which Claude model we want to use.

Here's an interesting question.

**Have we made an LLM call yet?**

We haven't.

We've created a Python object that knows how to communicate with Claude. We haven't sent it anything to process.

```text
Model configured     Yes
Messages sent          0
Tokens generated       0
```

This distinction becomes important when we start building applications that make multiple model calls.

### Sending our first message

**A note on cost** — Each successful inference request through the Anthropic API incurs usage charges. Using the [listed Sonnet 5.6 pricing](https://platform.claude.com/docs/en/models/overview), an illustrative request containing 20 input tokens and 5 output tokens would cost $0.00009. We'll measure actual usage in Lesson 1.4.

Let's give the model something to do.

```python
response = model.invoke(
    "Translate 'Good morning' into French. "
    "Reply only with the translation."
)
```

The `invoke()` method sends our input to the model and waits for the response.

In LangChain, this is one of the most common ways you'll interact with a model.

Now let's see what we received.

```python
print(response.text)
```

An example output would be:

```text
Bonjour
```

That's our first LLM call.

### The complete program

Create a file called `first_call.py`.

```python
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

load_dotenv()

model = ChatAnthropic(
    model="claude-sonnet-5-6"
)

response = model.invoke(
    "Translate 'Good morning' into French. "
    "Reply only with the translation."
)

print(response.text)
```

Run it using:

```bash
uv run first_call.py
```

If you encounter an authentication error, check that your API key is valid and that you're loading the environment variables before creating the model object.

## 4. What actually happens when you call `invoke()`?

Let's zoom in on one line from our program.

```python
response = model.invoke("Hello")
```

It looks like an ordinary Python method call.

But quite a lot happens between executing that line and receiving a response.

```text
Python string
    "Hello"
       │
       ▼
LangChain prepares a message
       │
       ▼
Anthropic receives the request
       │
       ▼
Input is converted into tokens
       │
       ▼
Claude generates output tokens
       │
       ▼
Anthropic returns the response
       │
       ▼
LangChain creates an AIMessage
       │
       ▼
Python stores it in response
```

Recognize the middle part?

That's exactly what we explored in Lesson 1.1.

The model still predicts tokens one at a time. We've now connected that process to a Python application.

There's another interesting detail here.

We passed a simple Python string to `invoke()`.

```python
"Hello"
```

Behind the scenes, LangChain prepares a message identifying who supplied that text.

A simplified representation of the message looks like this.

```python
{
    "role": "user",
    "content": "Hello"
}
```

Why does the model need to know who's speaking?

Think about a conversation between two people. If you removed the names of the speakers from the transcript, it might become difficult to understand who asked a question and who answered it.

Language models also benefit from knowing the roles different messages play in a conversation.

We'll explore this in detail in Module 2.

For now, let's look at what comes back.

## 5. What exactly did the model return?

Go back to our translation example.

Instead of printing `response.text`, try printing the response itself.

```python
print(response)
```

You might expect to see:

```text
Bonjour
```

Instead, you'll see something considerably longer.

Here's a simplified, illustrative version.

```text
content='Bonjour'

response_metadata={
    'model': 'claude-sonnet-5-6',
    'stop_reason': 'end_turn'
}

usage_metadata={
    'input_tokens': 20,
    'output_tokens': 5,
    'total_tokens': 25
}

id='...'
```

Where did all this extra information come from?

Let's inspect the type of our response.

```python
print(type(response))
```

```text
<class 'langchain_core.messages.ai.AIMessage'>
```

LangChain represents the model's response using an object called **AIMessage**.

The generated text is one part of that object.

```text
AIMessage
    │
    ├── content
    │     └── Generated content
    │
    ├── response_metadata
    │     └── Model and completion details
    │
    ├── usage_metadata
    │     └── Token consumption
    │
    └── id
          └── Message identifier
```

You can access these pieces individually.

```python
print(response.text)
print(response.content)
print(response.response_metadata)
print(response.usage_metadata)
print(response.id)
```

For a simple text response, `.text` and `.content` may display the same thing. However, `content` can also contain structured blocks, while `.text` extracts the textual portion.

### Why would we need all this information?

Imagine our translation application becomes popular.

We're now translating 100,000 sentences every day.

Suddenly, we have a few questions.

- How much is each translation costing us?
- Which model generated a particular translation?
- Did the model finish generating its answer?
- Are longer sentences significantly more expensive?

The response object gives us information we can use to answer these questions.

Later in the series, we'll discover that an `AIMessage` can contain something even more interesting.

**A request to execute a tool.**

That's one of the building blocks of an AI agent.

You can explore the [ChatAnthropic documentation](https://docs.langchain.com/oss/python/integrations/chat/anthropic) and its [Python API reference](https://reference.langchain.com/python/langchain-anthropic/langchain_anthropic/chat_models/ChatAnthropic) for more details.

## 6. Can the same model object remember a conversation?

Remember the name experiment from Lesson 1.1?

We discussed why an LLM might forget your name between two requests.

Let's try it with a real model.

Keep the model configuration from our earlier example and replace the translation code with the following.

```python
response1 = model.invoke(
    "My name is Mark."
)

print(response1.text)

response2 = model.invoke(
    "What is my name?"
)

print(response2.text)
```

Before running it, make a prediction.

We're using the same Python program, the same API key and even the same `model` object.

Will Claude remember the name?

Here's an illustrative exchange.

```text
You      My name is Mark.
Claude   Nice to meet you, Mark!

You      What is my name?
Claude   I don't know your name yet.
```

That might seem strange.

After all, we haven't restarted the program or created another model object.

Let's inspect what each request actually contains.

```text
First call
┌─────────────────────────────┐
│ My name is Mark.         │
└─────────────────────────────┘
              ↓
            Claude

Second call
┌─────────────────────────────┐
│ What is my name?            │
└─────────────────────────────┘
              ↓
            Claude
```

The second request contains no information about the first.

Our Python program still has access to `response1`, but we never included that information in the second request.

**Reusing a model object doesn't automatically preserve conversation history.**

### Try changing one thing

Let's supply the missing information ourselves.

```python
response2 = model.invoke(
    "My name is Mark. What is my name?"
)

print(response2.text)
```

This time, the model has enough context to answer.

```text
Your name is Mark.
```

We haven't changed the model, trained it or added a memory system.

We've simply changed the information available to it.

This is the same principle we explored in Lesson 1.1, now demonstrated through code.

## 7. A small challenge — Build a translator

Our original program always translates the same sentence into French.

Let's make it slightly more useful.

Imagine you want to run the program and have an interaction like this.

```text
Enter a sentence: How are you?
Translate to: Spanish

Translation: ¿Cómo estás?
```

Try modifying our program to accept two inputs.

```python
sentence = input("Enter a sentence: ")
language = input("Translate to: ")
```

Use those variables to construct your prompt dynamically.

For example:

```python
prompt = (
    f"Translate '{sentence}' into {language}. "
    "Reply only with the translation."
)
```

Now pass that prompt to the model and display the result.

Try translating the same sentence into three different languages.

Then experiment with a slightly more interesting sentence.

> It's raining cats and dogs.

Does the model translate the individual words literally, or does it understand the expression?

What happens if you explicitly ask for a literal translation?

You've just started experimenting with how the wording of a prompt influences the model's behaviour. We'll spend an entire module exploring that.

## 8. How does everything connect?

Let's revisit the three things we wanted our application to do at the beginning of this lesson.

| What we wanted to do | How we did it |
|---|---|
| Choose a model | `ChatAnthropic(...)` |
| Send a message | `model.invoke(prompt)` |
| Read the answer | `response.text` |

We can now express the entire interaction in three lines.

```python
model = ChatAnthropic(model="claude-sonnet-5-6")

response = model.invoke(prompt)

print(response.text)
```

As we progress through this series, the input will become more interesting.

It might contain a conversation, information retrieved from a document, the result of a database query or instructions describing which tools the model can use.

The response might also become more interesting. It could contain a structured result or a request to perform an action.

The fundamental interaction remains familiar.

```text
Prepare input
      ↓
Invoke the model
      ↓
Inspect the response
      ↓
Decide what to do next
```

Here's the mental model to carry forward.

**Your application controls what the model receives, when it runs and what happens with its response.**

That last decision becomes particularly important when we start building agents.

## Quick knowledge check

1. You create a `ChatAnthropic` object and leave your Python program running for an hour without calling `invoke()`. How many inference requests have you made?

2. Consider the following code. How many model calls will you be charged for? Why?

   ```python
   response = model.invoke("Hello")

   print(response.text)
   print(response.text)
   print(response.text)
   ```

3. Your application needs to display an answer to the user while recording token consumption internally. Which two properties of the response would you use?

4. You're building a customer support chatbot. A customer provides their order number in the first message and asks for its delivery status in the second. Why might the model ask for the order number again, even though you're reusing the same model object?

5. Your translation application produces the same incorrect translation five times in a row. Does that consistency make the translation reliable? Think back to Lesson 1.1.

**Up next** — In [Lesson 1.3](../03-model-parameters/README.md), we'll experiment with model parameters. Can we influence how predictable a response is? Can we control how much text a model generates? Let's find out.

[Back to the 15-module roadmap](../../../ROADMAP.md)

---

*Technical verification — 30 December 2026. The core example was tested locally with a simulated provider response using LangChain 1.7.1 and langchain-anthropic 1.9.3. Model availability and pricing were checked against Anthropic's documentation. Example model outputs are illustrative.*
