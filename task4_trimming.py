from langchain_groq import ChatGroq
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)
from dotenv import load_dotenv

load_dotenv()

# Initialize Groq model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

MAX_MESSAGES = 6
MAX_HISTORY_CHARS = 5000
MAX_MESSAGE_CHARS = 1200

# Initialize conversation history
chat_history = [
    SystemMessage(content="You are a helpful AI assistant.")
]


# Function to trim old messages
def trim_history(history):

    system_message = history[0]

    recent_messages = history[1:][-MAX_MESSAGES:]

    trimmed_messages = []
    total_chars = 0

    for message in reversed(recent_messages):

        content = message.content

        content = content[-MAX_MESSAGE_CHARS:]

        remaining = MAX_HISTORY_CHARS - total_chars

        if remaining <= 0:
            break

        content = content[-remaining:]

        new_message = message.__class__(content=content)

        trimmed_messages.append(new_message)

        total_chars += len(content)

    trimmed_messages.reverse()

    return [system_message] + trimmed_messages


print("Chatbot Started! Type 'exit' to stop.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot stopped.")
        break

    chat_history.append(HumanMessage(content=user_input))

    # Trim old messages
    chat_history = trim_history(chat_history)

    response = llm.invoke(chat_history)

    chat_history.append(AIMessage(content=response.content))

    # Trim again after AI response
    chat_history = trim_history(chat_history)

    print("AI:", response.content)

    print("Messages stored:", len(chat_history) - 1)