import json
import re

from agent.llm import ask_llm


class Planner:
    """
    Responsible for creating an execution plan
    from the user's natural language request.
    """

    def __init__(self):
        self.prompt = self.load_prompt()

    def load_prompt(self):
        """
        Load planner prompt from file.
        """
        with open(
            "prompts/planner_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:
            return file.read()

    def extract_json(self, response: str):
        """
        Gemini sometimes returns:

        ```json
        {...}
        ```

        This function extracts only the JSON part.
        """

        match = re.search(
            r"```json\s*(.*?)\s*```",
            response,
            re.DOTALL
        )

        if match:
            response = match.group(1)

        return json.loads(response)

    def create_plan(self, user_request: str):
        """
        Generate execution plan.
        """

        full_prompt = f"""
{self.prompt}

User Request:
{user_request}
"""

        response = ask_llm(full_prompt)

        return self.extract_json(response)