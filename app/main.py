import os
import time
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response

app = FastAPI(title="Secure LLMOps API")
REQUEST_COUNT = Counter(
    "llm_inference_requests_total",
    "Total number of inference requests"
)

INFERENCE_LATENCY = Histogram(
    "llm_inference_latency_seconds",
    "LLM API inference latency in seconds",
    buckets=(0.5, 1, 2, 5, 10, 20, 60, 120)
)

Token_THROUGHPUT = Gauge(
    "llm_tokens_per_second",
    "Token generation throughput of the latest successful inference"
)

Generated_TOKENS = Counter(
    "llm_generated_tokens_total",
    "Total generated LLM tokens"
)

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434"
)
MODEL = "qwen2.5:0.5b"
class PromptRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=2000)
@app.get("/health")
def health():
    return {"status": "running"}

# Prometheus metrics endpoint
@app.get("/metrics")
def metrics():
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.post("/generate")
def generate(request: PromptRequest):
    payload = {
        "model": MODEL,
        "prompt": request.prompt,
        "stream": False
    }
    try:
        start = time.perf_counter()
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json=payload,
            timeout=120
        )
        response.raise_for_status()
        elapsed = time.perf_counter() - start
        REQUEST_COUNT.inc()
        INFERENCE_LATENCY.observe(elapsed)
        data = response.json()
        eval_count = data.get("eval_count", 0)
        eval_duration = data.get("eval_duration", 0)
        tokens_per_second = (
            eval_count / (eval_duration / 1e9)
            if eval_duration > 0
            else 0
        )
        Token_THROUGHPUT.set(tokens_per_second)
        Generated_TOKENS.inc(eval_count)
        return {
            "model": MODEL,
            "response": data.get("response", ""),
            "api_latency_seconds": round(elapsed, 3),
            "ollama_duration_seconds": round(
                data.get("total_duration", 0) / 1e9, 3
            ),
            "generated_tokens": eval_count,
            "tokens_per_second": round(tokens_per_second, 2)
        }
    except requests.RequestException as exc:
        raise HTTPException(
            status_code=502,
            detail="Ollama inference service unavailable"
        ) from exc