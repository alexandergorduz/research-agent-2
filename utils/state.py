from typing import List
from typing_extensions import TypedDict

from langchain_core.messages import BaseMessage




class ResearchAgentState(TypedDict):

    messages: List[BaseMessage]