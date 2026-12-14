import os

from coding_harness.agent.agent import Agent
from coding_harness.cli.app import run_cli
from coding_harness.tools.read import READ_FILE_TOOL, read_file

API_KEY = os.environ["DEEPSEEK_API_KEY"]
BASE_URL = "https://api.deepseek.com"
MODEL = "deepseek-flash"


def main() -> None:
    agent = Agent(
        api_key=API_KEY,
        base_url=BASE_URL,
        model=MODEL,
        tools=[READ_FILE_TOOL],
        tool_functions={"read_file": read_file},
    )
    run_cli(agent)


if __name__ == "__main__":
    main()
