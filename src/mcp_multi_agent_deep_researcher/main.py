#!/usr/bin/env python
import sys
import warnings

from datetime import datetime
from mcp_multi_agent_deep_researcher.crew import McpMultiAgentDeepResearcher

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def main(query: str) -> str:
    """
    Main function to run the crew with a given query.
    
    Args:
        query (str): The research query to process
        
    Returns:
        str: The research result from the crew
    """
    inputs = {'query': query}
    
    try:
        crew_instance = McpMultiAgentDeepResearcher()
        result = crew_instance.crew().kickoff(inputs=inputs)
        return str(result)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

def run():
    """
    Run the crew with default query for local testing.
    """
    inputs = {
        'query': 'AI LLMs latest developments and trends in 2025'}

    try:
        result = McpMultiAgentDeepResearcher().crew().kickoff(inputs=inputs)
        print(result)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

def train():
    """
    Train the crew for 'n_iterations' using the `inputs` as initial data.
    """
    inputs = {
        'query': 'AI LLMs latest developments and trends in 2024'
    }
    try:
        McpMultiAgentDeepResearcher().crew().train(n_iterations=int(sys.argv[1]) if len(sys.argv) > 1 else 3, filename=sys.argv[2] if len(sys.argv) > 2 else None, inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        McpMultiAgentDeepResearcher().crew().replay(task_id=sys.argv[1] if len(sys.argv) > 1 else None)
    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        'query': 'Test query: What are the latest trends in artificial intelligence?'
    }
    try:
        result = McpMultiAgentDeepResearcher().crew().test(n_iterations=int(sys.argv[1]) if len(sys.argv) > 1 else 3, openai_model_name=sys.argv[2] if len(sys.argv) > 2 else "gpt-4o-mini", inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

if __name__ == "__main__":
    run()

