from langgraph.graph import StateGraph, END

from app.graph.state import AgentState

from app.agents.planner import planner_agent
from app.agents.researcher import research_agent
from app.agents.writer import writer_agent
from app.agents.reviewer import reviewer_agent


builder = StateGraph(AgentState)

builder.add_node("planner", planner_agent)
builder.add_node("research", research_agent)
builder.add_node("writer", writer_agent)
builder.add_node("reviewer", reviewer_agent)

builder.set_entry_point("planner")

builder.add_edge("planner", "research")
builder.add_edge("research", "writer")
builder.add_edge("writer", "reviewer")
builder.add_edge("reviewer", END)

graph = builder.compile()