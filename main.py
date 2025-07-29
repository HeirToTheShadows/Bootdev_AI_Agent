import sys
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

from prompts import system_prompt

from functions.get_files_info import schema_get_files_info, available_functions



def main():
    load_dotenv()

    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I fix the calculator?"')
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {user_prompt}\n")

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
def generate_content(client, messages, user_prompt, verbose):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ))

    # Debug: Print the entire response structure
    print("DEBUG: Full response:", response)
    print("DEBUG: Response candidates:", len(response.candidates))
    
    # Check if any parts contain function calls
    has_function_calls = False
    for candidate in response.candidates:
        print(f"DEBUG: Candidate parts: {len(candidate.content.parts)}")
        for part in candidate.content.parts:
            print(f"DEBUG: Part type: {type(part)}")
            print(f"DEBUG: Part content: {part}")
            if hasattr(part, 'function_call') and part.function_call:
                has_function_calls = True
                print(f"Calling function: {part.function_call.name}({part.function_call.args})")
    
    if not has_function_calls:
        if verbose:
            print(f"User prompt: {user_prompt}")
            print("Prompt tokens:", response.usage_metadata.prompt_token_count)
            print("Response tokens:", response.usage_metadata.candidates_token_count)
        else:
            print("Response:")
        print(response.text)
    
    