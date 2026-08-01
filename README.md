# LangGraph Web Search Agent

A Streamlit application that uses LangGraph to build a tool-calling research agent. The agent receives a question, decides whether a web search is needed, retrieves up to three Tavily results, and returns an answer with the sources used.

## Features

- LangGraph state machine with separate agent and tool nodes
- Groq-hosted `llama-3.3-70b-versatile` model
- Tavily web search integration
- Streamlit interface with live execution status
- Source links displayed below the final answer

## Requirements

- Python 3.11 or newer
- A Groq API key
- A Tavily API key

## Installation

Create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv langgraph
.\langgraph\Scripts\Activate.ps1
pip install -r requirement.txt
```

On Windows, PowerShell may require permission to run the activation script for the current session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\langgraph\Scripts\Activate.ps1
```

## Configuration

Create a `.env` file in the project root. The file is ignored by Git and should never be committed:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

The application loads these values automatically with `python-dotenv`.

## Run the application

```powershell
streamlit run streamlit_app.py
```

Then open the local Streamlit URL shown in the terminal, usually `http://localhost:8501`.

## Project structure

```text
.
├── agent_core.py       # LangGraph workflow and tool-calling logic
├── streamlit_app.py    # Streamlit user interface
├── langchain.ipynb     # Notebook experiments
├── requirement.txt     # Python dependencies
└── .env                # Local API keys; not committed
```

## How it works

1. The user submits a question in the Streamlit interface.
2. The LangGraph agent invokes the Groq chat model.
3. If the model requests a search, LangGraph runs the Tavily tool.
4. The search results are returned to the agent for answer generation.
5. The UI displays the final answer and links to the retrieved sources.
