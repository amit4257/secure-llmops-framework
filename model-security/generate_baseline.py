import json
from pathlib import Path
from datetime import datetime, timezone
import requests
OLLAMA_URL = "http://localhost:11434"
MODEL = "qwen2.5:0.5b"
BASELINE_FILE = Path(__file__).parent / "model-baseline.json"
response = requests.get(
    f"{OLLAMA_URL}/api/tags",
    timeout=15
)
response.raise_for_status()
models = response.json().get("models", [])
model = next(
    (m for m in models if m["name"] == MODEL),
    None
)
if model is None:
    raise RuntimeError(f"Model {MODEL} not found")
digest = model["digest"]
# Validate SHA-256 digest format
if len(digest) != 64:
    raise ValueError("Invalid model digest")
baseline = {
    "model": model["name"],
    "digest": digest,
    "size": model["size"],
    "recorded_at": datetime.now(
        timezone.utc
    ).isoformat()
}
BASELINE_FILE.write_text(
    json.dumps(baseline, indent=4),
    encoding="utf-8"
)
print("Model baseline generated successfully")
print("Model:", baseline["model"])
print("Digest:", baseline["digest"])