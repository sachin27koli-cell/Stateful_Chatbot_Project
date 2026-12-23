# Stateful Chatbot using LangChain and Groq

## Project Description

This project is a Stateful AI Chatbot built using LangChain and Groq LLM.

The chatbot maintains conversation history and remembers previous messages to provide contextual answers. It also trims old messages to manage chat history and reduce token usage.

## Features

- Groq-powered AI chatbot
- LangChain message-based conversation
- SystemMessage, HumanMessage and AIMessage
- Conversation history management
- Context-aware responses
- Chat history trimming
- Maximum message length control
- Exit command to stop the chatbot

## Technologies Used

- Python
- LangChain
- LangChain Core
- LangChain Groq
- Groq API
- python-dotenv

## Project Structure

```text
Stateful_Chatbot_Project/
│
├── .env
├── .gitignore
├── requirements.txt
├── task1_messages.py
├── task2_placeholder.py
├── task3_history.py
├── task4_trimming.py
├── task5_qa_chatbot.py
├── chatbot.py
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Stateful_Chatbot_Project
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## API Configuration

Create a `.env` file in the project folder and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

**Important:** Never share your API key or upload your `.env` file to GitHub.

## Run the Chatbot

```bash
python chatbot.py
```

## Example Conversation

```text
Stateful AI Chatbot Started

You: My name is Sachin.

AI: Hello Sachin! Nice to meet you.

You: What is my name?

AI: Your name is Sachin.

You: I am learning LangChain.

AI: That's great!

You: What am I learning?

AI: You are learning LangChain.

You: exit

Chatbot stopped. Goodbye!
```

## Learning Outcomes

1. Understanding LangChain message types.
2. Using ChatPromptTemplate and MessagesPlaceholder.
3. Maintaining conversation history.
4. Trimming old messages.
5. Building a contextual Q&A chatbot.
6. Integrating Groq LLM with LangChain.

## Conclusion

This project demonstrates how to build a Stateful AI Chatbot using LangChain and Groq. It maintains conversation history, provides contextual responses, and manages memory by trimming older messages.

**Developed as a LangChain learning assignment.**