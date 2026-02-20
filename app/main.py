from config.settings import load_settings
from agents.hello_world_agent import build_agent
from langchain_core.messages import HumanMessage
from state.session_state import SessionState


def main() -> None:
    load_settings()
    agent = build_agent()

    session_state = SessionState()

    print("Interactive Agent Chat")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        # Inject project context if missing
        enriched_input = inject_project_context(user_input, session_state)

        response = agent.invoke(
            {"messages": [HumanMessage(content=enriched_input)]}
        )

        # Update state if project detected
        update_session_state(user_input, session_state)

        last_message = response["messages"][-1]
        if hasattr(last_message, "content"):
            print(f"\nAssistant: {last_message.content}\n")
        else:
            print(f"\nAssistant: {last_message}\n")


def update_session_state(user_input: str, state: SessionState) -> None:
    """
    Very simple project extraction logic.
    You can replace with regex or NER later.
    """
    if "project-" in user_input.lower():
        words = user_input.lower().split()
        for word in words:
            if word.startswith("project-"):
                state.active_project = word


def inject_project_context(user_input: str, state: SessionState) -> str:
    """
    If user did not specify a project but we have one active,
    enrich the instruction.
    """
    if "project-" not in user_input.lower() and state.active_project:
        return f"{user_input} for {state.active_project}"

    return user_input


if __name__ == "__main__":
    main()