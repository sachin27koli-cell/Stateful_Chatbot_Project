from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

# Load API key
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)
# Store conversation history
chat_history = [
    SystemMessage(content="You are a helpful AI assistant.")
]

print("Chatbot Started! Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot stopped.")
        break

    # Add user message to history
    chat_history.append(HumanMessage(content=user_input))

    # Send complete history to LLM
    response = llm.invoke(chat_history)

    # Add AI response to history
    chat_history.append(AIMessage(content=response.content))

    print("AI:", response.content)