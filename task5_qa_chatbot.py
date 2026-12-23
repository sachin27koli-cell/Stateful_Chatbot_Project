from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

chat_history = [
    SystemMessage(
        content="You are a helpful Python tutor. Explain concepts in simple English and give examples."
    )
]
MAX_MESSAGES = 4
MAX_MESSAGE_CHARS = 1000

print("Python Q&A Chatbot Started! Type 'exit' to stop.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot stopped.")
        break

    user_input = user_input[-MAX_MESSAGE_CHARS:]

    chat_history.append(HumanMessage(content=user_input))

    chat_history = [chat_history[0]] + chat_history[1:][-MAX_MESSAGES:]

    response = llm.invoke(chat_history)

    chat_history.append(AIMessage(content=response.content))

    print("AI:", response.content)