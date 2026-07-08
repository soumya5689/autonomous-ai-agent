# 🤖 Autonomous AI Agent

An Autonomous AI Agent built using **FastAPI**, **Groq LLM**, and **python-docx** that understands natural language requests, creates its own execution plan, executes the plan, reviews the generated content, and produces a professional Microsoft Word (.docx) document.

---

# 🚀 Features

- Autonomous task planning
- Multi-step execution
- Reflection / Self Review
- Microsoft Word (.docx) generation
- FastAPI REST API
- Groq LLM Integration
- Modular architecture
- Request validation
- Logging
- Error handling

---

# 🏗️ Architecture

```text
                User Request
                     │
                     ▼
               FastAPI API
                     │
                     ▼
              Planner Agent
                     │
         Creates Execution Plan
                     │
                     ▼
             Executor Agent
                     │
      Generates Complete Document
                     │
                     ▼
            Reflection Agent
                     │
      Reviews Generated Document
                     │
                     ▼
          Document Generator
                     │
             Creates .docx File
                     │
                     ▼
               JSON Response
```

---

# 📂 Project Structure

```text
autonomous-ai-agent/
│
├── agent/
│   ├── llm.py
│   ├── planner.py
│   ├── executor.py
│   ├── reflection.py
│   └── document_generator.py
│
├── models/
│   ├── request_models.py
│   └── response_models.py
│
├── prompts/
│   ├── planner_prompt.txt
│   ├── executor_prompt.txt
│   └── reflection_prompt.txt
│
├── utils/
│   └── logger.py
│
├── output/
├── images/
├── app.py
├── requirements.txt
├── README.md
└── .env
```

---

# 🖼️ Application Screenshots

## Swagger API

![Swagger Home](images/swagger_home.png)

---

## Request Body

![Request Body](images/swagger_request_body.png)

---

## API Response

![API Response](images/swagger_response_body.png)

---

## Terminal Logs

![Terminal Logs](images/vscode_terminal.png)

---

## Generated Word Document

> Add a screenshot of the generated document as:

```
images/generated_doc.png
```

Then use:

```markdown
![Generated Document](images/generated_doc.png)
```

---

# ⚙️ Technologies Used

- Python
- FastAPI
- Groq API
- Llama 3.3 70B Versatile
- python-docx
- Pydantic
- python-dotenv
- Uvicorn

---

# 🧠 Agent Workflow

### 1. Planner Agent

The Planner analyzes the user request and creates an execution plan.

Example:

- Define objectives
- Create executive summary
- Prepare implementation plan
- Identify risks
- Write conclusion

---

### 2. Executor Agent

The Executor follows the generated execution plan and creates the complete business document.

---

### 3. Reflection Agent

The Reflection Agent reviews the generated document for:

- Completeness
- Professional writing
- Logical flow
- Missing sections
- Clarity

If improvements are needed, the document is regenerated.

---

### 4. Document Generator

The generated content is converted into a professional Microsoft Word (.docx) document.

---

# 🚀 Installation

Clone the repository

```bash
git clone <repository-url>
```

Go to project

```bash
cd autonomous-ai-agent
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variable

Create a `.env`

```text
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

---

# ▶️ Run

```bash
uvicorn app:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

# 📡 API

## POST /agent

### Request

```json
{
    "request":"Create a business proposal for implementing an AI chatbot in a hospital."
}
```

---

### Response

```json
{
    "status":"success",
    "document_title":"Implementation of AI Chatbot in Hospital",
    "document_type":"Business Proposal",
    "execution_plan":[
        "...",
        "...",
        "..."
    ],
    "reflection_result":"PASS",
    "generated_file":"output/Implementation_of_AI_Chatbot_in_Hospital.docx"
}
```

---

# 🧪 Test Cases

## Test Case 1

### Input

```
Create a business proposal for implementing an AI chatbot in a hospital.
```

Output

- Execution Plan
- Reflection
- Word Document

---

## Test Case 2

### Input

```
Prepare meeting minutes for an AI implementation discussion.

Participants are not specified.

Include reasonable assumptions and action items.
```

Output

- Autonomous assumptions
- Meeting Minutes
- Word Document

---

# 🔥 Engineering Improvement

Implemented **Reflection / Self-Check**.

The Reflection Agent reviews the generated document before finalizing it.

Benefits:

- Better document quality
- Detects missing sections
- Improves professional writing
- Demonstrates autonomous decision making

---

# 🛠️ Error Handling

The application handles:

- Invalid user requests
- LLM failures
- Document generation errors
- Unexpected runtime exceptions

---

# 📈 Future Improvements

- Multi-Agent Architecture
- Memory
- Tool Calling
- RAG Integration
- PDF Export
- Database Storage
- Authentication

---

# ✅ Assignment Requirements Covered

- ✔ FastAPI REST API
- ✔ Autonomous Planning
- ✔ Multi-Step Execution
- ✔ Reflection / Self-Check
- ✔ Microsoft Word Generation
- ✔ Modular Architecture
- ✔ Logging
- ✔ Error Handling
- ✔ Professional Code Structure

---

# 👨‍💻 Author

**Soumya Kanta Sahoo**

Python • FastAPI • Generative AI • LLMs • Autonomous AI Agents