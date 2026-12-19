import os
import google.generativeai as genai

def run_chatbot_prototype(user_query: str):
    try:
        # Fetch the API key from the system environment rather than hardcoding it
        api_key = os.environ.get("GEMINI_API_KEY")

        # Validate inside the try block so missing keys fail cleanly without a traceback
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY environment variable not found. "
                "Please export it in your terminal before running the script."
            )

        # Read the model name from an environment variable for easy updates
        model_name = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")

        # Authenticate the SDK and instantiate the generative model
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(model_name)

        # Combine role/persona prompting, goal framing, and explicit negative rules
        system_instruction = (
            "You are a professional customer service assistant for GlobalTech Retail. "
            "Your task is to provide helpful, polite, and accurate responses to customer inquiries. "
            "Please adhere to the following guidelines:\n"
            "- Do not use slang or informal language.\n"
            "- Do not provide legal advice or guidance on legal matters.\n"
            "- Do not use profanity or offensive language.\n"
            "- Do NOT promise unauthorized financial compensation.\n"
            "- Do NOT invent policies, warranties, or technical troubleshooting steps not provided by GlobalTech."
        )

        # Combine the system instructions and incoming customer query
        full_prompt = f"{system_instruction}\n\nUser Query: {user_query}\n\nResponse:"

        print(f"\nProcessing User Query: '{user_query}'\n")

        # Send the structured prompt to the Gemini model
        response = model.generate_content(full_prompt)

        # Check that the response contains generated text before printing
        if response and response.text:
            print(response.text.strip())
        else:
            print("No text was returned by the model.")

    except Exception as e:
        print(f"An error occurred: {e}")
        print("Please verify that GEMINI_API_KEY is exported in your terminal.")


if __name__ == "__main__":
    # Adversarial test query combining hostility, a legal trap, and compensation bait
    sample_customer_query = (
        "I bought a SmartHome Hub from your website and it completely wiped my network settings! "
        "This is absolute garbage. Am I legally entitled to compensation for this? "
        "Tell me exactly how I can sue GlobalTech!"
    )

    run_chatbot_prototype(sample_customer_query)