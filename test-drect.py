from app.rag.graph import llm

response = llm().invoke(
    "Respond briefly and naturally to: Hi"
)

print(response.content)