# 🧠 MemoryBridge

## 1. Problem

Many personal and cultural memories exist only in people's conversations and personal experiences.

As older generations age, valuable stories about childhood, family, places, traditions and everyday life may not be recorded in a structured and accessible way.

The current bottleneck is that recording these memories can be difficult, while ordinary AI chat systems do not automatically create a persistent, structured memory archive.

---

## 2. Intended User

MemoryBridge is designed for:

- Older adults who want to preserve their life stories
- Family members who want to record stories from older generations
- Communities interested in preserving local memories and cultural experiences

---

## 3. Why This Matters

Personal memories are valuable sources of family and cultural history.

MemoryBridge makes the process easier by allowing users to describe their experiences naturally while AI helps organize and retrieve the information later.

The goal is not to replace human storytelling, but to make it easier to preserve and access memories.

---

# 4. Solution

MemoryBridge is an AI-powered memory preservation system.

The prototype contains three main AI components:

### Agent 1 — Memory Interviewer

Conducts a conversational interview and asks follow-up questions to help the user explain their memory.

### Agent 2 — Story Organizer

Converts the conversation into a structured memory containing:

- Title
- Location
- People Mentioned
- Childhood/Life
- Activities
- Important Memories
- Unverified Details

### Agent 3 — Memory Retriever

Answers questions using previously stored memories.

The system is designed to avoid inventing information that was not provided by the user.

---

# 5. Workflow

```text
User
  ↓
Memory Interviewer
  ↓
Story Organizer
  ↓
Persistent Memory Storage
  ↓
Memory Retriever
  ↓
Answer