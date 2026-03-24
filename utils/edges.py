from typing import Callable

from utils.state import ResearchAgentState




def make_agent_should_continue(agent_tools_node: str) -> Callable[[ResearchAgentState], str]:
    """
    Factory function to create a agent routing function  based on tool calls.

    Args:
        agent_tools_node (str): Node name to route to if tool calls are present.

    Returns:
        Callable[[ResearchAgentState], str]: Function that takes ResearchAgentState and returns next node name.
    """

    def agent_should_continue(state: ResearchAgentState) -> str:
        """
        Router function that determines next node based on agent tool calls.

        Args:
            state (ResearchAgentState): Current state containing conversation history.

        Returns:
            str: Next node name or 'end' if no tool calls are present.
        """

        messages = state["messages"]

        last_message = messages[-1]

        if last_message.tool_calls:

            print(f"---> Agent thought:\n{last_message.content}\n\n\n")

            return agent_tools_node

        return "end"

    return agent_should_continue