import asyncio
from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

async def main():
    llm = ChatGoogleGenerativeAI(
        model="",
        google_api_key=api_key
    )
    query = "Explain Quantum computing in terms of software Developer"

    async for chunk in llm.astream(query):
        print(chunk,end='',flush=True)
    print("\nStream finished")

asyncio.run(main)