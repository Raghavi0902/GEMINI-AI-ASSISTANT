import os
from dotenv import load_dotenv
import google.generativeai as genai

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

# -----------------------------
# Read API Key
# -----------------------------
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise Exception("Gemini API Key not found!")

# -----------------------------
# Configure Gemini
# -----------------------------
genai.configure(api_key=API_KEY)

# -----------------------------
# Load Model
# -----------------------------
model = genai.GenerativeModel("gemini-2.5-flash")

# -----------------------------
# Generate Chat Response
# -----------------------------
def get_response(prompt, temperature=0.7):
    """
    Returns AI response for normal chat.
    """

    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": temperature
        }
    )

    return response.text


# -----------------------------
# Chat with PDF
# -----------------------------
def ask_pdf(pdf_text, question):
    """
    Ask questions about uploaded PDF.
    """

    prompt = f"""
You are an AI Assistant.

Answer ONLY using the following PDF content.

-------------------------

{pdf_text}

-------------------------

Question:

{question}
"""

    response = model.generate_content(prompt)

    return response.text


# -----------------------------
# Analyze Image
# -----------------------------
def analyze_image(image, question="Describe this image."):

    response = model.generate_content(
        [
            question,
            image
        ]
    )

    return response.text


# -----------------------------
# Summarize Text
# -----------------------------
def summarize(text):

    prompt = f"""
Summarize the following text in simple language.

{text}
"""

    response = model.generate_content(prompt)

    return response.text


# -----------------------------
# Translate Text
# -----------------------------
def translate(text, language):

    prompt = f"""
Translate the following text into {language}.

{text}
"""

    response = model.generate_content(prompt)

    return response.text


# -----------------------------
# Explain Code
# -----------------------------
def explain_code(code):

    prompt = f"""
Explain this code line by line.

{code}
"""

    response = model.generate_content(prompt)

    return response.text


# -----------------------------
# Debug Code
# -----------------------------
def debug_code(code):

    prompt = f"""
Find errors in this code and fix them.

{code}
"""

    response = model.generate_content(prompt)

    return response.text


# -----------------------------
# Generate Code
# -----------------------------
def generate_code(task):

    prompt = f"""
Write Python code for:

{task}
"""

    response = model.generate_content(prompt)

    return response.text