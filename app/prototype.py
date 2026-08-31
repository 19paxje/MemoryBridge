import streamlit as st
import requests
import os

MEMORY_FILE = "data/memories.txt"

st.set_page_config(
    page_title="MemoryBridge",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 MemoryBridge")
st.subheader("Preserving stories, one memory at a time.")

st.write(
    "MemoryBridge uses AI to help people record, organize, "
    "and recall personal and cultural memories."
)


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


def save_memory(conversation):

    prompt = """
You are the MemoryBridge Story Organizer.

Organize this person's memory into:

Title
Location
People Mentioned
Childhood/Life
Activities
Important Memories
Unverified Details

Only use information provided.
Never invent facts.

Memory:
""" + conversation

    result = ask_ollama(prompt)

    os.makedirs("data", exist_ok=True)

    with open(MEMORY_FILE, "a", encoding="utf-8") as file:
        file.write("\n--- MEMORY ---\n")
        file.write(result)
        file.write("\n")

    return result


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

Answer using ONLY the stored memories.

Never invent information.

If the answer is not available, say:
"I don't have that information in the saved memories."

Stored memories:
""" + memories + """

Question:
""" + question

    return ask_ollama(prompt)


tab1, tab2 = st.tabs(["📖 Record Memory", "🔎 Recall Memory"])


with tab1:

    st.header("Record a Memory")

    conversation = st.text_area(
        "Enter the conversation or memory:",
        height=250,
        placeholder="Example: My grandfather grew up in..."
    )

    if st.button("Save Memory"):

        if conversation.strip():

            with st.spinner("Organizing memory..."):

                result = save_memory(conversation)

            st.success("Memory successfully saved!")

            st.markdown("### 📖 Organized Memory")
            st.write(result)

        else:

            st.warning("Please enter a memory first.")


with tab2:

    st.header("Recall a Memory")

    question = st.text_input(
        "What would you like to remember?",
        placeholder="What was my grandfather's most important memory?"
    )

    if st.button("Recall"):

        if question.strip():

            with st.spinner("Searching memories..."):

                answer = recall_memory(question)

            st.markdown("### 🧠 MemoryBridge")

            st.write(answer)

        else:

            st.warning("Please enter a question.")