from app.tools.tavily_tool import tavily


def research_agent(state):

    query = state["question"]

    result = tavily.search(
        query=query,
        max_results=3
    )

    research = ""

    for item in result["results"]:
        research += f"{item['content']}\n\n"

    state["research"] = research

    return state