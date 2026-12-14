from openai import OpenAIError

from coding_harness.agent.agent import Agent


def print_help() -> None:
    print(
        "Commands:\n"
        "  /help          Show this help\n"
        "  /clear         Clear conversation history\n"
        "  /model         Show the current model\n"
        "  /model <name>  Switch models\n"
        "  /exit          Exit the agent"
    )


def run_cli(agent: Agent) -> None:
    print(f"Coding Harness — {agent.model}")
    print("Type /help for commands, /exit to quit.\n")

    while True:
        try:
            prompt = input("you › ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if not prompt:
            continue

        if prompt.startswith("/"):
            command, _, argument = prompt.partition(" ")

            if command in {"/exit", "/quit"}:
                print("Goodbye.")
                break
            if command == "/help":
                print_help()
            elif command == "/clear":
                agent.clear()
                print("Conversation cleared.")
            elif command == "/model":
                if argument:
                    agent.set_model(argument)
                    print(f"Model switched to {agent.model}.")
                else:
                    print(f"Current model: {agent.model}")
            else:
                print(f"Unknown command: {command}. Type /help for commands.")
            continue

        try:
            print("agent › ", end="", flush=True)
            response = agent.prompt(prompt)
        except OpenAIError as error:
            print(f"\nRequest failed: {error}")
            continue
        except KeyboardInterrupt:
            print("\nRequest cancelled.")
            continue

        if response is None:
            print("\nThe model returned no text.")
            continue

        print(response)
