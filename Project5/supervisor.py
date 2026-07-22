from .state import WritingState


def supervisor(state: WritingState):

    print("\n===================================")
    print("Supervisor")
    print("===================================")

    if state["revision"] == 0:

        print("\nStarting Writer-Critic workflow...\n")

    else:

        print(f"\nRouting Revision {state['revision']}...\n")

    return {}