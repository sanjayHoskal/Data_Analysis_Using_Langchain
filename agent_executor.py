# agent_executor.py

from langchain.agents import initialize_agent, AgentType
from langchain_community.chat_models import ChatOpenAI
from langchain_core.tools import Tool
import os

from tools.csv_tools import (
    get_top_states_by_sales_tool,
    get_top_customers_tool,
    summarize_category_sales_tool,
    plot_sales_by_state_tool,
    plot_sales_by_category_tool
)


# Set Together API key
os.environ["OPENAI_API_KEY"] = "bbe7bf553b1c472845fd8aff3986ca6c15a69adbdbd0913948608ffefa0f18b4"  # Replace with your actual key

# Create LLM
llm = ChatOpenAI(
    model="mistralai/Mistral-7B-Instruct-v0.2",
    openai_api_base="https://api.together.xyz/v1",
    temperature=0,
)

# Tools list
tools = [
    get_top_states_by_sales_tool,
    get_top_customers_tool,
    summarize_category_sales_tool,
    plot_sales_by_state_tool,
    plot_sales_by_category_tool
]

# LangChain Agent
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

def run_agent_query(query: str):
    return agent.run(query)
