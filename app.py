from google import genai
import os

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

chat = client.chats.create(
    model="gemini-3.6-flash"
)

print("🤖 AryaBot is ready!")
print("Type 'exit' to quit.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("AryaBot: Goodbye! 👋")
        break

    if not question.strip():
        continue

    response = chat.send_message(question)

    print("AryaBot:", response.text)
    print()