from langgraph.types import Command

from .graph import graph


config = {
    "configurable": {
        "thread_id": "support-thread"
    }
}


ticket = input(
    "Enter Support Ticket:\n"
)


state = {
    "ticket": ticket,
    "category": "",
    "draft_response": "",
    "final_response": "",
    "edit_instruction": "",
    "approved": False,
    "edited": False,
}


# -------------------------
# First execution
# -------------------------

result = graph.invoke(
    state,
    config=config
)

print("\n========================")
print("Draft Response")
print("========================\n")
print(result["draft_response"])


# -------------------------
# Human Review Loop
# -------------------------

while True:

    print("\n========================")
    print("Human Review")
    print("========================")

    while True:

        choice = input(
            "\nApprove (a) or Edit (e): "
        ).strip().lower()

        if choice in ("a", "e"):
            break

        print("\n❌ Invalid input.")
        print("Please enter 'a' to approve or 'e'.")

    # -------------------------
    # APPROVE
    # -------------------------

    if choice == "a":

        print("\n✅ Response approved.\n")

        result = graph.invoke(
            Command(
                resume={
                    "approved": True
                }
            ),
            config=config
        )

        print("========================")
        print("Final Approved Response")
        print("========================\n")
        print(result["final_response"])

        break

    # -------------------------
    # EDIT
    # -------------------------

    instruction = input(
        "\nEnter editing instruction:\n"
    ).strip()

    result = graph.invoke(
        Command(
            resume={
                "approved": False,
                "edit_instruction": instruction
            }
        ),
        config=config
    )

    print("\n========================")
    print("Edited Draft")
    print("========================\n")
    print(result["draft_response"])