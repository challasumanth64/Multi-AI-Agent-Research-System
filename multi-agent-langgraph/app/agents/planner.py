from app.llm.mistral import llm


def planner_agent(state):
    prompt = f"""
You are an expert planner.

The user's question is:

{state["question"]}

Create a short plan for answering this question.

Only return the plan.
"""

    response = llm.invoke(prompt)

    state["plan"] = response.content

    return state