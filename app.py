from fastapi import FastAPI, HTTPException

from models.request_models import AgentRequest
from models.response_models import AgentResponse

from agent.planner import Planner
from agent.executor import Executor
from agent.reflection import Reflection
from agent.document_generator import DocumentGenerator

from utils.logger import logger


app = FastAPI(
    title="Autonomous AI Agent",
    version="1.0.0",
    description="Autonomous AI Agent that plans, executes, reviews, and generates professional Word documents."
)

# Initialize all agent components
planner = Planner()
executor = Executor()
reflection = Reflection()
generator = DocumentGenerator()


@app.get("/")
def home():
    return {
        "status": "Running",
        "message": "Autonomous AI Agent API"
    }


@app.post(
    "/agent",
    response_model=AgentResponse
)
def run_agent(request: AgentRequest):
    """
    Main Autonomous Agent Workflow

    User Request
        ↓
    Planner
        ↓
    Executor
        ↓
    Reflection
        ↓
    Improve (if needed)
        ↓
    DOCX Generator
        ↓
    Return Response
    """

    try:

        # ----------------------------
        # Step 1: Planning
        # ----------------------------
        logger.info("Planner Started")

        plan = planner.create_plan(request.request)

        logger.info("Planner Completed")

        # ----------------------------
        # Step 2: Execute Plan
        # ----------------------------
        logger.info("Executor Started")

        document = executor.execute(
            request.request,
            plan
        )

        logger.info("Executor Completed")

        # ----------------------------
        # Step 3: Reflection
        # ----------------------------
        logger.info("Reflection Started")

        review = reflection.review(
            request.request,
            document
        )

        logger.info("Reflection Completed")

        # ----------------------------
        # Step 4: Improve if Reflection Fails
        # ----------------------------
        if "FAIL" in review.upper():

            logger.info("Reflection Failed. Improving document...")

            improvement_prompt = f"""
Improve the following document using these review suggestions.

Review Feedback:

{review}

Document:

{document}
"""

            document = executor.execute(
                improvement_prompt,
                plan
            )

            review = reflection.review(
                request.request,
                document
            )

            logger.info("Document improved successfully.")

        # ----------------------------
        # Step 5: Generate DOCX
        # ----------------------------
        logger.info("Generating Word Document")

        filepath = generator.generate(
            title=plan["document_title"],
            content=document
        )

        logger.info(f"Word document generated successfully: {filepath}")

        # ----------------------------
        # Step 6: Return Response
        # ----------------------------
        return AgentResponse(
            status="success",
            document_title=plan["document_title"],
            document_type=plan["document_type"],
            execution_plan=plan["tasks"],
            reflection_result=review,
            generated_file=filepath
        )

    except Exception as e:

        logger.error(f"Agent Execution Failed: {str(e)}")

        raise HTTPException(
            status_code=500,
            detail={
                "status": "failed",
                "message": "Agent execution failed.",
                "error": str(e)
            }
        )