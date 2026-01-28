from langchain_community.tools import DuckDuckGoSearchRun, DuckDuckGoSearchResults
from langchain.tools import tool

@tool
def duck_duck_go_search(query: str) -> str:
    """Search DuckDuckGo for a given query."""
    try:
        search = DuckDuckGoSearchRun()
        res = search.run(query)
        return res
        return res
    except Exception as e:
        return f"Error: {e}"
@tool
def duck_duck_go_search_results(query: str) -> str:
    """Search DuckDuckGo for a given query and return the results."""
    try:
        search = DuckDuckGoSearchResults()
        res = search.run(query)
        return res
    except Exception as e:
        return f"Error: {e}"