from agent.planner import Planner
from agent.executor import Executor
from agent.document_generator import DocumentGenerator


user_request = "Create a business proposal for implementing an AI chatbot in a hospital."


planner = Planner()

plan = planner.create_plan(user_request)


executor = Executor()

document_text = executor.execute(
    user_request=user_request,
    plan=plan
)


generator = DocumentGenerator()

filepath = generator.generate(
    title=plan["document_title"],
    content=document_text
)

print("\nGenerated File:")

print(filepath)