# AI-Assisted Interview Task

## Setup
1.  Create a virtual environment: `python -m venv venv`
2.  Activate it: `.\venv\Scripts\Activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
3.  Install dependencies: `pip install -r requirements.txt`

## Running the App
Start the server:
```bash
uvicorn app.main:app --reload
```
The API will be available at `http://127.0.0.1:8000`.
Docs are available at `http://127.0.0.1:8000/docs`.

## Running Tests
Run the integration tests:
```bash
pytest tests/test_api.py
```

## The Scenario
You are working on the **Ingestion Service** for an Agentic Retrieval platform.
The service receives documents, breaks them into chunks, enriches them (simulating an external AI call), and returns the results.

## Your Task
Your interviewer will guide you through a series of improvements to make this service production-ready.
You are encouraged to use your AI coding assistant (Copilot, etc.) to help implementation.
