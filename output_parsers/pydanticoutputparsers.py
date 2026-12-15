from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import  PromptTemplate
from langchain_core.output_parsers import JsonOutputParser, PydanticOutputParser
from langchain import structuredoutputparsers, ResponseSchema
from pydantic import BaseModel, Field

load_dotenv()


llm = HuggingFaceEndpoint(
    repo_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = "tex-generation"
)

model = ChatHuggingFace(llm = llm)

class Person(BaseModel) :
    name : str = Field(description = "Name of the person")
    age: int = Field(gt=18, description = "Age of the person")
    place: str = Field(description = "Name of the city the person belongs to")

parser = PydanticOutputParser(pydantic_object = Person)

template = PromptTemplate(
    template = 'Generate the name, age and city of a fictional {place} person \n, {format_instruction}',
    input_variables =['place'],
    partial_variables = {'format_instruction': parser.get_format_instruction()}

)

prompt = template.invoke({'place': 'indian'})

result = model.invoke(prompt)
print(result)