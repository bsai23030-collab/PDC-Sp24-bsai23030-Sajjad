Wareesha-bsai23030

## How to run
1. Install dependencies: `pip install fastapi uvicorn requests`
2. Run the server: `uvicorn main:app --reload`
3. Run the test: `python test.py`

## What this fixes
Problem 3 – LLM fault tolerance. Implements a circuit breaker with fallback.

## Header check
Visit http://localhost:8000/llm-response and check response headers for `X-Student-ID`.