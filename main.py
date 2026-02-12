import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="Gemini CLI Agent")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to the agent")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY not found. Please set it in the .env file.")

    client = genai.Client(api_key=api_key)

    # Conversation history
    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=args.user_prompt)],
        )
    ]

    # Agent loop (max 20 iterations)
    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=[available_functions],
                temperature=0,
            ),
        )

        # The model should always return candidates
        if not response.candidates:
            raise RuntimeError("No candidates returned by the model")

        # Add model responses to conversation history
        for candidate in response.candidates:
            messages.append(candidate.content)

        # If the model wants to call functions
        if response.function_calls:
            function_responses = []

            for function_call in response.function_calls:
                function_call_result = call_function(
                    function_call, verbose=args.verbose
                )

                if not function_call_result.parts:
                    raise RuntimeError("Function call returned no parts")

                function_response = function_call_result.parts[0].function_response
                if function_response is None:
                    raise RuntimeError("Function response is None")

                if function_response.response is None:
                    raise RuntimeError("Function response content is None")

                # Collect tool response part
                function_responses.append(function_call_result.parts[0])

                if args.verbose:
                    print(f"-> {function_response.response}")

            # Feed tool results back to the model
            messages.append(
                types.Content(
                    role="user",
                    parts=function_responses,
                )
            )

        else:
            # Final response from the agent
            print("Final response:")
            print(response.text)
            return

    # If loop ends without final response
    print("Agent did not finish within the iteration limit.")
    exit(1)


if __name__ == "__main__":
    main()
