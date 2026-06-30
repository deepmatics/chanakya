from langchain_core.messages import BaseMessage
from pydantic import BaseModel, Field
from typing import Sequence, Annotated, List, Literal, Optional, TypedDict
import operator
from langgraph.graph.message import add_messages

class Fact(BaseModel):
     """An unit of knowledge, extracted from raw research notes and stored in the structured knowledge base."""
     content: str = Field(description = "The contents of a statement")
     source: str = Field(description="The location of the source with URL or index value")
     confidence: int = Field(description="A score between 0 to 100 about the reliability of the source")
     disputed: bool = Field(description="Whether the fact has conflicted information or an alternate perspective")

class Critique(BaseModel):
     """A model for adversireal feedabck from the Red Team or quality control agents"""
     author: str = Field(description="Track the agent that generated the critique")
     concern: str = Field(description="The logical fallacy or bias that was found in the fact")
     severity: int = Field(description="0 to 100 score to assist the supervisor agent prioritize it's actions")
     addressed: bool = Field(description="Has the supervisor addressed the concern?")

class QualityMetric:
     """A data structure to store a snapshot of the quality for every iteration"""
     score: int = Field(description="Quality score fo the obtained fact")
     iteration: int = Field(description="The number of iteration when this information is captured")
     feedback: str = Field(description="The content improvement feedback provided by the agent")

class SupervisorState(TypedDict):
    """The central workbench for the the main supervisor agent"""
    # A standard field for accumulating the conversational history with the Supervisor.
    supervisor_messages: Annotated[Sequence[BaseMessage], add_messages]

    # Core artefacts of the research process that the supervisor manages
    research_brief: str
    draft_report: str