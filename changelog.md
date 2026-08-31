# Improvement Changelog

## Iteration 1 — Basic Interview Agent

### Initial approach
Created a conversational agent that asks follow-up questions about a person's memories.

### Observation
The agent could conduct a natural conversation but could not preserve memories between sessions.

### Decision
Add structured memory organization.

---

## Iteration 2 — Story Organizer

### Improvement
Added structured extraction into:
- Title
- Location
- People
- Childhood/Life
- Activities
- Important Memories
- Unverified Details

### Observation
The system could convert an unstructured conversation into a readable memory record.

### Decision
Add persistent storage.

---

## Iteration 3 — Persistent Memory

### Improvement
Added local memory storage using `memories.txt`.

### Observation
Previously, restarting the program caused the system to lose the conversation.

### Decision
Store organized memories so they can be retrieved later.

---

## Iteration 4 — Memory Retrieval

### Improvement
Added a retrieval agent that answers questions using stored memories.

### Observation
The system can now answer questions about previously recorded memories.

### Decision
Add evaluation tests for recall accuracy and hallucination.

---

## Main Failure Mode

The current system stores memories in a simple text file. As the number of memories grows, searching the entire file may become slower and less precise.

## Hot Take

For an early prototype, simple local storage is more valuable than adding unnecessary technical complexity. The next major improvement should be semantic memory retrieval rather than adding more AI agents.