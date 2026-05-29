import os
import sys
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
from config import MAX_ITERATIONS
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
	raise RuntimeError("API Key not found")
client = genai.Client(api_key=api_key)
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
messages: list[types.Content] = [
    types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
]

for iteration in range(MAX_ITERATIONS):
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions]
        )
    )
    
    if args.verbose and iteration == 0:
        print(f"User prompt: {args.user_prompt}\nPrompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}")

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    function_responses: list[types.Part] = []
    
    if response.function_calls:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)

            if not function_call_result.parts:
                raise Exception("Function call result has no parts")
            if function_call_result.parts[0].function_response is None:
                raise Exception("Function call result has no function_response")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Function call result has no response")
            function_responses.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=function_responses))
    else:
        print(response.text)
        break
else:
    print("Error: Agent did not produce a final response within the maximum number of iterations.", file=sys.stderr)
    sys.exit(1)