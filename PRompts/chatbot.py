from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

chathistory = [
    SystemMessage(content = 'You are a helpful AI assistant'),
]

while True:
    user_input = input('You: ')
    chathistory.append(HumanMessage(content = user_input))
    if user_input == 'exit':
        break
    result = model.invoke(chathistory)
    chathistory.append(AIMessage(content = result.content))
    print('AI: ', result.content)

print(chathistory)


