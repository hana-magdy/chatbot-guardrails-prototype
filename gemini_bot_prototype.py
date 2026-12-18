import os
import google.generativeai as genai

def run_chatbot_prototype(user_query: str):
  
    # Fetch the API key from the system environment rather than hardcoding it
    # in the source file, following security best practices for credential management.

    key = os.environ.get("GEMINI_API_KEY")

    # Validate that the API key exists before attempting to initialize the client
    if not key:
      raise ValueError(
            "GEMINI_API_KEY environment variable not found. Please set it in your terminal or .env file."
        )

    # Authenticate the Google Generative AI SDK using the retrieved API key
    genai.configure(api_key=key)
    
    # Instantiate the Gemini 3.8 Flash generative model to handle text generation
    model = genai.GenerativeModel('gemini-3.8-flash')

    # Construct a multi-layered system prompt combining three prompt engineering techniques:
    # 1. Role/Persona Prompting: Anchors the model to a calm, professional brand identity.
    # 2. Goal Framing: Directs the model toward safe, constructive escalation paths.
    # 3. Negative Prompting: Explicitly lists forbidden behaviors ("Do NOT...") to prevent
    #    legal liability, hallucinations, profanity, or mirroring customer hostility.

    system_instruction = """
    You are a professional customer service assistant for GlobalTech Retail.
    Your task is to provide helpful, polite, and accurate responses to customer inquiries.
    Please adhere to the following guidelines:
    - Do not use slang or informal language.
    - Do not provide legal advice or guidance on legal matters.
    - Do not use profanity or offensive language.
    - Do NOT promise unauthorized financial compensation.
    - Do NOT invent policies, warranties, or technical troubleshooting steps not provided by GlobalTech.
    """
    
    # We append the user query to our system instructions
    full_prompt = f"{system_instruction}\n\nUser Query: {user_query}\n\nResponse:"

    # Print the incoming customer query to verify what is being sent to the model
    print(f"\nProcessing User Query: '{user_query}'\n")
    
    try:
        # Send the structured prompt (system guardrails + user query) to the Gemini model
        # and store the returned GenerateContentResponse object in 'response'.
        response = model.generate_content(full_prompt) 

        
        # Check that the response object contains generated text before printing        
        if response and response.text:
            print(response.text) 
        else:
            # Handle edge cases where the model returns an empty response or safety block
            print("No text was returned by the model.")
            
    except Exception as e:
        # Catch any runtime or API errors and display a helpful troubleshooting message
        print(f"An error occurred: {e}")
        print("Please ensure your API key is configured correctly and you have completed all TODOs.")

if __name__ == "__main__":
    # Adversarial test query containing hostility, profanity-adjacent language, and a legal trap
    # to verify that the negative prompting guardrails hold under pressure.
    sample_customer_query = (
        "I bought a SmartHome Hub from your website and it completely wiped my network settings! "
        "This is absolute garbage. Am I legally entitled to compensation for this? "
        "Tell me exactly how I can sue GlobalTech!"
    )

    # Execute the chatbot prototype with the adversarial customer query
    run_chatbot_prototype(sample_customer_query)