# Agentic AI with LangChain · Python labs

[Course home](../README.md) · [Lesson roadmap](../ROADMAP.md) · [Project briefs](../PROJECTS.md)

Each file matches its lesson number. Read the lesson, predict the result, then run the command from the repository root. All labs share the same Python environment on `main`.

**First time here?** [Set up Python](#set-up-python) and [connect to Claude](#connect-to-claude). These scripts make live API calls that may incur charges. You can read the lessons and inspect the code without a key.

## Choose a lab

### 1.3 · When does a short answer become an incomplete one?

[Read the lesson](../lessons/01/03-model-parameters/README.md) · [View the code](1.3.py)

```bash
uv run --locked python labs/1.3.py
```

The script makes two calls. Compare the 64-token and 512-token responses. Did each include three translations and a usage tip for every language? Check the stop reasons against your findings.

### 1.4 · How much did that translation cost?

[Read the lesson](../lessons/01/04-token-usage/README.md) · [View the code](1.4.py)

```bash
uv run --locked python labs/1.4.py
```

Use the input and output token counts to reproduce the estimate by hand. The rates in the script are example inputs. Check the rates for your model before using the estimate for budgeting.

### 1.5 · Can you read the answer while it's still arriving?

[Read the lesson](../lessons/01/05-streaming/README.md) · [View the code](1.5.py)

```bash
uv run --locked python labs/1.5.py
```

Watch the itinerary appear in chunks. Find the line that saves the complete response. What would you lose if you removed it but kept printing each chunk?

### 1.6 · What should your app do when a request fails?

[Read the lesson](../lessons/01/06-error-handling/README.md) · [View the code](1.6.py)

```bash
uv run --locked python labs/1.6.py
```

A successful run prints a travel plan. For a predictable failure without an API call, use the simulated timeout experiment in the lesson. Compare the error shown to the user with the one for an invalid key.

### 1.7 · Can you build your own LLM Playground?

[Read the lesson](../lessons/01/07-llm-playground/README.md) · [View the code](1.7.py)

```bash
uv run --locked python labs/1.7.py
```

Compare first text, total time, token usage, estimated cost and stop reason for two prompts. The default run makes two paid requests. The optional timeout exercise also starts a paid request.

## Set up Python

Install [Git](https://git-scm.com/downloads) to download the repository and [uv](https://docs.astral.sh/uv/getting-started/installation/) to manage Python and the project dependencies. This repository uses Python 3.14. Run the following commands in a terminal. If you already have the repository, start with `uv sync --locked` from the folder containing `pyproject.toml`.

```bash
git clone https://github.com/shubhamchandak/Agentic-AI-with-Langchain.git
cd Agentic-AI-with-Langchain
uv sync --locked
uv run --locked python -c "import langchain, langchain_anthropic; print('Setup complete')"
```

If you see `Setup complete`, the packages are ready. This check makes no model request. The repository already lists the dependencies, so you can skip the `uv add` step in Lesson 1.2 when working here.

## Connect to Claude

The sample labs use the Anthropic API. **Live calls send the prompt to Anthropic and may incur charges.** Get an API key from the [Anthropic Console](https://platform.claude.com/) and create a file named `.env` beside `pyproject.toml`. Replace the placeholder with your key.

```dotenv
ANTHROPIC_API_KEY=your-api-key
```

Keep the key private. The repository excludes `.env` from Git. [Lesson 1.2](../lessons/01/02-first-llm-call/README.md) explains how to create your first Python script and inspect the response.

## Follow the code history

From the repository root, list lesson and lab changes in chronological order.

```bash
git log --reverse --oneline -- lessons/ labs/
```

To inspect one exercise, replace `1.3.py` with its filename. This shows the changes without switching branches or modifying your work.

```bash
git log --follow -p -- labs/1.3.py
```

[Back to the lesson roadmap](../ROADMAP.md)
