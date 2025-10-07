# llm_router.py

from langchain.chat_models import ChatOpenAI
import os

# Set environment variable or pass directly
os.environ["OPENAI_API_KEY"] = "bbe7bf553b1c472845fd8aff3986ca6c15a69adbdbd0913948608ffefa0f18b4"
together_base_url = "https://api.together.xyz/v1"

llm = ChatOpenAI(
    openai_api_base=together_base_url,
    model="mistralai/Mistral-7B-Instruct-v0.2",
    temperature=0,
)

def simple_query_response(prompt):
    response = llm.invoke(prompt)
    return response.content

if __name__ == "__main__":
    question = input("Ask something: ")
    print(simple_query_response(question))
