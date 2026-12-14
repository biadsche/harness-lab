from typing import Any

from openai import OpenAI
from openai.types.chat import ChatCompletionMessage


def send_chat_request(
    api_key: str,
    base_url: str,
    model: str,
    messages: list[dict[str, Any]],
    tools: list[dict],
) -> ChatCompletionMessage:
    """Send a chat completion request and return the complete assistant message."""
    client = OpenAI(api_key=api_key, base_url=base_url)

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        tools=tools,
    )

    return response.choices[0].message
