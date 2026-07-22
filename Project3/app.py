from .graph import graph


config = {
    "configurable": {
        "thread_id": "planner-thread"
    }
}


def print_separator():
    print( "=" * 60 )


goal = input("Enter Goal: ")

initial_state = {
    "goal": goal,
    "plan": [],
    "completed_steps": [],
    "current_step": "",
    "failed_step": "",
    "final_answer": "",
    "failed": False,
    "failure_simulated": False
}

print("\n")
print_separator()
print("🚀 EXECUTION STARTED")
print_separator()

# Stream graph execution
for event in graph.stream(
    initial_state,
    config=config,
    stream_mode="updates"
):

    for node, update in event.items():
        print("\n")
        print_separator()
        print(f"🟢 NODE : {node.upper()}")
        print_separator()

        if node == "planner":

            if update.get("completed_steps"):
                print("🔄 Replanned Steps:")
            else:
                print("📝 Initial Plan:")

            for i, step in enumerate(update.get("plan", []), start=1):
                print(f"{i}. {step}")

        elif node == "executor":

            if update.get("failed"):

                print(f"❌ Step Failed : {update['failed_step']}")

            elif update.get("current_step"):

                print(f"✔ Executed : {update['current_step']}")

# Retrieve final state
result = graph.get_state(config).values

print("\n")
print_separator()
print("📋 REMAINING PLAN")
print_separator()

if result["plan"]:
    for i, step in enumerate(result["plan"], start=1):
        print(f"{i}. {step}")
else:
    print("✅ No remaining steps.")

print("\n")
print_separator()
print("✅ COMPLETED STEPS")
print_separator()

if result["completed_steps"]:
    for i, step in enumerate(result["completed_steps"], start=1):
        print(f"{i}. ✔ {step}")
else:
    print("No completed steps.")

print("\n")
print_separator()
print("🎯 FINAL OUTPUT")
print_separator()

if result["final_answer"]:
    print(result["final_answer"])
else:
    print("Workflow completed successfully.")

print("\n")
print_separator()
print("🎉 PLAN-AND-EXECUTE WORKFLOW FINISHED")
print_separator()