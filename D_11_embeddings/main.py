from google import genai

from dotenv import load_dotenv
load_dotenv()
import os

API_KEY = os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=API_KEY)

result = client.models.embed_content(
    model="models/gemini-embedding-001",
    contents="How programming works"
)

embedding_vector = result.embeddings[0].values

print(embedding_vector[:10])  # first 10 numbers