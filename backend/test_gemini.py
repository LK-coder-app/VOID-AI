from google import genai
from config.config import settings

client = genai.Client(api_key=settings.GEMINI_API_KEY)

response = client.models.generate_content(
    model="models/gemini-3.6-flash",
    contents="Reply with exactly: Hello VOID"
)

print(response.text)