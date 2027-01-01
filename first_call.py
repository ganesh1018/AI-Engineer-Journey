from google import genai
from dotenv import load_dotenv
load_dotenv()  # loads .env into environment variables

client = genai.Client()  # reads GEMINI_API_KEY for you

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain how to set guardrails?",   # your question, as a string
)

print(response.text)          # hint: the reply's text is an attribute of response