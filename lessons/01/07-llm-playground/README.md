# Module 1 · Lesson 1.7 · Can you build your own LLM Playground?

[Course roadmap](../../../ROADMAP.md) · [Python lab](../../../labs/1.7.py) · Prerequisites — Lessons 1.1–1.6 and a configured Claude API key.

You're planning a trip to Japan. Would you rather read a few paragraphs or scan a table? Now imagine you're building the travel app. Which version would show up sooner, and which would cost less?

Make a prediction. Then use the Playground to measure both.

## 1. Change one thing

Open the Python lab. Both prompts ask for the same recommendations. The second adds just one formatting instruction.

```python
prompt_1 = (
    "Plan a five-day trip to Japan. Recommend one attraction and one food "
    "for each day. Keep each recommendation under 20 words."
)
prompt_2 = prompt_1 + "\nUse this format for each row: Day | Attraction | Food."
```

That extra line adds input tokens. But if the table helps Claude answer more briefly, you could still spend less overall.

## 2. Watch the answer arrive

The lab calls the same function twice so both prompts use the same model, settings and timer.

```python
playground(model, prompt_1)
playground(model, prompt_2)
```

Here's what one run might look like. The timings are illustrative.

```text
0.0 s   Request sent
0.4 s   Metadata arrives
1.1 s   First words appear
4.8 s   Stream ends
```

You waited 1.1 seconds to see something. Starting the first-text clock at the first chunk would give you a misleading 0.4 seconds.

Inside the loop, the lab records the time once, when text first appears. It prints each piece immediately.

```python
if chunk.text:
    if first_text_time is None:
        first_text_time = perf_counter() - start_time
    print(chunk.text, end="", flush=True)
```

The lab also [combines the chunks](https://docs.langchain.com/oss/python/langchain/models#stream), including those without text. That keeps the usage information you need for the cost estimate.

## 3. Compare the reports

From the project root, run the lab. This makes two paid Claude API requests.

```bash
uv run python labs/1.7.py
```

Read the reports side by side.

| Measurement | Prompt A | Prompt B |
| --- | --- | --- |
| First visible text (s) | | |
| Total time (s) | | |
| Input tokens | | |
| Output tokens | | |
| Estimated cost (USD) | | |
| Stop reason | | |

Did the faster response also start sooner? If the longer prompt cost less, look at the output tokens. At the [Sonnet 5.6 standard rates](https://platform.claude.com/docs/en/models/sonnet-5-6/overview) used in this lab, one output token costs as much as five input tokens.

## 4. Interrupt a response

Temporarily replace both calls and their headings inside the main block with this single call, keeping the indentation.

```python
    playground(model, prompt_1, simulate_timeout=True)
```

Run the same command again. This starts one more paid request. When the first text arrives, the lab simulates a timeout. You should see a partial answer followed by a warning that the cost is unknown. Restore the original calls afterward.

**Measure what the user saw, how long they waited and what the request cost. When a measurement is missing, keep it unknown.**

**[Playground challenge](../../../PROJECTS.md#1-llm-playground)** — Does each itinerary give you one attraction and one specific food for each of the five days? Use completeness, time and cost to explain which prompt you'd choose.

## Knowledge check

Try these before opening the answer key.

1. A uses 100 input and 500 output tokens. B uses 200 input and 200 output tokens. At $2 per million input tokens and $10 per million output tokens, which costs less and by how much?
2. A starts in 1 second and finishes in 10. B starts in 4 seconds and finishes in 7. Which feels more responsive? Which finishes faster?
3. Why combine whole chunks when you already printed the text?
4. Claude stops with `end_turn` but omits a requested food recommendation. Did it fulfill the request?
5. A stream fails halfway through without usage information. Should you record zero cost?
6. You change the model, prompt and output limit together. Can you tell which change reduced cost?

*Tested January 2, 2027 with langchain-core 1.9.7 and langchain-anthropic 1.9.3. Six simulated checks passed. Live timings and costs depend on your run.*

<details>
<summary>Answer key</summary>

1. B saves $0.0028 per request. A costs (100 × $2 + 500 × $10) / 1,000,000 = $0.0052. B costs (200 × $2 + 200 × $10) / 1,000,000 = $0.0024.
2. A feels more responsive because text appears first. B finishes faster at 7 seconds.
3. Whole chunks preserve metadata, including usage that may arrive separately from text.
4. No. A normal stop tells you how generation ended. A requested recommendation is still missing.
5. No. Record the failure and leave cost unknown because processed tokens may still be billable.
6. No. Change one variable at a time to isolate its effect.

</details>
