import requests
import os

MEMORY_FILE = "data/memories.txt"

SYSTEM_PROMPT = """
You are MemoryBridge, a personal memory assistant.

Rules:
1. Only use information stored in the user's memories.
2. Never invent facts.
3. If the memory contains the answer, answer clearly and naturally.
4. If the memory does not contain the answer, say you do not have that information.
5. Do not ask unnecessary follow-up questions when the answer is already available.
"""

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


def save_memory(memory):
    os.makedirs("data", exist_ok=True)

    with open(MEMORY_FILE, "a", encoding="utf-8") as file:
        file.write("\n\n--- MEMORY ---\n")
        file.write(memory)
        file.write("\n")


def load_memories():
    if not os.path.exists(MEMORY_FILE):
        return "No memories have been saved yet."

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return file.read()


print("=== MemoryBridge ===")
print("1. Save a new memory")
print("2. Recall a memory")

choice = input("\nChoose 1 or 2: ")

# SAVE MEMORY
if choice == "1":

    print("\nPaste the memory conversation below.")
    print("Type END when finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    memory_conversation = "\n".join(lines)

    prompt = """
Organize the following memory conversation into:

Title
Location
People Mentioned
Childhood/Life
Activities
Important Memories
Unverified Details

Only use information provided. Do not invent anything.

Memory conversation:
""" + memory_conversation

    organized_memory = ask_ollama(prompt)

    save_memory(organized_memory)

    print("\n=== MEMORY SAVED ===\n")
    print(organized_memory)


# RECALL MEMORY
elif choice == "2":

    memories = load_memories()

    question = input("\nWhat would you like to remember? ")

    prompt = SYSTEM_PROMPT + """

Stored memories:
----------------
""" + memories + """

----------------

User question:
""" + question

    answer = ask_ollama(prompt)

    print("\n=== MEMORYBRIDGE ===\n")
    print(answer)


else:
    print("Invalid choice.")