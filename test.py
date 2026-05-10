import requests
import time

BASE_URL = "http://localhost:8000"

def test_without_circuit_breaker():
    print("Without circuit breaker (simulated)")
    for i in range(5):
        try:
            resp = requests.get(f"{BASE_URL}/llm-response?prompt=test{i}")
            print(f"Request {i}: {resp.json()}")
        except:
            print(f"Request {i}: crashed")

def test_with_circuit_breaker():
    print("\nWith circuit breaker (real)")
    for i in range(10):
        resp = requests.get(f"{BASE_URL}/llm-response?prompt=test{i}")
        print(f"Request {i}: {resp.json()['status']} - {resp.json()['data'][:50]}")
        time.sleep(0.3)

if __name__ == "__main__":
    test_with_circuit_breaker()