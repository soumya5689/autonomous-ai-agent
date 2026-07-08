from agent.planner import Planner
from agent.executor import Executor
from agent.reflection import Reflection

user_request = "Create a business proposal for implementing an AI chatbot in a hospital."

planner = Planner()
plan = planner.create_plan(user_request)

executor = Executor()
document = executor.execute(user_request, plan)

reflection = Reflection()

review = reflection.review(user_request, document)

print("\n========== REVIEW ==========\n")
print(review)