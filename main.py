from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import asyncio
import time
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def add_student_id_header(request, call_next):
    response = await call_next(request)
    response.headers["X-Student-ID"] = "bsai23030"
    return response

class CircuitBreaker:
    def __init__(self, failure_threshold=2, timeout=10):
        self.failure_threshold = failure_threshold
        self.timeout = timeout
        self.failures = 0
        self.last_failure_time = None
        self.state = "CLOSED"  #CLOSED, OPEN, HALF_OPEN

    async def call(self, func, *args, **kwargs):
        if self.state == "OPEN":
            if time.time() - self.last_failure_time > self.timeout:
                self.state = "HALF_OPEN"
            else:
                raise Exception("Circuit breaker is OPEN")

        try:
            result = await func(*args, **kwargs)
            if self.state == "HALF_OPEN":
                self.state = "CLOSED"
                self.failures = 0
            return result
        except Exception as e:
            self.failures += 1
            self.last_failure_time = time.time()
            if self.state == "HALF_OPEN" or self.failures >= self.failure_threshold:
                self.state = "OPEN"
            raise e

async def mock_llm_call(prompt: str):
    await asyncio.sleep(0.5)
    if random.random() < 0.7:  #70% failure rate for demo
        raise Exception("LLM API timeout / error")
    return f"LLM response for: {prompt}"

cb = CircuitBreaker(failure_threshold=2, timeout=5)

@app.get("/llm-response")
async def get_llm_response(prompt: str = "Hello"):
    result = await mock_llm_call(prompt)  # no circuit breaker, no fallback
    return {"status": "success", "data": result}
    #try:
    #    result = await cb.call(mock_llm_call, prompt)
    #    return {"status": "success", "data": result}
    #except Exception as e:
    #    return {"status": "fallback", "data": "Sorry, the AI is busy"}

@app.get("/health")
async def health():
    return {"circuit_breaker_state": cb.state}