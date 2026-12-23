
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv
from groq import APIError

# Load API key
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# Chat history settings
MAX_MESSAGES = 6
MAX_MESSAGE_CHARS = 1000

# Initialize chat history
chat_history = [
    SystemMessage(
        content="You are a helpful AI assistant. Answer in simple English."
    )
]

# Function to trim chat history
def trim_history(history):

    system_message = history[0]

    recent_messages = history[1:][-MAX_MESSAGES:]

    trimmed_messages = []

    for message in recent_messages:

        content = message.content[-MAX_MESSAGE_CHARS:]

        new_message = message.__class__(content=content)

        trimmed_messages.append(new_message)

    return [system_message] + trimmed_messages


# Main chatbot
def main():

    print("================================")
    print("   Stateful AI Chatbot Started")
    print("   Type 'exit' to stop")
    print("================================\n")

    while True:

        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("\nChatbot stopped. Goodbye!")
            break

        if not user_input:
            continue

        user_input = user_input[-MAX_MESSAGE_CHARS:]

        chat_history.append(HumanMessage(content=user_input))

        chat_history[:] = trim_history(chat_history)

        try:
            response = llm.invoke(chat_history)

            chat_history.append(AIMessage(content=response.content))

            chat_history[:] = trim_history(chat_history)

            print("\nAI:", response.content)
            print("\nMessages stored:", len(chat_history) - 1)
            print()

        except APIError as e:
            print("\nError:", e)
            print("Please try a shorter question.\n")


if __name__ == "__main__":
    main()
