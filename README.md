# RAG-Based Recipe Recommendation Chatbot

## Overview

The RAG-Based Recipe Recommendation Chatbot is a conversational application that recommends recipes based on user-provided ingredients and generates cooking instructions using Retrieval-Augmented Generation (RAG).

The project combines Rasa for conversational flow management with LangChain, ChromaDB, and Ollama to retrieve relevant recipe information from a custom knowledge base instead of relying on predefined responses. Retrieved responses are also logged into a MySQL database for conversation history tracking.

---

## Features

- Ingredient-based recipe recommendation
- Step-by-step cooking instruction retrieval
- Retrieval-Augmented Generation (RAG)
- Custom Rasa actions
- FastAPI backend for document retrieval
- ChromaDB vector database
- MySQL conversation history storage
- Local Large Language Model (Llama 3 via Ollama)

---

## System Architecture

```
User
   │
   ▼
Rasa Chatbot
   │
   ▼
Custom Actions
   │
   ▼
FastAPI
   │
   ▼
LangChain
   │
   ▼
ChromaDB
   │
   ▼
Recipe Knowledge Base (PDF)
   │
   ▼
Ollama (Llama 3)
```

---

## Technologies Used

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Chatbot Framework | Rasa |
| Retrieval Framework | LangChain |
| Vector Database | ChromaDB |
| Large Language Model | Ollama (Llama 3) |
| Backend API | FastAPI |
| Database | MySQL |
| Document Loader | PyPDFLoader |

---

## Project Structure

```text
nomnombot/
│
├── actions/
│   ├── actions.py
│   └── __init__.py
│
├── assets/
│   ├── conv1.png
│   ├── conv2.png
│   └── database.png
│
├── data/
│
├── tests/
│
├── config.yml
├── credentials.yml
├── domain.yml
├── endpoints.yml
├── get_embedding_function.py
├── populate_database.py
├── query_data.py
└── Cooking Recipes and Instructions.pdf
```

---

## Workflow

1. The user enters an ingredient.
2. Rasa identifies the user's intent and extracts the ingredient entity.
3. A custom action sends the query to the FastAPI service.
4. LangChain searches the ChromaDB vector database.
5. Relevant recipe information is retrieved from the knowledge base.
6. Ollama generates a context-aware response.
7. Recipe recommendations are returned to the user.
8. After a recipe is selected, cooking instructions are retrieved.
9. Conversation history is stored in MySQL.

---

## Screenshots

### Chatbot Interaction: Recipe Recommendation and Cooking Instructions

![Chatbot Interaction 1](assets/conv1.png)

![Chatbot Interaction 2](assets/conv2.png)

### MySQL Conversation History

![MySQL Conversation History](assets/database.png)

---

## Installation

### Clone the repository

```bash
git clone https://github.com/ChunAiAi/nomnombot.git
cd nomnombot
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start Ollama

```bash
ollama run llama3
```

### Generate the Chroma vector database

```bash
python populate_database.py
```

### Start the FastAPI service

```bash
python query_data.py
```

### Run the Rasa chatbot

```bash
rasa run
```

### Start the custom action server

```bash
rasa run actions
```

### Test the chatbot

```bash
rasa shell
```

---

## Future Improvements

- Support multiple recipe datasets
- Recipe filtering by cuisine and dietary preferences
- Web-based user interface
- Image-based ingredient recognition
- Voice interaction
- Cloud deployment
- User authentication and personalized recipe history

---

## Author

**Chaw Chit Su**

Diploma in Applied Artificial Intelligence

Temasek Polytechnic

GitHub: https://github.com/ChunAiAi
