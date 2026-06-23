from google import genai
from dotenv import load_dotenv
load_dotenv()
import os

API_KEY = os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=API_KEY)

def cha_bot_gemini():
    print("This is gemini's chat bot( Type 'exit' to quit)")
    last_interaction_id=None
    while True:
        user_input = input("You:")

        if user_input.lower() in ["exit","quit"]:
            break

        interaction=client.interactions.create(
            model="gemini-2.5-flash",
            input=user_input,
            previous_interaction_id=last_interaction_id,

        )

        # The 'content' attribute is a list of blocks
        # We look at the last step (usually the model's output)
        last_step = interaction.steps[-1]

        # Access the text from the first block in the content list
        model_response = last_step.content[0].text
        print(f"Gemini{model_response}")
        last_interaction_id=interaction.id


cha_bot_gemini()