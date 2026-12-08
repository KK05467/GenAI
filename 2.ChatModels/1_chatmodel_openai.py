from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-4', temperature= 0, max_completion_tokens=10) #Temperature is used to measure the randomness of the models output..... Lower the temperature, higher is the precision of the output of the model

result = model.invoke("What is the capital of India?")

print(result)
print(result.content)

