import google.generativeai as genai
import os
from dotenv import load_dotenv, set_key

# Load current env
load_dotenv()
env_path = ".env"

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    print("❌ No API Key found.")
    exit(1)

genai.configure(api_key=api_key)

# Candidate models to test in order of preference
# Including "models/" prefix which is sometimes needed for the API
candidates = [
    "gemini-1.5-flash",
    "gemini-1.5-flash-latest",
    "gemini-1.5-pro",
    "gemini-1.5-pro-latest",
    "gemini-pro",
    "gemini-1.0-pro"
]

print(f"🔍 Testing {len(candidates)} models with API Key...")

working_model = None

for model_name in candidates:
    print(f"Testing: {model_name}...", end=" ")
    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content("Hello, can you hear me?")
        if response and response.text:
            print("✅ SUCCESS!")
            working_model = model_name
            break
    except Exception as e:
        print(f"❌ FAILED. ({str(e)[:50]}...)")
        
# Fallback: List available models if guesses fail
if not working_model:
    print("\n⚠️ No default candidates worked. Searching available models list...")
    try:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"Trying available model: {m.name}...", end=" ")
                try:
                    # m.name usually includes "models/" prefix
                    name_to_try = m.name.replace("models/", "") # Try without prefix first
                    model = genai.GenerativeModel(name_to_try)
                    model.generate_content("test")
                    working_model = name_to_try
                    print("✅ SUCCESS!")
                    break
                except:
                   try: 
                        # Try WITH prefix
                        model = genai.GenerativeModel(m.name)
                        model.generate_content("test")
                        working_model = m.name
                        print("✅ SUCCESS!")
                        break
                   except:
                       print("❌")
    except Exception as e:
        print(f"Error listing models: {e}")

if working_model:
    print(f"\n🎉 Found working model: {working_model}")
    print(f"💾 Updating .env file...")
    
    # Update .env - handle quoting and writing
    # We'll use a simple file write to be sure since dotenv set_key can be tricky on some systems
    
    current_content = ""
    if os.path.exists(env_path):
        with open(env_path, "r") as f:
            lines = f.readlines()
            
        new_lines = []
        found_model = False
        for line in lines:
            if line.startswith("GEMINI_MODEL_NAME="):
                new_lines.append(f"GEMINI_MODEL_NAME={working_model}\n")
                found_model = True
            else:
                new_lines.append(line)
        
        if not found_model:
            new_lines.append(f"\nGEMINI_MODEL_NAME={working_model}\n")
            
        with open(env_path, "w") as f:
            f.writelines(new_lines)
            
    print("✅ .env updated successfully.")
else:
    print("\n⛔ Could not find ANY working Gemini model for this API key.")
    print("Please check your API key permissions or Google Cloud project settings.")
