from importlib import import_module

Groq = import_module("groq").Groq
from app.core.config import get_settings

settings = get_settings()

client = Groq(
    api_key=settings.groq_api_key
)

try:
    response = client.chat.completions.create(
        model=settings.groq_model,
        messages=[
            {"role": "user", "content": "Say hello"}
        ],
        temperature=0
    )

    print("Groq connection successful!")
    print(response.choices[0].message.content)

except Exception as e:
    print("Groq API Error:", e)