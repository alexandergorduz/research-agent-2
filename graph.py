from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

from utils.state import ResearchAgentState
from utils.tools import research_agent_tools
from utils.edges import make_agent_should_continue
from utils.nodes import make_agent_node, research_agent_tools_node
from config import settings, RESEARCH_AGENT_SYSTEM_PROMPT, GRAPH_IMAGE_PATH




def make_graph(checkpointer):
    """
    Make the research agent graph.
    """

    research_agent_llm = ChatOpenAI(
        api_key=settings.openai_api_key.get_secret_value(),
        model=settings.model_name,
        temperature=0.0,
        max_tokens=4096
    ).bind_tools(research_agent_tools)

    research_agent_node = make_agent_node(research_agent_llm, RESEARCH_AGENT_SYSTEM_PROMPT)

    research_agent_should_continue = make_agent_should_continue("research_agent_tools")

    research_agent = StateGraph(ResearchAgentState)

    research_agent.add_node("research_agent", research_agent_node)
    research_agent.add_node("research_agent_tools", research_agent_tools_node)

    research_agent.add_edge(START, "research_agent")
    research_agent.add_conditional_edges(
        "research_agent",
        research_agent_should_continue,
        {
            "end": END,
            "research_agent_tools": "research_agent_tools"
        }
    )
    research_agent.add_edge("research_agent_tools", "research_agent")

    research_agent = research_agent.compile(checkpointer=checkpointer)

    with open(GRAPH_IMAGE_PATH, "wb") as file:
        file.write(research_agent.get_graph(xray=True).draw_mermaid_png())

    return research_agent