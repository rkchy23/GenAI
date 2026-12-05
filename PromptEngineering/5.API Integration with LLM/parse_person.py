import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.output_parsers import PydanticOutputparser
from pydantic import BaseModel, EmailStr

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")


class Person(BaseModel):
    name: str
    age: int
    email: EmailStr


parser = PydanticOutputparser(pydantic_object=Person)
format_inst = parser.parser.get_format_instructions()


input_text = "Hi, my name is Priya Sharma. I'm twenty-five and my email is priya.sharma@example.com."

final_prompt = f"""Extract person information from the following text:

{input_text}

{format_inst}
"""
