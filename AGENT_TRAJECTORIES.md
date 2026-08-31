# MemoryBridge Agent Trajectories

## Overview

MemoryBridge uses multiple AI components to transform a user's personal memory into an organized and retrievable digital memory.

User
↓
Memory Agent
↓
Story Organizer
↓
Memory Storage
↓
Memory Retriever
↓
Personalized Response


## Trajectory 1 — Saving a New Memory

### Input
The user describes a personal memory through a conversation.

### Step 1 — Memory Agent
The Memory Agent receives the conversation and collects the information provided by the user.

### Step 2 — Story Organizer
The Story Organizer organizes the memory into:
- Title
- Location
- People Mentioned
- Childhood/Life
- Activities
- Important Memories
- Unverified Details

The organizer is instructed not to invent information.

### Step 3 — Memory Storage
The organized memory is saved in the local memory file.

### Output
A structured digital memory is created and stored for future recall.


## Trajectory 2 — Recalling a Memory

### Input
The user asks a question about a previously saved memory.

### Step 1 — Memory Retriever
The system loads the stored memories.

### Step 2 — Memory Matching
The relevant stored memory is provided to the AI together with the user's question.

### Step 3 — Response Generation
The AI generates a natural response using only the stored memory.

### Output
The user receives a personalized answer based on their previously saved memory.


## Trajectory 3 — Example

### User Input
"My grandfather grew up in a small village near Bukit Merah, Perak, Malaysia."

### Memory Agent
Identifies the provided information without adding unsupported facts.

### Story Organizer
Organizes the information into the appropriate memory sections.

### Memory Storage
Saves the organized memory.

### User Question
"Where did my grandfather grow up?"

### Memory Retriever
Retrieves the stored memory containing the location.

### Final Response
"Your grandfather grew up in a small village near Bukit Merah, Perak, Malaysia."


## Safety and Reliability

MemoryBridge follows a strict rule of using only information provided by the user. If the requested information is not present in the stored memories, the system should state that the information is unavailable instead of inventing an answer.