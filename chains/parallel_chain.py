from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain.schema.runnable import RunnableParallel

load_dotenv()

model1 = ChatOpenAI

model2 = ChatAnthropic(mdoel_name = 'claude-3-7-sonnet-20250219')

prompt1 = ChatPromptTemplate(
    template = 'Generate short and simple notes on \n {text}',
    input_variables = ['text']
)

prompt2 = ChatPromptTemplate(
    template = 'Generate 5 short question answer on \n {topic}',
    input_variables = ['topic']
)

prompt3 = ChatPromptTemplate(
    template = 'Merge both notes and quiz in a single document\n notes->{notes} \n and quiz->{quiz}',
    input_varibles = ['notes', 'quiz']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'notes' : prompt1 | model1 | parser,
    'quiz' : prompt2 | model2 | parser
})

merge_chain = prompt3 | model1 | parser

chain = parallel_chain|merge_chain

text = "Keertan Kumar Singh from Mokama, Patna, Bihar. He is currently living in Varanasi, UP. And currently studying at IIIT Bhubaneswar. He is in 3rd year of his B.tech programme in IT major domain."
result = chain.invoke({
    'text' : text
})

print(result)

chain.get_graph().print_ascii()