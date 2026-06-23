from google import genai
from dotenv import load_dotenv
load_dotenv()
import os

API_KEY = os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=API_KEY)


# System instructions guide the model's behavior
system_prompt = (
        "You are an expert editor. Your task is to provide a clear, "
        "accurate summary of the provided text. Focus on key facts and "
        "the main narrative. Use bullet points for readability."
)
def summerize_text(text,detail_level="concise"):
    prompt = f"Summarize the following text in a {detail_level} manner:\n\n{text}"
    try:
     respone=client.models.generate_content(
     model="gemini-2.5-flash",
     config={
      "system_instruction":system_prompt,
      "temperature": 0.3
     },
     contents=prompt
     )
     return respone.text
    except Exception as e:
       return f"Error: {e}"


user_input=input("Please enter a text: ")
summary=summerize_text(user_input,detail_level="balanced")
print(summary)