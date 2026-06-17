from tool_registry import TOOLS
from claude_client import ask_claude

def run_agent(user_input):

    text = user_input.lower()

    if "time" in text:
        return TOOLS["time"]()

    if text.startswith("calc:"):
        expression = text.replace(
            "calc:",
            ""
        )

        return TOOLS["calculator"](
            expression
        )

    return ask_claude(user_input)