from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal
from pydantic import BaseModel, Field

load_dotenv()

model = ChatOpenAI()

#schema

class Review(TypedDict) :
    # Do replace all thse attributes with pydantic
    key_themes: Annotated[list[str] : "Write down all the key themes discussed in the review and add them in a list"]
    summary: Annotated[str : "A brief summary of the review"]
    sentiment: Annotated[Literal["pos", "neg"]: "Return the sentiment of the review either negative, positive, or neutral"]
    pros: Annotated[Optional[list[str]]: "Write down all the pros in a list"]
    cons: Annotated[Optional[list[str]]: "Write down all the cons in a list"]


structured_model = model.with_structured_output(Review)



result = structured_model.invoke("The hardware is great, but the software feels bloated. There are too many pre-installed apps that I can't remove. Also, the UI feels outdated compared to other brands. Hoping for a software updaet to fix this.")

print(result)

print(result.summary)
print(result.sentiment)
