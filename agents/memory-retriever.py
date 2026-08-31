import requests
import os

MEMORY_FILE = "data/memories.txt"


def ask_ollama(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]


def load_memories():
    if not os.path.exists(MEMORY_FILE):
        return "No saved memories yet."

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return file.read()


print("=== MemoryBridge Memory Retriever ===")

memories = load_memories()

if memories == "No saved memories yet.":
    print("\nThere are no saved memories.")
    print("Please run the Story Organizer first.")
else:
    print("\nSaved memories found!")

    question = input("\nWhat would you like to remember? ")

    prompt = """
You are MemoryBridge, a memory retrieval assistant.

Your job is to answer questions using ONLY the saved memories below.

Rules:
1. Use only information found in the saved memories.
2. Never invent information.
3. If the answer is available, answer clearly and naturally.
4. If the answer is not available, say:
   "I don't have that information in the saved memories."
5. Do not ask a new interview question.
6. Keep the answer concise.

SAVED MEMORIES:
----------------
""" + memories + """

----------------

USER QUESTION:
""" + question

    answer = ask_ollama(prompt)

    print("\n=== MEMORYBRIDGE ===")
    print(answer)