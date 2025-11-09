import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import call_function, available_functions
from config import MAX_ITERS

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

def main():
    load_dotenv()
    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)
    user_prompt = " ".join(args)

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    loops = 0
    while loops < MAX_ITERS:
        loops += 1
        try:
            final_response = generate_content(client, messages, verbose)
            if final_response:
                print(f"Response: \n {final_response}")
                break
        except Exception as e:
            print(f"Error generating content: {e}")


def generate_content(client, messages, verbose):
    response = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=messages,
    config=types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt),
    )

    if verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)
    
    function_responses = []
    if response.function_calls:
        for function_call in response.function_calls:
            print(f"-> Calling function: {function_call.name}")
            function_call_result = call_function(function_call, verbose)
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            function_responses.append(function_call_result.parts[0])
    else:
        return response.text
    
    if not function_responses:
        raise Exception("no function responses generated, exiting")
    
    messages.append(types.Content(role="user", parts=function_responses))


if __name__ == "__main__":
    main()
