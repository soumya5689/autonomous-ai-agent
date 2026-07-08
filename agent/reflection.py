from agent.llm import ask_llm


class Reflection:
    """
    Reviews the generated document before
    it is converted into a Word file.
    """

    def __init__(self):
        self.prompt = self.load_prompt()

    def load_prompt(self):
        with open(
            "prompts/reflection_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:
            return file.read()

    def review(self, user_request: str, document: str):

        full_prompt = f"""
{self.prompt}

Original User Request:

{user_request}


Generated Document:

{document}
"""

        review = ask_llm(full_prompt)

        return review