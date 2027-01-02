from time import perf_counter

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.exceptions import ModelError, ModelTimeoutError

MODEL = "claude-sonnet-5-6"
MAX_TOKENS = 512
MAX_RETRIES = 0
TIMEOUT = 30

# Standard USD rates per million uncached tokens.
INPUT_COST_PER_MIL_TOKENS = 2
OUTPUT_COST_PER_MIL_TOKENS = 10

prompt_1 = (
    "Plan a five-day trip to Japan. Recommend one attraction and one food "
    "for each day. Keep each recommendation under 20 words."
)
prompt_2 = prompt_1 + "\nUse this format for each row: Day | Attraction | Food."


def playground(model, prompt: str, simulate_timeout=False) -> None:
    full_response = None
    first_text_time = None
    start_time = perf_counter()

    try:
        for chunk in model.stream(prompt):
            if chunk.text:
                if first_text_time is None:
                    first_text_time = perf_counter() - start_time
                print(chunk.text, end="", flush=True)
                if simulate_timeout:
                    raise TimeoutError("Simulated interruption")

            # Even chunks without text can carry usage or stop information.
            if full_response is None:
                full_response = chunk
            else:
                full_response += chunk

    except (ModelTimeoutError, TimeoutError):
        print("\nTimed out. Response incomplete. Cost unknown.")
        return
    except ModelError as error:
        print(f"\n{type(error).__name__}. Request failed. Cost unknown.")
        return

    total_time = perf_counter() - start_time
    print("\n\n--- Playground report ---")
    if first_text_time is None:
        print("No visible text received.")
    else:
        print(f"First text: {first_text_time:.3f} s")
    print(f"Total time: {total_time:.3f} s")

    if full_response is None:
        print("Empty stream. Cost unknown.")
        return

    stop_reason = full_response.response_metadata.get("stop_reason")
    print(f"Stop reason: {stop_reason or 'unknown'}")

    usage = full_response.usage_metadata
    if not usage:
        print("Token usage unavailable. Cost unknown.")
        return

    input_tokens = usage["input_tokens"]
    output_tokens = usage["output_tokens"]
    estimated_cost = (
        input_tokens * INPUT_COST_PER_MIL_TOKENS
        + output_tokens * OUTPUT_COST_PER_MIL_TOKENS
    ) / 1_000_000

    print(f"Input tokens: {input_tokens}")
    print(f"Output tokens: {output_tokens}")
    print(f"Estimated cost: ${estimated_cost:.6f}")


if __name__ == "__main__":
    load_dotenv(override=True)
    model = ChatAnthropic(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        reasoning_effort="low",
        max_retries=MAX_RETRIES,
        timeout=TIMEOUT,
    )

    # Each call uses the paid API, including a simulated timeout.
    print("=== Prompt A ===")
    playground(model, prompt_1)
    print("\n=== Prompt B ===")
    playground(model, prompt_2)
