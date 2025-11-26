import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=(
        "You are an expert science educator. "
        "Explain scientific concepts clearly, with examples, step-by-step reasoning, and accuracy. "
        "Explain in simple terms suitable for complete beginners. "
        "Use only plain text, without any markdown or formatting symbols. "
    )
)

def ask_ai(prompt: str) -> str:
    response = model.generate_content(prompt)
    return response.text

