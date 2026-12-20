import os
import time
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI(title="Secure LLMOps API")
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
        data = response.json()
        eval_count = data.get("eval_count", 0)
        eval_duration = data.get("eval_duration", 0)
        tokens_per_second = (
            eval_count / (eval_duration / 1e9)
            if eval_duration > 0
            else 0
        )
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