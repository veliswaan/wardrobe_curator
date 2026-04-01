from strands.tools import tool
from duckduckgo_search import DDGS

@tool
def web_search(query: str, max_results: int = 5) -> str:
    """
    Searches the web for information and returns relevant results.

    Args:
        query: The search query to look up
        max_results: Maximum number of results to return (default: 5)

    Returns:
        A formatted string containing search results with titles, snippets, and URLs
    """
    try:
        ddgs = DDGS()
        results = ddgs.text(query, max_results=max_results)

        if not results:
            return f"No results found for query: {query}"

        formatted_results = f"Web search results for '{query}':"

        for i, result in enumerate(results, 1):
            title = result.get('title', 'No title')
            snippet = result.get('body', 'No description')
            url = result.get('href', 'No URL')
            formatted_results += f"{i}. **{title}**"
            formatted_results += f"   {snippet}"
            formatted_results += f"   Source: {url}"

        return formatted_results
    except Exception as e:
        return f"Error performing web search: {str(e)}"
