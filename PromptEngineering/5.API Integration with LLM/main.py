from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

llm =  ChatGoogleGenerativeAI(
    model="",
    google_api_key=api_key
)
# response = llm.invoke("Explain Quantum computing in terms of software Developer")

# print(response.content)

query = "Explain Quantum computing in terms of software Developer"
for chunk in llm.stream(query):
    print(chunk, end= '', flush=True)
print("\nStream Finished")