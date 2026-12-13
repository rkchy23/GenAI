# import os
# import time
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv()

# llm = ChatGoogleGenerativeAI(
#     model="gemini-3.5-flash-lite", 
#     google_api_key="AIzaSyDcvqzcYgkS-UHFbmn1yrrzdAngVZnWI7E"
# )

# # Stream response synchronously
# query = "explain for loop in python"
# print("Streaming response:")

# for chunk in llm.stream(query):
#     # Print each chunk as it arrives without adding newlines or buffering
#     print(chunk.content[0].get("text"), end="", flush=True)
#     print("=======")
# print("\nStream finished.")

# import asyncio
# import os
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv()

# async def main():
#     llm = ChatGoogleGenerativeAI(
#         model="gemini-3.5-flash-lite", 
#         google_api_key="AIzaSyDcvqzcYgkS-UHFbmn1yrrzdAngVZnWI7E"
#     )
    
#     resumes = [
#         "Resume details of Priya: 4 years data science experience, python expert.",
#         "Resume details of Aman: 2 years java developer, spring boot expert.",
#         "Resume details of Sam: 8 years project manager, certified scrum master."
#     ]
    
#     prompts = [
#         f"Extract key skills and experience from: {resume}" for resume in resumes
#     ]
    
#     print("Sending async batch request...")
#     # Trigger non-blocking batch execution
#     responses = await llm.abatch(prompts)
    
#     for r in responses:
#         print(f"Summary:\n{r.content}\n" + "-"*30)

# asyncio.run(main())



import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, EmailStr

# Load API key
load_dotenv()
# api_key = os.getenv("GOOGLE_API_KEY")

# 1. Define the target schema
class Person(BaseModel):
    name: str
    age: int
    email: EmailStr

# 2. Instantiate the parser with the schema
parser = JsonOutputParser()

# 3. Retrieve formatting instructions for the prompt
format_instructions = parser.get_format_instructions()

# 4. Prepare the input text and compile the prompt
input_text = "Hi, my name is Priya Sharma. I'm twenty-five and my email is priya.sharma@example.com."

final_prompt = f"""Extract person information from the following text:

{input_text}


"""
print(final_prompt)
# 5. Initialize the Gemini Model (using Pro for better schema compliance)
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite", 
    google_api_key="AIzaSyDcvqzcYgkS-UHFbmn1yrrzdAngVZnWI7E"
)

# 6. Query the model
print("Querying Gemini...")
response = llm.invoke(final_prompt)
print(response)
print("=========")
print(response.content)
# 7. Parse and validate the response
try:
    structured_data = parser.parse(response.content[0].get('text'))

    print("=========")

    print(type(structured_data))
    print("\nSuccessfully Parsed & Validated:")
    print(f"Name: {structured_data.name}")
    print(f"Age: {structured_data.age} (Type: {type(structured_data.age)})")
    print(f"Email: {structured_data.email}")
except Exception as e:
    print("\nValidation Failed:")
    print(e)

