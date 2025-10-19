import os
import requests
from typing import Type, Optional

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class LinkUpSearchInput(BaseModel):
    """Input schema for LinkUp Search Tool."""
    query: str = Field(description="The search query to perform")
    depth: str = Field(default="standard",
                       description="Depth of search: 'standard' or 'deep'")
    output_type: str = Field(
        default="searchResults", description="Output type: 'searchResults', 'sourcedAnswer', or 'structured'")


class LinkUpSearchTool(BaseTool):
    name: str = "LinkUp Search"
    description: str = "Search the web for information using LinkUp API and return comprehensive results"
    args_schema: Type[BaseModel] = LinkUpSearchInput

    def __init__(self):
        super().__init__()

    def _run(self, query: str, depth: str = "standard", output_type: str = "searchResults") -> str:
        """Execute LinkUp search and return results."""
        try:
            # Get API key from environment variables
            api_key = os.getenv("LINKUP_API_KEY")
            if not api_key:
                return "Error: LINKUP_API_KEY environment variable not set. Please set your LinkUp API key."

            # LinkUp API endpoint
            url = "https://api.linkup.so/v1/search"
            
            # Prepare headers
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            
            # Prepare payload
            payload = {
                "q": query,
                "depth": depth,
                "outputType": output_type
            }
            
            # Make API request
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                return self._format_search_results(result, output_type)
            else:
                return f"Error: LinkUp API returned status code {response.status_code}. Response: {response.text}"
                
        except requests.exceptions.RequestException as e:
            return f"Error occurred while making request to LinkUp API: {str(e)}"
        except Exception as e:
            return f"Error occurred while searching: {str(e)}"
    
    def _format_search_results(self, result: dict, output_type: str) -> str:
        """Format the search results for better readability."""
        try:
            if output_type == "sourcedAnswer":
                # Format sourced answer response
                if "answer" in result:
                    formatted = f"**Answer:** {result['answer']}\n\n"
                    if "sources" in result:
                        formatted += "**Sources:**\n"
                        for i, source in enumerate(result["sources"], 1):
                            formatted += f"{i}. {source.get('title', 'No title')} - {source.get('url', 'No URL')}\n"
                    return formatted
            
            elif output_type == "searchResults":
                # Format search results
                if "results" in result:
                    formatted = f"**Search Results for:** {result.get('query', 'Unknown query')}\n\n"
                    for i, item in enumerate(result["results"], 1):
                        title = item.get("title", "No title")
                        url = item.get("url", "No URL")
                        snippet = item.get("content", item.get("snippet", "No description available"))
                        formatted += f"**{i}. {title}**\n"
                        formatted += f"URL: {url}\n"
                        formatted += f"Description: {snippet}\n\n"
                    return formatted
            
            # Fallback: return raw JSON string
            return str(result)
            
        except Exception as e:
            return f"Error formatting results: {str(e)}. Raw result: {str(result)}"