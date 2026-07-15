from app.llm.mistral import llm


def writer_agent(state):

    prompt = f"""
You are an expert writer.

Question:

{state["question"]}

Plan:

{state["plan"]}

Research:

{state["research"]}

Write a complete answer.
"""

    response = llm.invoke(prompt)

    state["answer"] = response.content

    return state