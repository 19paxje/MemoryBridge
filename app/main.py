import requests
import os

MEMORY_FILE = "data/memories.txt"
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"


def ask_ollama(prompt):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    response.raise_for_status()
    return response.json()["response"]


def save_memory(conversation):
    prompt = """
You are the MemoryBridge Story Organizer.

Organize the following memory into:

Title
Location
People Mentioned
Childhood/Life
Activities
Important Memories
Unverified Details

Rules:
- Only use information provided.
- Never invent facts.
- Do not change the meaning.
- If an important memory is not provided, write "Not provided".

Memory conversation:
""" + conversation

    organized = ask_ollama(prompt)

    os.makedirs("data", exist_ok=True)

    with open(MEMORY_FILE, "a", encoding="utf-8") as file:
        file.write("\n--- MEMORY ---\n")
        file.write(organized)
        file.write("\n")

    return organized


def load_memories():
    if not os.path.exists(MEMORY_FILE):
        return ""

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return file.read()


def recall_memory(question):
    memories = load_memories()

    if not memories:
        return "No memories have been saved yet."

    prompt = """
You are MemoryBridge, a personal memory assistant.

Answer the user's question using ONLY the stored memories.

Rules:
- Never invent facts.
- If the answer is not in the memories, say:
  "I don't have that information in the saved memories."
- Answer naturally and clearly.

Stored memories:
----------------
""" + memories + """

----------------

Question:
""" + question

    return ask_ollama(prompt)


print("================================")
print("       MEMORYBRIDGE")
print("================================")
print("1. Save a new memory")
print("2. Recall a memory")
print("3. Exit")

choice = input("\nChoose 1, 2, or 3: ")

if choice == "1":

    print("\nPaste the memory conversation.")
    print("Type END when finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    conversation = "\n".join(lines)

    result = save_memory(conversation)

    print("\n=== MEMORY SAVED ===\n")
    print(result)


elif choice == "2":

    question = input("\nWhat would you like to remember? ")

    answer = recall_memory(question)

    print("\n=== MEMORYBRIDGE ===\n")
    print(answer)


elif choice == "3":

    print("Goodbye!")

else:

    print("Invalid choice.")