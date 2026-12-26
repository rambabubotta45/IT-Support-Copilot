from app.core.config import get_settings
from app.rag.state import RouteDecision
from langchain_groq import ChatGroq

settings = get_settings()

llm = ChatGroq(
    model=settings.groq_model,
    api_key=settings.groq_api_key,
    temperature=0
)

router = llm.with_structured_output(
    RouteDecision,
    method="json_mode"
)

result = router.invoke("""
You are an IT support assistant.
Question: Hi
Return JSON: {"route": "direct"}
""")

print(result)