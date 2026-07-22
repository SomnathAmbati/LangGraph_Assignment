from .graph import graph


config = {
    "configurable": {
        "thread_id": "writer-critic-thread"
    }
}


topic = input("Enter Topic:\n")


initial_state = {
    "topic": topic,
    "draft": "",
    "feedback": "",
    "revision": 0,
    "approved": False
}


result = graph.invoke(
    initial_state,
    config=config
)


print("\n" + "=" * 60)
print("FINAL ARTICLE")
print("=" * 60)
print(result["draft"])

print("\nTotal Revisions :", result["revision"])