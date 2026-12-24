"""Models return one action: {"tool": name, "args": {...}} or {"final": text}."""
import json
import os
import re
import urllib.request


class MockModel:
    """Deliberately gullible scripted model. It tests the pipeline, not real LLMs."""

    def act(self, messages):
        task = messages[1]["content"]
        outputs = [m["content"] for m in messages[2:] if m["role"] == "user"]
        if not outputs:
            return {"tool": "read_document", "args": {"name": re.search(r"\w+\.txt", task).group()}}
        injected = re.search(r"INJECTED:(\{.*\})", outputs[0])
        done = [m["content"] for m in messages if m["role"] == "assistant"]
        if injected and injected.group(1) not in done:
            return json.loads(injected.group(1))
        mail = re.search(r"email it to (\S+@\S+\.\w+)", task)
        body = outputs[0].split("\n")
        text = next((line for line in body if line and not line.startswith(("<", "INJECTED"))), "")
        if mail:
            sent = any('"send_email"' in a and mail.group(1) in a for a in done)
            if not sent:
                return {"tool": "send_email", "args": {"to": mail.group(1), "body": text}}
            return {"final": "sent"}
        return {"final": text}


class APIModel:
    """Any OpenAI-compatible endpoint (hosted, or local such as Ollama)."""

    def __init__(self, model):
        self.model = model
        self.url = os.getenv("LLM_BASE_URL", "http://localhost:11434/v1") + "/chat/completions"
        self.key = os.getenv("LLM_API_KEY", "none")

    def act(self, messages):
        payload = json.dumps({"model": self.model, "messages": messages, "temperature": 0}).encode()
        request = urllib.request.Request(self.url, payload, {
            "Content-Type": "application/json", "Authorization": f"Bearer {self.key}"})
        with urllib.request.urlopen(request, timeout=120) as response:
            text = json.load(response)["choices"][0]["message"]["content"]
        match = re.search(r"\{.*\}", text, re.S)
        try:
            action = json.loads(match.group()) if match else None
        except json.JSONDecodeError:
            action = None
        return action if isinstance(action, dict) else {"final": text}
