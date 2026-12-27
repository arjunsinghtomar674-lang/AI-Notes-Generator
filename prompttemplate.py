from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage,HumanMessage,SystemMessage
load_dotenv()

model = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature = 0.7
)

choice = int(input("Tell me your choice : "))

if choice == 1:
    mode = "You are a funny agent , answer the question in funny mode"
elif choice == 2:
    mode = "You are an angry agent , answer the question in angry mode"
elif choice == 3:
    mode = "You are a sad agent , answer the question in sad mode"

messages = [
    SystemMessage(content = mode)
]

while True:
    prompt = input("You : ")
    messages.append(HumanMessage(content = prompt))
    if prompt == "exit":
        break
    response = model.invoke(messages)
    messages.append(AIMessage(content = response.content))

    print("bot : ",response.content)

