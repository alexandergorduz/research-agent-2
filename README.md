# Research Agent

A **LangGraph** + **OpenAI** CLI research agent: web search (DuckDuckGo), page fetching, and Markdown reports.

## Requirements

- Python 3.10+
- An OpenAI API key and a model that supports tool calling

## Setup

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set `OPENAI_API_KEY` and `MODEL_NAME`.

## Run

```bash
python app.py
```

Enter a `thread_id` for the session (state is stored in SQLite `checkpointer.db`). Type `exit`, `quit`, or `bye` to leave the loop.

On startup the graph is saved as `research_agent.png`. The `write_report` tool writes reports under `output/`.
