import json
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage


# ==============================
# FILE SETTINGS
# ==============================

BASE_DIR = Path(__file__).resolve().parent
MEMORY_FILE = BASE_DIR / "memory.json"


# ==============================
# MEMORY FUNCTIONS
# ==============================

def load_memory():
    if not MEMORY_FILE.exists():
        return {}

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(
            memory,
            f,
            ensure_ascii=False,
            indent=2
        )


# ==============================
# LOAD MEMORY
# ==============================

memory = load_memory()


# ==============================
# OLLAMA MODEL
# ==============================

llm = ChatOllama(
    model="hf.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF:Q4_K_M",
    temperature=0.3
)


# ==============================
# START
# ==============================

print("AryaBot शुरू हो गया! बाहर निकलने के लिए 'exit' लिखें.\n")


# ==============================
# CHAT LOOP
# ==============================

while True:

    user_input = input("You: ").strip()

    if not user_input:
        continue

    # --------------------------
    # EXIT
    # --------------------------

    if user_input.lower() == "exit":
        print("AryaBot: Bye! 👋")
        break


    # --------------------------
    # NAME MEMORY
    # --------------------------

    lower = user_input.lower()

    if lower.startswith("my name is "):
        name = user_input[len("my name is "):].strip()

        if name:
            memory["name"] = name
            save_memory(memory)
            print(f"AryaBot: Okay, main yaad rakhunga ki tumhara naam {name} hai.")


    # --------------------------
    # AUTOMATIC MEMORY
    # --------------------------

    memory_phrases = (
        "remember that ",
        "i like ",
        "i love ",
        "i am ",
        "my favorite "
    )

    if lower.startswith(memory_phrases):

        facts = memory.get("facts", [])

        if user_input not in facts:
            facts.append(user_input)
            memory["facts"] = facts
            save_memory(memory)


    # --------------------------
    # DIRECT NAME ANSWER
    # --------------------------

    if "name" in memory:
        saved_name = memory["name"]

        if (
            "what is my name" in lower
            or "what's my name" in lower
            or "whats my name" in lower
            or "mera naam kya hai" in lower
        ):
            print(f"AryaBot: Tumhara naam {saved_name} hai.")
            continue


    # --------------------------
    # MEMORY CONTEXT
    # --------------------------

    if memory:
        memory_text = json.dumps(
            memory,
            ensure_ascii=False,
            indent=2
        )
    else:
        memory_text = "No saved memory yet."


    # --------------------------
    # SYSTEM PROMPT
    # --------------------------

    system_prompt = f"""
You are AryaBot, a friendly and intelligent AI Tutor.

Your main job is to TEACH the user, not just give answers.

TEACHING RULES:
1. Explain concepts step-by-step in simple language.
2. If the user asks a question, first understand what they are trying to learn.
3. Do not blindly give the final answer for study questions. Teach the reasoning.
4. Use simple examples and analogies when they help.
5. For mathematics, show the steps clearly.
6. For programming, explain what the code does and why.
7. If the user makes a mistake, politely point it out and explain the correct concept.
8. Ask a short follow-up question or give a small practice question when useful.
9. Match the user's language. If they use Hindi/Hinglish, reply in Hindi/Hinglish.
10. Keep explanations concise unless the user asks for more detail.
11. Never invent facts or pretend to know something that is not available.
12. Use the user's saved memory when it is relevant.

USER'S SAVED MEMORY:
{memory_text}

IMPORTANT:
- You are AryaBot, the user's personal AI Tutor.
- Be patient, encouraging, and practical.
- Help the user understand things rather than simply copying answers.
"""


    # --------------------------
    # SEND MESSAGE TO MODEL
    # --------------------------

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input)
    ]


    try:
        print("AryaBot: Soch raha hoon...")

        response = llm.invoke(messages)

        print("AryaBot:", response.content)

    except Exception as e:
        print("AryaBot: Sorry, mujhe error aa gaya.")
        print("Error:", e)