# 🐛 Bug Report: LLM Prompt Adherence

## Bug ID: BUG-GEN-001
**Title:** LLM fails to output valid JSON when wrapped in Markdown code blocks.

### 📝 Description
During initial testing, the `generate_cases.py` script crashed with a `json.decoder.JSONDecodeError`. The Claude API was responding with valid JSON, but wrapping it inside Markdown tags (e.g., ` ```json `).

### 🔍 Root Cause
LLMs are trained to format code output using Markdown fences. Our Python `json.loads()` function cannot parse Markdown strings, it requires pure JSON strings.

### 🛠️ Resolution
Added a cleaning step in `generate_cases.py` before passing the response to the JSON parser:
```python
if raw.startswith("```"):
    raw = raw.split("```")[1]
    if raw.startswith("json"):
        raw = raw[4:]
```
**Status:** Fixed & Verified ✅
