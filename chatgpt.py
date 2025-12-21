"""this mini project uses chatgpt API to
     give responses to users questions"""
from openai import OpenAI
API_KEY = " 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"

client = OpenAI(api_key=API_KEY)
response = client.responses.create(
    model="gpt-4.1-mini",
    input="What is the capital of France?",
)
print(response.output_text)