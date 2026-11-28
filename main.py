
from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
# from tavily import TavilyClient
from langchain_tavily import TavilySearch


# tavily = TavilyClient()

# @tool
# def search(query: str) -> str:
#     """
#     Tool that searchs over internet
#     Args:
#         query: The query to search for
#     Returns:
#         The search results
#     """
#     print(f"Searching for {query}")
#     return tavily.search(query=query)


llm = ChatOpenAI(model="gpt-5-nano")
# tools = [search]
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from s3-search-agent!")
    result = agent.invoke({"messages": "search for 3 job postings as an AI engineer using langchain in the Bay area using linkedin and list their details?"})
    print(result)


if __name__ == "__main__":
    main()
