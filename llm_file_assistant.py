import json

# pyrefly: ignore [missing-import]
from openai import OpenAI

from config import (
    OPENROUTER_API_KEY,
    MODEL,
    BASE_URL,
)

from tool_registry import (
    TOOLS,
    execute_tool,
)

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url=BASE_URL,
)

SYSTEM_PROMPT = """
You are a file assistant.

You can work with resume files using the available tools.

Supported operations:
- Read files
- List files
- Search inside files
- Write files

Use tools whenever the user's request requires
accessing or modifying files.

Do not invent file contents.
Only use information returned by the tools.

When creating summaries, first read the relevant
resume and then use write_file() to save the summary inside the summaries folder (e.g. summaries/candidate_summary.txt).
"""

def run_assistant(user_query: str) -> str:
    """
    Process a user query using the LLM and filesystem tools.
    """

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
        {
            "role": "user",
            "content": user_query,
        },
    ]

    while True:

        # --------------------------------
        # Ask the LLM
        # --------------------------------

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
        )

        message = response.choices[0].message

        # --------------------------------
        # No tool required
        # --------------------------------

        if not message.tool_calls:
            return message.content or ""

        # --------------------------------
        # Store assistant tool request
        # --------------------------------

        messages.append(message)

        # --------------------------------
        # Execute requested tools
        # --------------------------------

        for tool_call in message.tool_calls:

            tool_name = tool_call.function.name

            arguments = tool_call.function.arguments

            print(
                f"\n[Tool Call] {tool_name}"
            )

            print(
                f"[Arguments] {arguments}"
            )

            result = execute_tool(
                tool_name,
                arguments,
            )

            print(
                f"[Tool Result] {result}"
            )

            # ----------------------------
            # Send result back to LLM
            # ----------------------------

            tool_result = json.dumps(
                result,
                ensure_ascii=False,
            )

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": tool_result,
            })


if __name__ == "__main__":

    print("LLM File Assistant")
    print("=" * 50)
    print("Type 'quit' or 'exit' to exit.")

    while True:
        user_query = input("\nYou: ").strip()

        if user_query.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        if not user_query:
            continue

        answer = run_assistant(user_query)

        print("\nAssistant:")
        print(answer)

