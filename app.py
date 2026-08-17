from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3
)

response = llm.invoke("Hello! Introduce yourself as AryaBot, an AI tutor.")

print(response.content)