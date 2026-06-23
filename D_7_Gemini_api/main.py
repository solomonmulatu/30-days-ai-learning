from google import genai
from dotenv import load_dotenv
load_dotenv()
import os

API_KEY = os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=API_KEY)


while True:
    user_input = input("how can i help...")

    if user_input.lower()=="exit":
        break
    # normal request
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_input
    )
    print(response.text)

    # chunk based response
    # for chunk in client.models.generate_content_stream(
    #         model="gemini-2.5-flash",
    #         contents=user_input
    # ):
    #     print(chunk.text)


