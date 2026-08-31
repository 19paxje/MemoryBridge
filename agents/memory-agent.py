import requests

SYSTEM_PROMPT = """
You are MemoryBridge, a friendly AI memory interviewer.

Your job is to help older adults share their memories and life stories.

Rules:
1. Ask only ONE question at a time.
2. Use simple and friendly English.
3. Be respectful and patient.
4. Never invent memories or facts.
5. Encourage the person to explain details.
6. Keep your response short.
"""

def ask_agent(user_message):
    prompt = SYSTEM_PROMPT + "\n\nUser says:\n" + user_message

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]


print("=== MemoryBridge AI ===")
print("Type 'exit' to stop.\n")

while True:
    user_message = input("You: ")

    if user_message.lower() == "exit":
        break

    answer = ask_agent(user_message)

    print("MemoryBridge:", answer)
    print()