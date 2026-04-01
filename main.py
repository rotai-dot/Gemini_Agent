import os
from xmlrpc import client
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from functions.call_functions import available_functions, call_function
from config import MAX_ITERATIONS, MODEL_NAME
import time





def main():
    load_dotenv()

    if not os.environ.get("GEMINI_API_KEY"):
        raise RuntimeError("GEMINI_API_KEY is not set in the environment variables.")
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(MAX_ITERATIONS):

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=messages,
            config=types.GenerateContentConfig(
                tools =  [available_functions],
                system_instruction=system_prompt,
                #temperature=0
            )
        )


        if response.usage_metadata == None:
            raise RuntimeError("Response does not contain usage_metadata.")
        prompt_tokens = response.usage_metadata.prompt_token_count
        candidates_tokens = response.usage_metadata.candidates_token_count


        if response.candidates:
            for item in response.candidates:
                messages.append(item.content)

        
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {candidates_tokens}")




        if response.function_calls != None:
            function_results = []
            for function in response.function_calls:
                function_result = call_function(function)

                if not function_result.parts:
                    raise Exception("Error: types.content.parts is empty")
                if not function_result.parts[0].function_response:
                    raise Exception("Error: types.content.parts[0].function_response is None or empty")
                if not function_result.parts[0].function_response.response:
                    raise Exception("Error: types.content.parts[0].function_response.response is None or empty")
                
                function_results.append(function_result.parts[0])

                if args.verbose:
                    print(f"-> {function_result.parts[0].function_response.response}")
            
            messages.append(types.Content(role="tool", parts=function_results))

        else:
            print(response.text)
            return
        
        time.sleep(2)


    print(f"Error: Max iterations reached: {MAX_ITERATIONS}")


if __name__ == "__main__":
    main()
