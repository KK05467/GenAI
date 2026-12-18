from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain.schema.runnable import RunnableParallel

load_dotenv()

model1 = ChatOpenAI

model2 = ChatAnthropic(mdoel_name = 'claude-3')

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
    'notes' : prompt1 | model | parser,
    'quiz' : prompt2 | model | parser
})

merge_chain = prompt3 | model | parser

chain = parallel_chain|merge_chain

chian.invoke()