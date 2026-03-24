from typing import Callable
from datetime import datetime

from langchain_core.messages import SystemMessage, ToolMessage
from langchain_core.language_models.chat_models import BaseChatModel

from utils.tools import *
from utils.state import ResearchAgentState




def make_agent_node(agent_llm: BaseChatModel, agent_system_prompt: str) -> Callable[[ResearchAgentState], ResearchAgentState]:
    """
    Factory function to create a agent execution node.

    Args:
        agent_llm (BaseChatModel): LLM instance for agent execution.
        agent_system_prompt (str): System prompt template for the agent.

    Returns:
        Callable[[ResearchAgentState], ResearchAgentState]: Function that takes ResearchAgentState and returns updated ResearchAgentState.
    """

    def agent_node(state: ResearchAgentState) -> ResearchAgentState:
        """
        Agent node that executes the agent logic.

        Args:
            state (ResearchAgentState): Current state containing conversation history.

        Returns:
            ResearchAgentState: Updated state with new messages.
        """

        messages = state["messages"]

        current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        result = agent_llm.invoke(
            [SystemMessage(content=agent_system_prompt.format(current_datetime=current_datetime))]
            + messages
        )

        return {
            "messages": messages + [result]
        }

    return agent_node



def research_agent_tools_node(state: ResearchAgentState) -> ResearchAgentState:
    """
    Tools execution node for the research agent.

    Args:
        state (ResearchAgentState): Current state containing messages with tool calls.

    Returns:
        ResearchAgentState: Updated state with new messages.
    """

    messages = state["messages"]

    last_message = messages[-1]

    results = []

    for tool_call in last_message.tool_calls:

        print(f"---> Calling tool:\n{tool_call['name']} with parameters {tool_call['args']}\n\n\n")

        if tool_call["name"] == "web_search":

            try:

                result = web_search.invoke(tool_call["args"])

                result_content = f"Web Search Result:\n\n{result}."

            except Exception as e:

                result_content = f"Something went wrong with the function {tool_call['name']} with parameters {tool_call['args']}. Error: {e}."

        elif tool_call["name"] == "read_url":

            try:

                result = read_url.invoke(tool_call["args"])

                result_content = f"URL Content:\n\n{result}."

            except Exception as e:

                result_content = f"Something went wrong with the function {tool_call['name']} with parameters {tool_call['args']}. Error: {e}."

        elif tool_call["name"] == "write_report":

            try:

                result = write_report.invoke(tool_call["args"])

                result_content = f"Report Written:\n\n{result}."

            except Exception as e:

                result_content = f"Something went wrong with the function {tool_call['name']} with parameters {tool_call['args']}. Error: {e}."

        else:

            result_content = f"The function {tool_call['name']} with parameters {tool_call['args']} is not supported."

        print(f"---> Tool output:\n{result_content}\n\n\n")

        results.append(ToolMessage(content=result_content, tool_call_id=tool_call["id"]))

    messages = messages + results

    return {
        "messages": messages
    }