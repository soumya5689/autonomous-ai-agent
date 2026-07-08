from pydantic import BaseModel


class AgentResponse(BaseModel):

    status: str

    document_title: str

    document_type: str

    execution_plan: list[str]

    reflection_result: str

    generated_file: str