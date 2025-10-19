# MCP Multi-Agent Deep Researcher

A sophisticated multi-agent research system built with CrewAI that combines the power of Model Context Protocol (MCP) with intelligent web search capabilities. This system orchestrates three specialized AI agents to conduct comprehensive research, analysis, and content creation.

## 🎯 Overview

The MCP Multi-Agent Deep Researcher is designed to transform simple research queries into comprehensive, well-structured reports through a collaborative multi-agent workflow. The system leverages the LinkUp search API for both standard and deep web searches, ensuring access to the most current and relevant information available.

### Key Features

- **Multi-Agent Collaboration**: Three specialized agents working in sequence for optimal results
- **MCP Integration**: Exposes research capabilities through Model Context Protocol
- **Advanced Web Search**: Utilizes LinkUp API for comprehensive web research
- **Intelligent Analysis**: Sophisticated fact-checking and synthesis capabilities  
- **Professional Output**: Publication-ready markdown reports with proper citations
- **Flexible Deployment**: Can run standalone or as an MCP server

## 🤖 Agent Architecture

### 1. Web Searcher Agent
**Role**: Senior Web Research Specialist & Information Discovery Expert

- Conducts comprehensive web research using LinkUp API
- Formulates strategic search queries for different aspects of topics
- Gathers information from diverse, credible sources
- Documents all sources with complete URLs and metadata
- Utilizes both standard and deep search capabilities

### 2. Research Analyst Agent  
**Role**: Senior Research Analyst & Strategic Intelligence Synthesizer

- Transforms raw research data into actionable intelligence
- Performs rigorous fact-checking and source verification
- Identifies patterns, trends, and key insights
- Synthesizes complex information into structured narratives
- Maintains analytical integrity and objectivity

### 3. Technical Writer Agent
**Role**: Senior Technical Communication Specialist & Content Strategist

- Creates compelling, accessible, and professionally structured content
- Transforms complex analysis into clear, engaging narratives
- Ensures proper formatting, citations, and presentation standards
- Optimizes content for readability while maintaining scientific rigor

## 🚀 Quick Start

### Prerequisites

- Python >=3.10 <3.14
- LinkUp API key (for web search functionality)
- OpenAI API key (for LLM capabilities)

### Installation

1. **Install UV package manager** (if not already installed):
   ```bash
   pip install uv
   ```

2. **Clone and navigate to the project**:
   ```bash
   cd mcp_multi_agent_deep_researcher
   ```

3. **Install dependencies**:
   ```bash
   crewai install
   ```
   
   Or manually with UV:
   ```bash
   uv sync
   ```

4. **Set up environment variables**:
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   LINKUP_API_KEY=your_linkup_api_key_here
   ```

### Running the System

#### Standalone Execution
```bash
# Run with default query
crewai run
```

The MCP server exposes a `crew_research` tool that can be called with any research query.

## 📋 Usage Examples

### Basic Research Query
```python
from mcp_multi_agent_deep_researcher.main import main

result = main("What are the latest developments in quantum computing?")
print(result)
```

### Custom Query via CrewAI
```python
from mcp_multi_agent_deep_researcher.crew import McpMultiAgentDeepResearcher

crew = McpMultiAgentDeepResearcher()
result = crew.crew().kickoff(inputs={'query': 'AI ethics in healthcare applications'})
```

### MCP Tool Usage
When running as an MCP server, the system exposes:

- **Tool**: `crew_research`
- **Parameter**: `query` (string) - The research question or topic
- **Returns**: Comprehensive markdown research report

## 🛠️ Configuration

### Agents Configuration (`config/agents.yaml`)
Customize agent roles, goals, and backstories to fit your specific research needs.

### Tasks Configuration (`config/tasks.yaml`)  
Modify task descriptions and expected outputs to adjust the research workflow.

### Search Configuration
The LinkUp search tool supports:
- **Standard Search**: Fast, broad coverage
- **Deep Search**: Comprehensive, detailed investigation
- **Multiple Output Types**: Search results, sourced answers, structured data

## 📊 Output Structure

The system generates comprehensive reports with:

1. **Executive Summary** - Key findings at a glance
2. **Main Content** - Detailed analysis organized by themes
3. **Key Insights** - Important implications and patterns
4. **Conclusions** - Actionable takeaways and recommendations  
5. **Source Bibliography** - Complete citations with URLs

## 🔑 API Keys Setup

### LinkUp API
1. Sign up at [LinkUp](https://linkup.so)
2. Get your API key from the dashboard
3. Add to `.env` file as `LINKUP_API_KEY`

### OpenAI API  
1. Get your API key from [OpenAI Platform](https://platform.openai.com)
2. Add to `.env` file as `OPENAI_API_KEY`

## 🤝 Integration

### Cursor IDE Integration

To use this MCP server with Cursor IDE, follow these steps:

1 **Use UV for Better Dependency Management**:
   ```json
   {
     "mcpServers": {
       "crew-research": {
         "command": "uv",
         "args": ["run", "python", "src/mcp_multi_agent_deep_researcher/mcp_server.py"],
         "cwd": "/path/to/mcp_multi_agent_deep_researcher",
         "env": {
           "OPENAI_API_KEY": "your_openai_api_key_here",
           "LINKUP_API_KEY": "your_linkup_api_key_here"
         }
       }
     }
   }
   ```

   The tool will automatically:
   - Conduct comprehensive web research
   - Analyze and synthesize findings
   - Generate a professional research report
   - Provide properly cited sources


## 📚 Dependencies

Key dependencies include:
- `crewai[tools]` - Multi-agent framework
- `linkup-sdk` - Web search capabilities  
- `mcp` - Model Context Protocol support
- `pydantic` - Data validation and serialization


**Built with ❤️ using CrewAI and the power of collaborative AI agents.**