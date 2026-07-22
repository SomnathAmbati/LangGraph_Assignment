from langchain_core.messages import HumanMessage

from .graph import graph

config = {
    "configurable": {
        "thread_id": "research-thread"
    }
}

print("=" * 60)
print("🔍 LangGraph Research Assistant")
print("Type 'exit' to quit")
print("=" * 60)

try:
    while True:
        user_input = input("\n👤 You: ").strip()

        if user_input.lower() == "exit":
            print("\n Chatbot Exited! \n")
            break

        if not user_input:
            print("⚠️ Please enter a message.")
            continue

        result = graph.invoke(
            {
                "messages": [
                    HumanMessage(content=user_input)
                ]
            },
            config=config
        )

        print(f"\n🤖 Bot: {result['messages'][-1].text}\n")

except KeyboardInterrupt:
    print("\n Chatbot exited! \n")