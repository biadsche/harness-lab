import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

from coding_harness.ai.openai_completions import send_chat_request
from coding_harness.agent.system_prompt import build_system_prompt


class Agent:
    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
        tools: list[dict],
        tool_functions: dict[str, Callable[..., str]],
        max_iterations: int = 10,
    ) -> None:
        self.api_key = api_key
        self.base_url = base_url
        self.model = model
        self.tools = tools
        self.tool_functions = tool_functions
        self.max_iterations = max_iterations
        self.working_directory = Path.cwd()
        self.messages: list[dict[str, Any]] = [
            {
                "role": "system",
                "content": build_system_prompt(self.working_directory, self.tools, self.model),
            }
        ]

    def set_model(self, model: str) -> None:
        self.model = model
        self.messages[0]["content"] = build_system_prompt(
            self.working_directory, self.tools, self.model
        )

    def clear(self) -> None:
        del self.messages[1:]

    def prompt(self, text: str) -> str | None:
        initial_history_length = len(self.messages)
        self.messages.append({"role": "user", "content": text})

        try:
            for _ in range(self.max_iterations):
                message = send_chat_request(
                    api_key=self.api_key,
                    base_url=self.base_url,
                    model=self.model,
                    messages=self.messages,
                    tools=self.tools,
                )
                self.messages.append(message.model_dump(exclude_none=True))

                if not message.tool_calls:
                    return message.content

                for tool_call in message.tool_calls:
                    name = tool_call.function.name
                    result = self.execute_tool(name, tool_call.function.arguments)
                    self.messages.append(
                        {
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": result,
                        }
                    )
        except Exception:
            del self.messages[initial_history_length:]
            raise

        raise RuntimeError(f"Agent exceeded {self.max_iterations} model iterations")

    def execute_tool(self, name: str, arguments_json: str) -> str:
        try:
            function = self.tool_functions[name]
            arguments = json.loads(arguments_json)
            result = function(**arguments)
            return str(result)
        except Exception as error:
            return f"Error: {error}"
