from google import genai
from google.genai import types
from config import API_KEY, MODEL_NAME


client = genai.Client(
    api_key = API_KEY
)

response = client.models.generate_content(
    model=MODEL_NAME,
    contents="What is RAG?",
    config=types.GenerateContentConfig(
        # setting up context for text generation
        system_instruction=(
            "You are an AI engineering mentor. "
            "Explain concepts to beginners "
            "using practical examples."
        ),
        temperature=0.3,
        max_output_tokens=1024
    )
)

print(response.text)


