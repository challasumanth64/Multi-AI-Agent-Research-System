from langchain_mistralai import ChatMistralAI

from app.config import MISTRAL_API_KEY

llm = ChatMistralAI(
    api_key=MISTRAL_API_KEY,
    model="mistral-small-latest",
    temperature=0.3
)