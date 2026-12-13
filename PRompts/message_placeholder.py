from langchain_core.prompts import MessagesPlaceholder, ChatPromptTemplate
from langchain_core.messages import HumanMessage

#chat template
chatTemplate =  ChatPromptTemplate[(
   ( 'system', 'You are a helpful customer support agent'),
   MessagesPlaceholder(variable_name = 'chat_history'),
   ('human', '{query}')

)]

chat_history = []
#load chat history
with open('chat_history.txt') as f:
    chat_history.extend(f.readlines())

#create prompt
prompt = chatTemplate.invoke({'chat_history' : chat_history, 'query': HumanMessage(content = 'Where is my refund')})

print(prompt)