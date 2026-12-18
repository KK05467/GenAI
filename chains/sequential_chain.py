from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()


prompt1 = ChatPromptTemplate(
    template = 'Generate detailed summary on {topic}',
    input_variables = ['topic']
)

prompt2 = ChatPromptTemplate(
    template = 'Generate 5 lines summary on the \n{text}',
    input_variables = ['text']
)


model = ChatOpenAI()

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({'topic' : 'cricket'})
print(result)


chain.get_graph().print_ascii()