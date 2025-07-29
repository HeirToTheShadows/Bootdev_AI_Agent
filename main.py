import sys
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

from prompts import system_prompt

from functions.get_files_info import schema_get_files_info, available_functions

def main():
    print("DEBUG: Starting main function")
    load_dotenv()
    print("DEBUG: Loaded environment variables")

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

    print("DEBUG: About to get API key")
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY not found in environment")
        sys.exit(1)
    print("DEBUG: Got API key")
    
    client = genai.Client(api_key=api_key)
    print("DEBUG: Created client")

    user_prompt = " ".join(args)
    print(f"DEBUG: User prompt: {user_prompt}")

    if verbose:
        print(f"User prompt: {user_prompt}\n")

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    print("DEBUG: Created messages")

    generate_content(client, messages, user_prompt, verbose)
    print("DEBUG: Finished generate_content call")

def generate_content(client, messages, user_prompt, verbose):
    print("DEBUG: Starting generate_content")
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ))
        print("DEBUG: Got response from API")
        # ... rest of your function
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()