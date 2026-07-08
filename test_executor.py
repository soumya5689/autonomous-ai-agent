from agent.planner import Planner
from agent.executor import Executor

user_request = "Create a business proposal for implementing an AI chatbot in a hospital."

planner = Planner()
plan = planner.create_plan(user_request)

print("\n========== GENERATED PLAN ==========\n")
print(plan)

executor = Executor()

document = executor.execute(
    user_request=user_request,
    plan=plan
)

print("\n========== GENERATED DOCUMENT ==========\n")
print(document)