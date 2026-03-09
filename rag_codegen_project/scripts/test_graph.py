from graph.builder import build_graph


def main():
    app_graph = build_graph()

    queries = [
        {
            "query": "Explain recursion in Python",
            "session_id": "demo"
        },
        {
            "query": "Write a Python function to reverse a list",
            "session_id": "demo"
        }
    ]

    for item in queries:
        print("\n" + "=" * 80)

        result = app_graph.invoke(item)

        print("QUERY:", item["query"])
        print("INTENT:", result.get("intent"))
        print("CONTEXT:", result.get("context"))
        print("ANSWER:\n", result.get("answer"))


if __name__ == "__main__":
    main()