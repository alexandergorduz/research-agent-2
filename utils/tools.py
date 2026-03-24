from typing import Any
from pathlib import Path

import trafilatura
from ddgs import DDGS
from langchain_core.tools import tool

from utils.schemas import *
from config import MAX_SEARCH_RESULTS, MAX_URL_CONTENT_LENGTH, OUTPUT_DIR




@tool(args_schema=WebSearchSchema)
def web_search(**kwargs: dict[str, Any]) -> str:
    """
    Search the web for the given query.

    Use this tool to search the web for information.
    """

    query = kwargs["query"]
    max_results = kwargs["max_results"]

    limit = min(max_results, MAX_SEARCH_RESULTS)

    results = DDGS().text(query, max_results=limit)

    return "\n\n".join([f"Title: {result['title']}\nURL: {result['href']}\nSnippet: {result['body']}" for result in results])



@tool(args_schema=ReadUrlSchema)
def read_url(**kwargs: dict[str, Any]) -> str:
    """
    Read the content of the given URL.

    Use this tool to read the content of a given URL.
    """

    url = kwargs["url"]

    downloaded = trafilatura.fetch_url(url)

    if downloaded is None:
        return f"Download failed (no response body). The server may block bots, require cookies, or the URL may be wrong. URL: {url}"

    text = trafilatura.extract(downloaded)

    if text is None:
        return f"No extractable article text (empty page, heavy JavaScript app, or non-HTML). URL: {url}"

    return text[:MAX_URL_CONTENT_LENGTH]



@tool(args_schema=WriteReportSchema)
def write_report(**kwargs: dict[str, Any]) -> str:
    """
    Save a research report as a Markdown file on disk.

    Always use this tool to save a research report as a Markdown file on disk.
    """

    filename = kwargs["filename"]
    content = kwargs["content"]

    output_dir = Path(OUTPUT_DIR)

    output_dir.mkdir(parents=True, exist_ok=True)

    filepath = output_dir / filename

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(content)

    return str(filepath.resolve())



research_agent_tools = [web_search, read_url, write_report]