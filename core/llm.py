import google.generativeai as genai
import os
import time

def get_llm_response(messages, model_name=None, temperature=0.7):
    """
    Wrapper for Google Gemini API to act like a chat completion.
    
    Args:
        messages (list): List of dicts with 'role' and 'content'. 
                         System prompt should be the first message with role='system'.
        model_name (str): Model to use (default env: GEMINI_MODEL_NAME or gemini-1.5-pro-latest)
        temperature (float): Generative temperature.

    Returns:
        str: The generated text content.
    """
    if not model_name:
        model_name = os.getenv("GEMINI_MODEL_NAME", "gemini-1.5-flash")
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        return "Error: GOOGLE_API_KEY not found in environment settings."

    try:
        genai.configure(api_key=api_key)
    except Exception as e:
        return f"Error configuring Gemini API: {e}"

    # Extract system instruction if present
    system_instruction = None
    chat_history = []
    user_message = ""

    # Sort out messages for Gemini's specific format
    # Gemini 1.5 Pro: supports system_instruction at init
    # History format: [{'role': 'user', 'parts': [...]}, {'role': 'model', 'parts': [...]}]
    
    for msg in messages:
        if msg['role'] == 'system':
            system_instruction = msg['content']
        elif msg['role'] == 'user':
            # If there are multiple user messages without model response in between, 
            # we might need to concatenate or handle carefully. 
            # For this agent architecture, it's usually System -> User.
            user_message = msg['content']
            chat_history.append({'role': 'user', 'parts': [msg['content']]})
        elif msg['role'] == 'assistant':
            chat_history.append({'role': 'model', 'parts': [msg['content']]})
    
    # Configuration
    generation_config = genai.GenerationConfig(
        temperature=temperature
    )

    model = genai.GenerativeModel(
        model_name=model_name,
        system_instruction=system_instruction
    )
    
    # Simple generation for single turn (most common in this agent)
    # If purely single turn (System + User):
    if len(messages) <= 2 and messages[-1]['role'] == 'user':
         response = model.generate_content(
             user_message,
             generation_config=generation_config
         )
         return response.text

    # Default to just sending the last user message to a chat session if history exists
    # but for these agents, they are usually stateless per call.
    # Let's fallback to generate_content with the full context if complex.
    
    # Simplest approach for this agent's structure (System + Request):
    # Just concate if needed or use system_instruction.
    
    try:
        response = model.generate_content(
            user_message,
            generation_config=generation_config
        )
        return response.text
    except Exception as e:
        return f"Error calling Gemini: {e}"
