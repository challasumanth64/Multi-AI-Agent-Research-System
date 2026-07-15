# Multi AI Agent Research System

This project is a multi-agent research system built with Python, LangGraph, and Streamlit. It uses specialized agents to plan, research, review, and generate a final answer for a user query.

## Features

- Planner agent creates a structured plan for the question
- Researcher agent gathers relevant information
- Reviewer agent checks the quality and consistency of the research
- Writer agent produces a final response
- Streamlit UI for interactive usage

## Tech Stack

- Python
- LangGraph
- LangChain
- Mistral AI
- Tavily
- Streamlit
- python-dotenv

## Project Structure

- app/agents/ - agent implementations
- app/graph/ - LangGraph workflow definition
- app/llm/ - LLM integration
- app/tools/ - external tools such as Tavily
- ui/ - Streamlit interface

## Setup

1. Clone the repository
2. Create a virtual environment
3. Install dependencies:

```bash
pip install -e .
```

4. Create a `.env` file in the project root with your API keys:

```env
MISTRAL_API_KEY=your_mistral_api_key
TAVILY_API_KEY=your_tavily_api_key
```

> Do not commit your `.env` file to GitHub.

## Run the Application

### CLI version

```bash
python main.py
```

### Streamlit UI

```bash
streamlit run ui/streamlit_app.py
```

## Notes

This project is intended for research and experimentation with multi-agent workflows using LangGraph.
