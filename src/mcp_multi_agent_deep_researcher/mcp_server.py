import asyncio
from mcp.server.fastmcp import FastMCP
from mcp_multi_agent_deep_researcher.main import main


# Create FastMCP instance
mcp = FastMCP("crew_research")

@mcp.tool()
async def crew_research(query: str) -> str:
    """Run CrewAI-based research system for given user query. Can do both standard and deep web search.

    Args:
        query (str): The research query or question.

    Returns:
        str: The research response from the CrewAI pipeline.
    """
    try:
        # Call the main function with the query
        result = main(query)
        return result
    except Exception as e:
        return f"Error occurred while running the crew research: {str(e)}"


# Run the server
if __name__ == "__main__":
    mcp.run(transport="stdio")