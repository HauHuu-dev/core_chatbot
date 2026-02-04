from dataclasses import dataclass, field
from typing import List
from langchain_core.documents import Document

@dataclass
class AgentState:
    question: str

    policy_query: str = "NONE"
    market_query: str = "NONE"
    theory_query: str = "NONE"

    policy_docs: List[Document] = field(default_factory=list)
    market_docs: List[Document] = field(default_factory=list)
    theory_docs: List[Document] = field(default_factory=list)

    final_context: List[Document] = field(default_factory=list)
    final_answer: str = ""
