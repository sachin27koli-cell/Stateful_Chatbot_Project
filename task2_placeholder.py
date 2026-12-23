from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

# Create chat prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Answer questions clearly."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{question}")
])

# Create conversation history
chat_history = [
    HumanMessage(content="My name is Sachin."),
    AIMessage(content="Hello Sachin! Nice to meet you."),
    HumanMessage(content="I am learning Python."),
    AIMessage(content="That's great! Python is easy to learn.")
]

# Insert dynamic history into prompt
formatted_prompt = prompt.format_messages(
    chat_history=chat_history,
    question="What programming language am I learning?"
)

# Display formatted messages
for message in formatted_prompt:
    print(f"{message.type}: {message.content}")