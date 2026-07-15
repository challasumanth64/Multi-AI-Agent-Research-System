from app.llm.mistral import llm


def reviewer_agent(state):

    prompt = f"""
You are an expert reviewer.

Review the following answer.

Question:

{state["question"]}

Answer:

{state["answer"]}

Give constructive feedback.

If the answer is good enough,
write exactly:

APPROVED

Otherwise explain what should be improved.
"""

    response = llm.invoke(prompt)

    state["review"] = response.content

    return state