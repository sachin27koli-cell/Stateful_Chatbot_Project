try:
    from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
except ImportError:
    from langchain.schema import SystemMessage, HumanMessage, AIMessage

# Create chat messages
messages = [
    SystemMessage(content="You are a helpful AI assistant."),
    HumanMessage(content="What is Python?"),
    AIMessage(content="Python is a popular programming language.")
]

# Display messages
for message in messages:
    print(f"{message.type}: {message.content}")
    