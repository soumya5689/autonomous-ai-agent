from agent.planner import Planner

planner = Planner()

plan = planner.create_plan(
    "Create a business proposal for implementing an AI chatbot in a hospital."
)

print(plan)