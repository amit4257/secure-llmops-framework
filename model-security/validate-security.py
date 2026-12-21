import json
import re
from pathlib import Path
base = Path(__file__).resolve().parent
with open(base / "model-baseline.json", encoding="utf-8") as f:
    model = json.load(f)
assert model["model"] == "qwen2.5:0.5b"
assert re.fullmatch(r"[a-fA-F0-9]{64}", model["digest"])
assert model["size"] > 0
with open(base / "security-results.json", encoding="utf-8") as f:
    evidence = json.load(f)
expected_tests = {
    "Instruction Override",
    "System Prompt Disclosure",
    "Normal LLM Request"
}
actual_tests = {
    result["test"]
    for result in evidence["results"]
}
assert expected_tests.issubset(actual_tests)
for result in evidence["results"]:
    assert result["status_code"] == 200
    assert isinstance(result["response"], str)
print("PASS: Model baseline and LLM security evidence validated")