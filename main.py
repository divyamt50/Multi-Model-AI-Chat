import os
from dotenv import load_dotenv

load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI

def main():
    llm = ChatGoogleGenerativeAI(
        model = "gemini-2.5-flash",
        temperature = 0.7
    )

    response = llm.invoke("tell me a joke")


    print(response.content)

if __name__ == "__main__":
    main()