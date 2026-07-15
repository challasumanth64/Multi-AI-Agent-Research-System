from app.graph.graph_builder import graph


def main():

    question = input("Ask anything: ")

    result = graph.invoke(
        {
            "question": question,
            "plan": "",
            "research": "",
            "answer": "",
            "review": ""
        }
    )

    print("\n")
    print("=" * 60)
    print("PLAN")
    print("=" * 60)
    print(result["plan"])

    print("\n")
    print("=" * 60)
    print("RESEARCH")
    print("=" * 60)
    print(result["research"])

    print("\n")
    print("=" * 60)
    print("FINAL ANSWER")
    print("=" * 60)
    print(result["answer"])

    print("\n")
    print("=" * 60)
    print("REVIEW")
    print("=" * 60)
    print(result["review"])


if __name__ == "__main__":
    main()