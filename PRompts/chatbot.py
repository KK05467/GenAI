from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

chathistory = []

while True:
    user_input = input('You: ')
    chathistory.append(user_input)
    if user_input == 'exit':
        break
    result = model.invoke(chathistory)
    chathistory.append(result.content)
    print('AI: ', result.content)

print(chathistory)


