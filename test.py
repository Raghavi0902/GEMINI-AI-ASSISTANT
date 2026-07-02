import os

from dotenv import load_dotenv

import google.generativeai as genai



# Load API key

load_dotenv()



api_key = os.getenv("GEMINI_API_KEY")



if not api_key:

    print("❌ API key not found in .env file")

    exit()



# Configure Gemini

genai.configure(api_key=api_key)



print("✅ API Key Loaded Successfully")

print("\nAvailable Models:\n")



try:

    for model in genai.list_models():

        if "generateContent" in model.supported_generation_methods:

            print(model.name)



except Exception as e:

    print(f"❌ Error: {e}")
