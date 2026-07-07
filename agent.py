import json

from llm import client, MODEL
from prompts import SYSTEM_PROMPT
from schemas import AgentResponse
from tools import TOOLS


messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT,
    }
]

while True:

    user = input("\nYou : ")

    if user.lower() == "exit":
        break

    messages.append(
        {
            "role": "user",
            "content": user,
        }
    )

    while True:

        response = client.chat.completions.create(
            model=MODEL,
            response_format={"type": "json_object"},
            messages=messages,
        )

        raw_response = response.choices[0].message.content

        print("\n================ RAW RESPONSE ================")
        print(raw_response)

        try:
            data = json.loads(raw_response)
            result = AgentResponse(**data)
        except Exception as e:
            print("\nFailed to parse model response.")
            print(e)
            print(raw_response)
            break

        print("\n=============== PLAN ===============")
        print(result.plan)

        # -------------------------
        # Model wants to execute a tool
        # -------------------------
        if result.tool_call:

            tool_name = result.tool_call.tool
            args = result.tool_call.arguments

            if tool_name not in TOOLS:
                print(f"\nUnknown tool: {tool_name}")
                break

            print(f"\nExecuting Tool : {tool_name}")
            print(f"Arguments : {args}")

            try:
                tool_output = TOOLS[tool_name](**args)
            except Exception as e:
                tool_output = f"Tool execution failed.\nError: {e}"

            print("\nTool Result")
            print(tool_output)

            # Save the assistant response
            messages.append(
                {
                    "role": "assistant",
                    "content": raw_response,
                }
            )

            # IMPORTANT:
            # We DO NOT use role="tool".
            # We tell the model what happened as another user message.

            messages.append(
                {
                    "role": "user",
                    "content": f"""
The previous tool has finished executing.

Tool Name:
{tool_name}

Arguments:
{args}

Tool Output:
{tool_output}

Continue solving the ORIGINAL user request.

If another tool is required, return the next tool call.

If everything is complete, return final_response.

Remember to return ONLY valid JSON.
""",
                }
            )

            continue

        # -------------------------
        # Task completed
        # -------------------------
        print("\n=============== FINAL RESPONSE ===============")
        print(result.final_response)

        messages.append(
            {
                "role": "assistant",
                "content": result.final_response,
            }
        )

        break