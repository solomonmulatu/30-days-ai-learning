from google import genai
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

from dotenv import load_dotenv
load_dotenv()
import os

API_KEY = os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=API_KEY)

documents = [
    "Programming basics and coding",
    "How to cook pasta",
    "Software engineering concepts"
]

# Create embeddings for documents
doc_vectors = []

for doc in documents:
    result = client.models.embed_content(
        model="models/gemini-embedding-001",
        contents=doc
    )

    vector = result.embeddings[0].values
    doc_vectors.append(vector)

# User query
query = "How programming works"

query_result = client.models.embed_content(
    model="models/gemini-embedding-001",
    contents=query
)

query_vector = query_result.embeddings[0].values

# Compare similarities
similarities = cosine_similarity(
    [query_vector],
    doc_vectors
)

best_match_index = np.argmax(similarities)

print("Best Match:")
print(documents[best_match_index])